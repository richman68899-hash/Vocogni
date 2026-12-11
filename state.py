"""
state.py — Session + persistent learner state for Vocogni Version 1.2.0.

Architecture:

    Google
        ↓
    Auth0
        ↓
    Streamlit OIDC / st.user
        ↓
    state.py
        ↓
    persistence.py
        ↓
    Supabase PostgreSQL

Version 1.2.0 upgrade:
- Adds meaningful-change autosave coordination.
- Tracks dirty/saving/saved/error states.
- Keeps durable learner state separate from transient UI state.
- Restores existing learner data safely.
- Creates a new learner record automatically through the autosave
  mechanism on first login.
- Preserves the existing state shapes used by sections/*.py and logic.py.

Durable learner state:
- profile
- progress (including lesson diagnostics and pre/post practice records)
- notes
- note_folders
- next_note_folder_id
- settings
- next_note_id

Session-only state:
- nav
- current_course
- current_lesson
- lesson_flow
- editing_profile
- browse_search
- browse_status_filter
- selected_note_id
- note_editor_open
- note_draft_title
- play_sound_once

Important design rule:

    UI mutation
        ↓
    mark_persistent_dirty()
        ↓
    app continues / reruns
        ↓
    flush_persistent_save()
        ↓
    persistence.py
        ↓
    Supabase

This module does NOT save on every Streamlit rerun unless there is
actually a pending durable change.
"""

from __future__ import annotations

from copy import deepcopy
from datetime import datetime, timezone
from typing import Any

from i18n import st
import data
import milestones as milestone_logic
import whiteboard_data
import persistence
import flashcards as flashcard_logic
from settings_model import DEFAULT_SETTINGS as SETTINGS_DEFAULTS, safe_value as safe_setting_value
from streak_garden.models import default_garden_state, sanitize_garden_state


# ===========================================================================
# DEFAULT STATE FACTORIES
# ===========================================================================

def _default_profile() -> dict[str, Any]:
    """
    Return the default learner profile.
    """

    return {
        "name": "",
        "age": "",
        "gender": data.GENDER_OPTIONS[2],
        "grade": "Prefer not to say",
        "country": "",
        "timezone": "Prefer not to say",
        "favorite_subjects": [],
        "learning_goals": "",
        "strong_subjects": [],
        "weak_subjects": [],
        "interests": "",
        "career_interests": "",
        "description": "",
        "vocoins": 0,
        "learning_style": "Prefer not to say",
        "preferred_difficulty": "Adaptive",
        "preferred_session_length": "Prefer not to say",
        "preferred_feedback_style": "Prefer not to say",
        "preferred_language": "Prefer not to say",
        "saved": False,
    }


def _default_course_progress() -> dict[str, Any]:
    """
    Return the default progress structure for one course.
    """

    return {
        "started": False,
        "completed_lessons": [],
        "questions_attempted": 0,
        "correct_answers": 0,
        "mistakes": {},
        "mistake_reflections": [],
        # Diagnostic attempts and lesson outcome comparisons are stored
        # separately so pre-assessment scores do not inflate practice accuracy.
        "diagnostics": {},
        "lesson_assessments": {},
        "practice_attempts": {},
        "skill_confirmation_attempts": [],
        "lesson_screen_progress": {},
        # Last lesson opened in this course, used to restore the workspace after refresh.
        "active_lesson_id": None,
    }


def _default_progress() -> dict[str, dict[str, Any]]:
    """
    Return the default progress structure for all known courses.
    """

    return {
        course_id: _default_course_progress()
        for course_id in data.COURSE_ORDER
    }


def _default_settings() -> dict[str, Any]:
    """Return the canonical settings schema shared with the Settings page."""
    return dict(SETTINGS_DEFAULTS)


# ===========================================================================
# SESSION STATE INITIALIZATION
# ===========================================================================

def init_session_state() -> None:
    """
    Populate st.session_state with defaults.

    Existing values are never overwritten.

    Streamlit reruns the application after widget interactions, so this
    function must only initialize missing keys.
    """

    defaults = {
        # ------------------------------------------------------------------
        # Navigation
        # ------------------------------------------------------------------
        "nav": "Browse",

        # ------------------------------------------------------------------
        # Durable learner state
        # ------------------------------------------------------------------
        "profile": _default_profile(),
        "progress": _default_progress(),
        "flashcard_library": flashcard_logic.empty_library(),
        "notes": [],
        "note_folders": [],
        "whiteboards": [],
        "next_note_folder_id": 1,
        "milestones": [],
        "next_milestone_id": 1,
        "settings": _default_settings(),
        "streak_garden": default_garden_state(),

        # ------------------------------------------------------------------
        # Current learning session
        # ------------------------------------------------------------------
        "current_course": None,
        "current_lesson": None,
        "lesson_flow": None,

        # ------------------------------------------------------------------
        # UI state
        # ------------------------------------------------------------------
        "editing_profile": False,
        "browse_search": "",
        "browse_status_filter": "All",
        "selected_note_id": None,
        "selected_note_folder_id": None,
        "note_editor_open": False,
        "note_draft_title": "",
        "play_sound_once": False,
        "next_note_id": 1,

        # ------------------------------------------------------------------
        # Persistence bookkeeping
        # ------------------------------------------------------------------
        "_persistent_state_loaded": False,
        "_persistent_user_id": None,
        "_persistent_updated_at": None,
        "_persistent_row_exists": False,
        "_persistent_conflict": False,

        # Has durable learner state changed since last successful save?
        "_persistent_dirty": False,

        # One of:
        #   saved
        #   pending
        #   saving
        #   error
        "_persistent_save_status": "saved",

        # Last persistence error message.
        "_persistent_save_error": None,

        # ISO timestamp of the most recent successful save.
        "_persistent_last_saved_at": None,

        # Number of successful saves in this Streamlit session.
        # Useful for development/testing.
        "_persistent_save_count": 0,
    }

    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


# ===========================================================================
# LESSON FLOW
# ===========================================================================

def new_lesson_flow(
    course_id: str,
    lesson_id: str,
) -> dict[str, Any]:
    """
    Return a fresh in-progress state for opening a lesson.

    The interactive flow remains session-only, but the active lesson pointer is
    saved so a browser refresh can reopen the lesson and restore its durable
    answer drafts/checkpoints.
    """

    _set_active_lesson_resume(course_id, lesson_id)
    return {
        "course_id": course_id,
        "lesson_id": lesson_id,
        "stage": "intro",
        "q_index": 0,
        "last_correct": None,
        "last_user_answer": None,
        "results": [],
    }



def _set_active_lesson_resume(course_id: str, lesson_id: str) -> bool:
    """Persist the single active lesson pointer without saving on every keystroke."""
    progress = st.session_state.get("progress")
    if not isinstance(progress, dict):
        return False

    changed = False
    for saved_course_id, course_progress in progress.items():
        if not isinstance(course_progress, dict):
            continue
        desired = lesson_id if saved_course_id == course_id else None
        if course_progress.get("active_lesson_id") != desired:
            course_progress["active_lesson_id"] = desired
            changed = True

    if course_id not in progress:
        progress[course_id] = _default_course_progress()
        progress[course_id]["active_lesson_id"] = lesson_id
        changed = True

    if not changed:
        return True

    mark_persistent_dirty()
    if st.session_state.get("_persistent_state_loaded", False):
        return flush_persistent_save()
    return True


def clear_active_lesson_resume(course_id: str, lesson_id: str | None = None) -> bool:
    """Clear the active lesson pointer only after the change is safely persisted."""
    progress = st.session_state.get("progress")
    if not isinstance(progress, dict):
        return True
    course_progress = progress.get(course_id)
    if not isinstance(course_progress, dict):
        return True

    active_id = course_progress.get("active_lesson_id")
    if not active_id or (lesson_id is not None and active_id != lesson_id):
        return True

    course_progress["active_lesson_id"] = None
    mark_persistent_dirty()
    if st.session_state.get("_persistent_state_loaded", False):
        return flush_persistent_save()
    return True


def restore_active_lesson_session() -> bool:
    """Reopen the learner's last lesson and reconstruct the view from saved evidence."""
    if st.session_state.get("current_lesson"):
        return False

    progress = st.session_state.get("progress")
    if not isinstance(progress, dict):
        return False

    active = [
        (course_id, course_progress.get("active_lesson_id"))
        for course_id, course_progress in progress.items()
        if isinstance(course_progress, dict)
        and isinstance(course_progress.get("active_lesson_id"), str)
        and course_progress.get("active_lesson_id").strip()
    ]
    if not active:
        return False

    # Only one active lesson should exist. Prefer the first valid pointer and
    # clear malformed/stale duplicates to avoid reopening the wrong course.
    for course_id, lesson_id in active:
        course = data.get_course(course_id)
        lesson, _ = data.get_lesson(course_id, lesson_id)
        if course is None or lesson is None:
            clear_active_lesson_resume(course_id, lesson_id)
            continue

        st.session_state.nav = "Browse"
        st.session_state.current_course = course_id
        st.session_state.current_lesson = lesson_id
        flow = new_lesson_flow(course_id, lesson_id)

        # Course-entry diagnostics have their own renderer and saved drafts.
        import diagnostics as diagnostic_logic
        import logic
        if logic.course_diagnostic_lesson_id(course_id) == lesson_id:
            flow["launch_mode"] = "course_diagnostic"
        else:
            course_progress = progress.get(course_id, {})
            diagnostic_result = (
                course_progress.get("diagnostics", {}).get(lesson_id)
                if isinstance(course_progress, dict)
                else None
            )
            is_structured = bool(
                lesson.get("worked_example")
                and (lesson.get("interactive_question") or lesson.get("practice_questions"))
            )
            if not is_structured:
                drafts = (
                    course_progress.get("lesson_drafts", {}).get(lesson_id, {})
                    if isinstance(course_progress, dict)
                    else {}
                )
                questions = (
                    diagnostic_logic.get_pathway_questions(lesson, diagnostic_result.get("selected_pathway", "level_1"))
                    if diagnostic_result and lesson.get("diagnostic")
                    else lesson.get("questions", [])
                )
                questions = [item for item in questions if isinstance(item, dict)]
                draft_candidates = []
                if isinstance(drafts, dict):
                    for draft_key, draft in drafts.items():
                        if not isinstance(draft_key, str) or draft_key.startswith("diagnostic:"):
                            continue
                        try:
                            question_id, attempt_text = draft_key.rsplit(":", 1)
                            attempt_number = int(attempt_text)
                        except (ValueError, TypeError):
                            continue
                        question_index = next(
                            (index for index, question in enumerate(questions)
                             if str(question.get("id")) == question_id),
                            None,
                        )
                        if question_index is not None and isinstance(draft, dict) and "value" in draft:
                            draft_candidates.append((
                                str(draft.get("updated_at") or ""),
                                attempt_number,
                                question_index,
                            ))
                if draft_candidates:
                    _, attempt_number, question_index = max(draft_candidates)
                    flow.update({
                        "view": "practice",
                        "stage": "question",
                        "q_index": question_index,
                        "active_questions": questions,
                        "attempt_number": attempt_number,
                        "selected_pathway": (
                            diagnostic_result.get("selected_pathway", "level_1")
                            if diagnostic_result else "standard"
                        ),
                    })
                elif diagnostic_result is not None and lesson.get("diagnostic"):
                    flow["view"] = "hub"
        st.session_state.lesson_flow = flow
        return True

    return False

def get_course_progress(
    course_id: str,
) -> dict[str, Any]:
    """
    Fetch and lazily create the progress record for a course.

    Creating a new course record changes durable state, so it is marked
    dirty and will be persisted by the autosave mechanism.
    """

    progress = st.session_state.progress

    if course_id not in progress:
        progress[course_id] = _default_course_progress()
        mark_persistent_dirty()

    return progress[course_id]


# ===========================================================================
# RESTORATION HELPERS
# ===========================================================================

def _merge_profile(
    saved_profile: Any,
) -> dict[str, Any]:
    """
    Merge saved profile data onto the latest default profile schema.

    This protects older learner records when new profile fields are added.
    """

    profile = _default_profile()

    if isinstance(saved_profile, dict):
        profile.update(saved_profile)

    return profile


def _merge_progress(
    saved_progress: Any,
) -> dict[str, dict[str, Any]]:
    """
    Merge saved course progress onto the current course schema.

    Existing courses receive all current default fields.

    Unknown courses are preserved rather than deleted.
    """

    progress = _default_progress()

    if not isinstance(saved_progress, dict):
        return progress

    for course_id, saved_course in saved_progress.items():

        if not isinstance(saved_course, dict):
            continue

        course_progress = _default_course_progress()
        course_progress.update(saved_course)

        # Preserve compatibility with older or malformed progress records.
        # The new v1.4 structures must always remain dictionaries.
        if not isinstance(course_progress.get("diagnostics"), dict):
            course_progress["diagnostics"] = {}
        if not isinstance(course_progress.get("lesson_assessments"), dict):
            course_progress["lesson_assessments"] = {}
        if not isinstance(course_progress.get("practice_attempts"), dict):
            course_progress["practice_attempts"] = {}
        if not isinstance(course_progress.get("skill_confirmation_attempts"), list):
            course_progress["skill_confirmation_attempts"] = []
        if not isinstance(course_progress.get("lesson_screen_progress"), dict):
            course_progress["lesson_screen_progress"] = {}
        active_lesson_id = course_progress.get("active_lesson_id")
        if not isinstance(active_lesson_id, str) or not active_lesson_id.strip():
            course_progress["active_lesson_id"] = None

        progress[course_id] = course_progress

    return progress


def _merge_settings(
    saved_settings: Any,
) -> dict[str, Any]:
    """
    Merge saved settings onto the current settings schema.
    """

    settings = _default_settings()

    if isinstance(saved_settings, dict):
        settings.update(saved_settings)

    # One-time migration: Inter was the previous product default. Move only
    # records that have not yet been migrated and still use that old default;
    # preserve later, explicit typography choices.
    font_migration_key = "_space_grotesk_default_migrated"
    if not settings.get(font_migration_key):
        if settings.get("font_family") == "Inter":
            settings["font_family"] = "Space Grotesk"
        settings[font_migration_key] = True

    # Persisted records may contain older string booleans or malformed values.
    # Normalize known fields before UI code consumes them, while preserving
    # unknown keys for forward compatibility.
    for key, default in SETTINGS_DEFAULTS.items():
        settings[key] = safe_setting_value(key, settings.get(key, default))

    return settings


def _sanitize_notes(
    saved_notes: Any,
) -> list[dict[str, Any]]:
    """Restore note records with unique IDs while preserving note content."""
    if not isinstance(saved_notes, list):
        return []

    notes = [dict(note) for note in saved_notes if isinstance(note, dict)]
    reserved_ids: set[str] = set()
    max_numeric_id = 0
    for note in notes:
        note_id = note.get("id")
        valid_id = (
            (isinstance(note_id, int) and not isinstance(note_id, bool))
            or (isinstance(note_id, str) and bool(note_id.strip()) and len(note_id) <= 100)
        )
        if valid_id:
            reserved_ids.add(str(note_id))
            if isinstance(note_id, int) and not isinstance(note_id, bool):
                max_numeric_id = max(max_numeric_id, note_id)

    seen_ids: set[str] = set()
    next_id = max_numeric_id + 1
    for note in notes:
        note_id = note.get("id")
        valid_id = (
            (isinstance(note_id, int) and not isinstance(note_id, bool))
            or (isinstance(note_id, str) and bool(note_id.strip()) and len(note_id) <= 100)
        )
        identity = str(note_id) if valid_id else ""
        if not valid_id or identity in seen_ids:
            while str(next_id) in reserved_ids or str(next_id) in seen_ids:
                next_id += 1
            note_id = next_id
            identity = str(note_id)
            next_id += 1
            note["id"] = note_id
        seen_ids.add(identity)

    return notes


def _sanitize_note_folders(saved_folders: Any) -> list[dict[str, Any]]:
    """Restore flat note folders with unique positive integer IDs."""
    if not isinstance(saved_folders, list):
        return []

    folders = [
        dict(folder)
        for folder in saved_folders
        if isinstance(folder, dict) and isinstance(folder.get("name"), str)
    ]
    reserved_ids = {
        folder_id
        for folder in folders
        if isinstance((folder_id := folder.get("id")), int)
        and not isinstance(folder_id, bool)
        and folder_id > 0
    }
    seen_ids: set[int] = set()
    next_id = max(reserved_ids, default=0) + 1

    for folder in folders:
        folder_id = folder.get("id")
        valid_id = (
            isinstance(folder_id, int)
            and not isinstance(folder_id, bool)
            and folder_id > 0
        )
        if not valid_id or folder_id in seen_ids:
            while next_id in reserved_ids or next_id in seen_ids:
                next_id += 1
            folder_id = next_id
            next_id += 1
            folder["id"] = folder_id
        seen_ids.add(folder_id)

    return folders


def _normalize_note_folder_references(
    notes: list[dict[str, Any]],
    folders: list[dict[str, Any]],
) -> None:
    """Move invalid or ambiguous folder references to Unfiled."""
    valid_folder_ids = {
        folder.get("id")
        for folder in folders
        if isinstance(folder.get("id"), int)
        and not isinstance(folder.get("id"), bool)
    }
    for note in notes:
        folder_id = note.get("folder_id")
        if (
            folder_id is None
            or isinstance(folder_id, bool)
            or not isinstance(folder_id, int)
            or folder_id not in valid_folder_ids
        ):
            # Keep the restored schema consistent for older notes that never
            # stored a folder_id field.
            note["folder_id"] = None


def _derive_next_note_id(
    notes: list[dict[str, Any]],
) -> int:
    """
    Calculate the next safe numeric note ID.

    This prevents duplicate IDs when restoring older data.
    """

    numeric_ids: list[int] = []

    for note in notes:

        note_id = note.get("id")

        if (
            isinstance(note_id, int)
            and not isinstance(note_id, bool)
        ):
            numeric_ids.append(note_id)

    used_ids = {
        str(note.get("id"))
        for note in notes
        if note.get("id") is not None
    }
    next_id = max(numeric_ids, default=0) + 1
    while str(next_id) in used_ids:
        next_id += 1
    return next_id


# ===========================================================================
# PERSISTENT STATE SERIALIZATION
# ===========================================================================

def _build_default_persistent_state() -> dict[str, Any]:
    """Build a clean learner bundle using the current application defaults."""
    return {
        "profile": _default_profile(),
        "progress": _default_progress(),
        "flashcard_library": flashcard_logic.empty_library(),
        "notes": [],
        "whiteboards": [],
        "note_folders": [],
        "next_note_folder_id": 1,
        "milestones": [],
        "next_milestone_id": 1,
        "settings": _default_settings(),
        "streak_garden": default_garden_state(),
        "next_note_id": 1,
    }


def _build_persistent_state() -> dict[str, Any]:
    """
    Build the durable learner-state bundle sent to persistence.py.

    Transient UI state and lesson-flow state are deliberately excluded.

    deepcopy() prevents accidental mutation of the object being prepared
    for persistence while the current Streamlit run continues.
    """

    return {
        "profile": deepcopy(
            st.session_state.profile
        ),
        "progress": deepcopy(
            st.session_state.progress
        ),
        "flashcard_library": deepcopy(
            flashcard_logic.normalize_library(st.session_state.get("flashcard_library"))
        ),
        "notes": deepcopy(
            st.session_state.notes
        ),
        "whiteboards": deepcopy(
            st.session_state.whiteboards
        ),
        "note_folders": deepcopy(
            st.session_state.note_folders
        ),
        "next_note_folder_id": int(
            st.session_state.next_note_folder_id
        ),
        "milestones": deepcopy(
            st.session_state.milestones
        ),
        "next_milestone_id": int(
            st.session_state.next_milestone_id
        ),
        "settings": deepcopy(
            st.session_state.settings
        ),
        "streak_garden": deepcopy(
            st.session_state.streak_garden
        ),
        "next_note_id": int(
            st.session_state.next_note_id
        ),
    }


def build_learner_data_export_json() -> str:
    """Return the current learner's durable data snapshot as JSON.

    The identity and loaded-state checks prevent exporting a previous
    authenticated user's session data after an account switch. The export
    intentionally excludes session-only UI state and authentication tokens.
    """
    if not persistence._is_logged_in():
        raise RuntimeError("Sign in before downloading learner data.")

    user_id = persistence.get_user_id()
    if not st.session_state.get("_persistent_state_loaded", False):
        raise RuntimeError("Learner data is not fully loaded; retry before exporting.")

    loaded_user_id = st.session_state.get("_persistent_user_id")
    if not loaded_user_id or loaded_user_id != user_id:
        raise RuntimeError(
            "The loaded learner data does not match the current account. "
            "Export was blocked."
        )

    from privacy_export import build_privacy_export_json

    return build_privacy_export_json(
        _build_persistent_state(),
        last_saved_at=st.session_state.get("_persistent_updated_at"),
        includes_unsaved_changes=has_pending_persistence(),
    )


# ===========================================================================
# DIRTY-STATE MANAGEMENT
# ===========================================================================

def save_lesson_input_draft(course_id: str, lesson_id: str, input_id: str, widget_key: str, input_type: str) -> None:
    """Capture a learner's unfinished answer in the existing per-learner progress record.

    This is server-side autosave: Streamlit must first receive the widget event.
    Browser-local crash recovery is a separate layer and is not implied here.
    """
    if not all(isinstance(value, str) and value.strip() for value in (
        course_id, lesson_id, input_id, widget_key, input_type
    )):
        return
    value = st.session_state.get(widget_key)
    if isinstance(value, str) and len(value) > 20000:
        value = value[:20000]
    if isinstance(value, (list, tuple)) and len(value) > 100:
        value = list(value)[:100]
    course_progress = get_course_progress(course_id)
    drafts = course_progress.setdefault("lesson_drafts", {})
    lesson_drafts = drafts.setdefault(lesson_id, {})
    lesson_drafts[input_id] = {
        "value": deepcopy(value),
        "input_type": input_type,
        "updated_at": datetime.now(timezone.utc).isoformat(),
    }
    mark_persistent_dirty()


def get_lesson_input_draft(progress: dict[str, Any], course_id: str, lesson_id: str, input_id: str) -> dict[str, Any]:
    """Return a defensive copy of one saved unfinished lesson input."""
    course_progress = progress.get(course_id, {}) if isinstance(progress, dict) else {}
    drafts = course_progress.get("lesson_drafts", {}) if isinstance(course_progress, dict) else {}
    lesson_drafts = drafts.get(lesson_id, {}) if isinstance(drafts, dict) else {}
    draft = lesson_drafts.get(input_id, {}) if isinstance(lesson_drafts, dict) else {}
    return deepcopy(draft) if isinstance(draft, dict) else {}


def mark_persistent_dirty() -> None:
    """
    Mark durable learner state as changed.

    This function does NOT contact Supabase.

    It simply tells the end-of-run autosave system that a database write
    is required.

    Typical callers:
    - profile save
    - settings change
    - note create/edit/delete
    - question progress update
    - lesson completion
    """

    st.session_state["_persistent_dirty"] = True
    if st.session_state.get("_persistent_conflict", False):
        st.session_state["_persistent_save_status"] = "conflict"
        return
    st.session_state["_persistent_save_status"] = "pending"
    st.session_state["_persistent_save_error"] = None


def has_pending_persistence() -> bool:
    """
    Return True when durable learner state has not been successfully saved.
    """

    return bool(
        st.session_state.get(
            "_persistent_dirty",
            False,
        )
    )


# ===========================================================================
# ACTUAL SAVE
# ===========================================================================

def persist_learner_state() -> None:
    """
    Save the current authenticated learner's durable state.

    The authenticated user ID is derived internally by persistence.py from
    the OIDC identity.

    This function intentionally raises when persistence fails.

    flush_persistent_save() is responsible for catching the failure and
    preserving the dirty state for a later retry.
    """

    if not persistence._is_logged_in():
        raise RuntimeError(
            "Cannot persist learner state without authentication."
        )

    user_id = persistence.get_user_id()

    known_user_id = st.session_state.get(
        "_persistent_user_id"
    )

    if (
        known_user_id is not None
        and known_user_id != user_id
    ):
        raise RuntimeError(
            "The authenticated user changed during the session. "
            "Refusing to overwrite learner data."
        )

    persistent_state = _build_persistent_state()

    updated_at = persistence.save_progress(
        persistent_state,
        expected_updated_at=st.session_state.get("_persistent_updated_at"),
        record_exists=bool(st.session_state.get("_persistent_row_exists", False)),
    )
    st.session_state["_persistent_updated_at"] = updated_at
    st.session_state["_persistent_row_exists"] = True


# ===========================================================================
# AUTOSAVE FLUSH
# ===========================================================================

def flush_persistent_save() -> bool:
    """
    Save durable state when a meaningful change is pending.

    This should be called once near the end of app.py's main() function.

    Returns:
        True  → no pending changes, or save succeeded.
        False → save failed and changes remain marked dirty.
    """

    if not has_pending_persistence():
        return True

    if st.session_state.get("_persistent_conflict", False):
        st.session_state["_persistent_save_status"] = "conflict"
        return False

    st.session_state["_persistent_save_status"] = "saving"
    st.session_state["_persistent_save_error"] = None

    try:
        persist_learner_state()

    except persistence.ConcurrentProgressUpdateError as exc:
        st.session_state["_persistent_dirty"] = True
        st.session_state["_persistent_conflict"] = True
        st.session_state["_persistent_save_status"] = "conflict"
        st.session_state["_persistent_save_error"] = str(exc)
        return False

    except Exception as exc:
        # Dirty remains True so the session does not falsely claim that
        # the learner's changes have been saved.
        st.session_state["_persistent_dirty"] = True
        st.session_state["_persistent_save_status"] = "error"
        st.session_state["_persistent_save_error"] = str(exc)
        return False

    # ---------------------------------------------------------------
    # Save succeeded
    # ---------------------------------------------------------------

    st.session_state["_persistent_dirty"] = False
    st.session_state["_persistent_conflict"] = False

    st.session_state["_persistent_save_status"] = "saved"
    st.session_state["_persistent_save_error"] = None
    st.session_state["_persistent_conflict"] = False

    st.session_state["_persistent_last_saved_at"] = (
        datetime.now(timezone.utc).isoformat()
    )

    st.session_state["_persistent_save_count"] = (
        st.session_state.get(
            "_persistent_save_count",
            0,
        ) + 1
    )

    return True


# ===========================================================================
# LOAD PERSISTENT STATE
# ===========================================================================

def load_saved_learner_state(*, force_reload: bool = False) -> None:
    """
    Load durable learner state from Supabase.

    This function is safe to call on every Streamlit rerun because it
    performs the actual database read only once per session.

    For a first-time learner:
        - defaults remain in session state
        - the state is marked dirty
        - the normal end-of-run autosave creates the database record

    This prevents the loading stage from having to perform a separate
    database write before the rest of the application renders.
    """

    # Resolve the authenticated identity before deciding whether the
    # current session has already loaded learner data. Streamlit session
    # state can outlive an authentication change within the same browser
    # session, so the loaded flag alone is not a sufficient cache key.
    user_id = persistence.get_user_id()

    reset_same_user_after_success = False
    if st.session_state.get("_persistent_state_loaded", False):
        loaded_user_id = st.session_state.get("_persistent_user_id")

        if loaded_user_id == user_id:
            if not force_reload:
                return
            # Fetch and validate the latest row before discarding local edits.
            # A network or data-format error must leave the current session intact.
            reset_same_user_after_success = True
        else:
            # An authentication switch is different: never retain one learner's
            # data in a session now authenticated as another learner.
            st.session_state.clear()
            init_session_state()

    # ---------------------------------------------------------------
    # Authentication
    # ---------------------------------------------------------------

    # ---------------------------------------------------------------
    # Load database record
    # ---------------------------------------------------------------

    saved_record = persistence.load_progress_record()
    saved = saved_record.get("progress")

    if not isinstance(saved, dict):
        raise RuntimeError(
            "Persistent learner state has an invalid top-level format."
        )

    if reset_same_user_after_success:
        st.session_state.clear()
        init_session_state()

    # ---------------------------------------------------------------
    st.session_state["_persistent_updated_at"] = saved_record.get("updated_at")
    st.session_state["_persistent_row_exists"] = bool(saved_record.get("exists"))

    # ---------------------------------------------------------------
    # First-time learner
    # ---------------------------------------------------------------

    if not saved:

        st.session_state["_persistent_user_id"] = user_id

        st.session_state["_persistent_state_loaded"] = True

        # No row exists yet.
        # Keep defaults and let the normal autosave flush create it.
        mark_persistent_dirty()

        return

    # ---------------------------------------------------------------
    # Backward compatibility
    # ---------------------------------------------------------------
    #
    # Very old prototype records may contain only the course-progress
    # dictionary directly inside the progress JSON column.
    #
    # A full v1.1/v1.2 record looks like:
    #
    # {
    #     "profile": ...,
    #     "progress": ...,
    #     "notes": ...,
    #     "settings": ...,
    #     "next_note_id": ...
    # }
    #
    # A legacy progress-only record may instead look like:
    #
    # {
    #     "course_a": {...},
    #     "course_b": {...}
    # }
    # ---------------------------------------------------------------

    full_state_keys = {
        "profile",
        "progress",
        "notes",
        "whiteboards",
        "settings",
        "next_note_id",
        "streak_garden",
        "flashcard_library",
    }

    looks_like_full_state = any(
        key in saved
        for key in full_state_keys
    )

    if not looks_like_full_state:

        # Legacy progress-only record.
        st.session_state.progress = _merge_progress(
            saved
        )

    else:

        # -----------------------------------------------------------
        # Profile
        # -----------------------------------------------------------

        st.session_state.profile = _merge_profile(
            saved.get("profile")
        )

        # -----------------------------------------------------------
        # Course progress
        # -----------------------------------------------------------

        st.session_state.progress = _merge_progress(
            saved.get("progress")
        )

        # -----------------------------------------------------------
        # Notes
        # -----------------------------------------------------------

        restored_notes = _sanitize_notes(
            saved.get("notes")
        )

        st.session_state.notes = restored_notes
        # Whiteboards are validated before restoration because the canvas
        # sends editable objects from the browser into the durable JSON bundle.
        st.session_state.whiteboards = whiteboard_data.sanitize_boards(
            saved.get("whiteboards", [])
        )

        # Folder data was introduced after the original notes schema.
        # Missing or malformed fields safely default to an empty list.
        st.session_state.note_folders = _sanitize_note_folders(
            saved.get("note_folders", [])
        )

        saved_next_folder_id = saved.get("next_note_folder_id", 1)
        max_folder_id = max(
            [folder["id"] for folder in st.session_state.note_folders],
            default=0,
        )
        st.session_state.next_note_folder_id = max(
            saved_next_folder_id
            if isinstance(saved_next_folder_id, int)
            and not isinstance(saved_next_folder_id, bool)
            and saved_next_folder_id >= 1
            else 1,
            max_folder_id + 1,
        )

        # Milestones are stored inside the existing learner JSON bundle.
        # Missing values from older accounts safely migrate to an empty list.
        st.session_state.milestones = milestone_logic.sanitize_milestones(
            saved.get("milestones", [])
        )
        saved_next_milestone_id = saved.get("next_milestone_id", 1)
        st.session_state.next_milestone_id = max(
            saved_next_milestone_id
            if isinstance(saved_next_milestone_id, int)
            and not isinstance(saved_next_milestone_id, bool)
            and saved_next_milestone_id >= 1
            else 1,
            milestone_logic.next_milestone_id(st.session_state.milestones),
        )

        # Notes referencing a deleted/unknown folder are returned to Unfiled.
        _normalize_note_folder_references(
            st.session_state.notes,
            st.session_state.note_folders,
        )

        # -----------------------------------------------------------
        # Settings
        # -----------------------------------------------------------

        st.session_state.settings = _merge_settings(
            saved.get("settings")
        )

        # Versioned Streak Garden data is additive; older accounts receive
        # an empty garden without changing their existing learner progress.
        st.session_state.streak_garden = sanitize_garden_state(
            saved.get("streak_garden")
        )
        # Flashcards are additive: accounts created before this feature receive
        # an empty library, while malformed records are safely normalized.
        st.session_state.flashcard_library = flashcard_logic.normalize_library(
            saved.get("flashcard_library")
        )

        # -----------------------------------------------------------
        # Note ID
        # -----------------------------------------------------------

        saved_next_note_id = saved.get(
            "next_note_id"
        )

        derived_next_note_id = _derive_next_note_id(
            restored_notes
        )

        if (
            isinstance(
                saved_next_note_id,
                int,
            )
            and not isinstance(
                saved_next_note_id,
                bool,
            )
            and saved_next_note_id >= 1
        ):
            st.session_state.next_note_id = max(
                saved_next_note_id,
                derived_next_note_id,
            )

        else:
            st.session_state.next_note_id = (
                derived_next_note_id
            )

    # ---------------------------------------------------------------
    # Identity bookkeeping
    # ---------------------------------------------------------------

    st.session_state["_persistent_user_id"] = user_id

    st.session_state["_persistent_state_loaded"] = True

    # The restored data already matches the database.
    st.session_state["_persistent_dirty"] = False

    st.session_state["_persistent_save_status"] = "saved"
    st.session_state["_persistent_save_error"] = None
    st.session_state["_persistent_conflict"] = False


# ===========================================================================
# SAVE STATUS UI
# ===========================================================================

def render_save_status() -> None:
    """
    Display a compact learner-facing persistence status.

    Intended for a sidebar or another unobtrusive application area.
    """

    status = st.session_state.get(
        "_persistent_save_status",
        "saved",
    )

    error = st.session_state.get(
        "_persistent_save_error"
    )

    if status == "pending":

        st.caption(
            "Saving changes..."
        )

    elif status == "saving":

        st.caption(
            "Saving..."
        )

    elif status == "conflict":
        st.error("Your saved learner data changed in another session.")
        st.caption(
            "This session's unsaved changes have not been written. To protect the "
            "newer saved data, reload it before continuing. Reloading discards the "
            "unsaved changes in this session."
        )
        if st.button(
            "Discard local changes and reload latest data",
            key="reload_after_persistence_conflict",
            type="primary",
        ):
            try:
                load_saved_learner_state(force_reload=True)
            except Exception as exc:
                st.session_state["_persistent_save_status"] = "conflict"
                st.session_state["_persistent_save_error"] = str(exc)
                st.error("Could not reload the latest saved data. Your local session remains open.")
            else:
                st.rerun()

    elif status == "error":

        st.error(
            "Couldn't save your changes."
        )

        if error:
            st.caption(
                f"Save error: {error}"
            )

        if st.button(
            "Retry save",
            key="retry_persistent_save",
        ):
            flush_persistent_save()
            st.rerun()

    # Successful saves are confirmed with a temporary toast from app.py.
    # Keep the sidebar reserved for pending, saving, and error states so a
    # stale "Saved" label is not mistaken for a fresh confirmation.


# ===========================================================================
# DEVELOPMENT DIAGNOSTICS
# ===========================================================================

def get_persistence_debug_state() -> dict[str, Any]:
    """
    Return non-secret persistence diagnostics for development/testing.

    This is safe to display in a developer-only diagnostics panel.

    It deliberately does NOT return:
    - OAuth tokens
    - Supabase keys
    - passwords
    - full learner state
    """

    return {
        "loaded": bool(
            st.session_state.get(
                "_persistent_state_loaded",
                False,
            )
        ),
        "user_id": st.session_state.get(
            "_persistent_user_id"
        ),
        "dirty": bool(
            st.session_state.get(
                "_persistent_dirty",
                False,
            )
        ),
        "save_status": st.session_state.get(
            "_persistent_save_status",
            "saved",
        ),
        "save_error": st.session_state.get(
            "_persistent_save_error"
        ),
        "last_saved_at": st.session_state.get(
            "_persistent_last_saved_at"
        ),
        "save_count": st.session_state.get(
            "_persistent_save_count",
            0,
        ),
    }


# ===========================================================================
# TRANSIENT STATE RESET
# ===========================================================================

def reset_transient_learning_state() -> None:
    """
    Clear temporary lesson/UI state without deleting durable learner data.

    Durable state such as profile, progress, notes, and settings remains
    untouched.
    """

    st.session_state.current_course = None
    st.session_state.current_lesson = None
    st.session_state.lesson_flow = None

    st.session_state.selected_note_id = None
    st.session_state.selected_note_folder_id = None
    st.session_state.note_editor_open = False
    st.session_state.note_draft_title = ""

    st.session_state.play_sound_once = False