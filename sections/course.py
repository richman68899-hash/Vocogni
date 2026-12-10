"""
sections/course.py — Course detail + interactive lesson flow.

Vocogni Version 1.4.0
- Adds one-time lesson diagnostics and explicit placement results.
- Routes the initial learning path according to diagnostic outcomes.
- Records a separate baseline and post-lesson practice checkpoint.

Covers:
- Course View
- Interactive Learning
- Real-World Application

A lesson moves through four stages:

    intro -> question -> feedback -> complete
                 ^___________|
           (loops per question)

When Settings > Feedback is "After submission", the feedback stage is
skipped per-question and a combined results summary is shown at the
complete stage.

V1.2.0 persistence behavior:
- Durable progress mutations are marked with state.mark_persistent_dirty().
- Answer submission flushes persistence before rerunning the lesson UI.
- Lesson completion is persisted through app.py's end-of-run autosave.
- Navigation-only reruns remain session-only.
- Logout remains a final safety save through app.py.

Important:
    st.rerun() immediately stops the current script execution.
    Therefore, when a durable mutation is followed immediately by a
    required rerun, this module explicitly flushes persistence first.
"""

from __future__ import annotations

from datetime import datetime, timezone
from uuid import uuid4

from i18n import st
import data
import diagnostics
import chemistry_grading
import math_grading
import quadratics_visuals
import clock_visuals
import learning_memory
import logic
import question_engine
import state
import intervention_tracking
import mistake_reflections
import feedback_guidance
import learner_help
import transfer_check
import learning_measurement
from . import revision_sprint as revision_sprint_section


# ===========================================================================
# PERSISTENCE / RERUN HELPERS
# ===========================================================================

def _rerun_after_persistence() -> None:
    """
    Flush pending durable state before forcing a rerun.

    If persistence fails, do not rerun. Keeping the current execution
    alive allows the save error to remain visible and preserves the
    dirty state for a later retry.
    """

    success = state.flush_persistent_save()

    if success:
        st.rerun()


def _record_learning_intervention(
    course_id,
    lesson,
    flow,
    intervention_type,
    *,
    question=None,
    skill_id=None,
    question_id=None,
    event_suffix="",
) -> None:
    """Record an actual learner-visible support exposure without answer content."""
    if question is not None:
        question_id = str(question.get("id") or "") or None
        source_lesson_id = str(question.get("source_lesson_id") or lesson["id"])
        metadata = question_engine.attempt_metadata(
            question_id or "",
            course_id=course_id,
            lesson_id=source_lesson_id,
        )
        # Only current VQE-verified metadata may connect a support event to a skill.
        skill_id = (
            metadata.get("skill_id")
            if metadata.get("verification_status") == "verified"
            else None
        )

    attempt_number = int(flow.get("attempt_number", 1) or 1)
    identity = ":".join(
        str(part or "")
        for part in (
            course_id,
            lesson["id"],
            attempt_number,
            intervention_type,
            question_id or "lesson",
            event_suffix,
        )
    )
    created = intervention_tracking.record_intervention(
        st.session_state.progress,
        course_id=course_id,
        lesson_id=lesson["id"],
        intervention_type=intervention_type,
        event_id=identity,
        skill_id=skill_id,
        question_id=question_id,
        attempt_number=attempt_number,
    )
    if created:
        state.mark_persistent_dirty()


def _record_lesson_intervention(course_id, lesson, flow, intervention_type) -> None:
    """Record lesson-wide support against each distinct verified skill in the lesson."""
    seen_skills = set()
    for record in question_engine.iter_question_records(
        course_id=course_id,
        lesson_id=lesson["id"],
    ):
        if record.get("verification_status") != "verified":
            continue
        question = record.get("question", {})
        skill_id = question.get("skill_id")
        if not skill_id or skill_id in seen_skills:
            continue
        seen_skills.add(skill_id)
        _record_learning_intervention(
            course_id,
            lesson,
            flow,
            intervention_type,
            question={
                "id": record.get("question_id"),
                "skill_id": skill_id,
            },
        )
    if not seen_skills:
        _record_learning_intervention(
            course_id, lesson, flow, intervention_type
        )


def _previous_transfer_question_ids(progress, course_id) -> set[str]:
    """Return transfer question IDs already completed in this course."""
    course_progress = progress.get(course_id, {}) if isinstance(progress, dict) else {}
    if not isinstance(course_progress, dict):
        return set()
    checks = course_progress.get("transfer_checks", [])
    if not isinstance(checks, list):
        return set()
    return {
        str(item.get("question_id"))
        for item in checks
        if isinstance(item, dict) and item.get("question_id")
    }


def _next_learning_lesson(progress, course_id):
    """Return the next lesson, skipping a completed course-entry diagnostic."""
    course = data.get_course(course_id)
    if course is None:
        return None

    next_lesson = logic.next_incomplete_lesson(progress, course_id)
    diagnostic_id = logic.course_diagnostic_lesson_id(course_id)
    if (
        diagnostic_id
        and logic.course_diagnostic_completed(progress, course_id)
        and next_lesson
        and next_lesson.get("id") == diagnostic_id
    ):
        completed = set(progress.get(course_id, {}).get("completed_lessons", []))
        return next(
            (
                lesson for lesson in course["lessons"]
                if lesson.get("id") != diagnostic_id
                and lesson.get("id") not in completed
            ),
            None,
        )
    return next_lesson


# ===========================================================================
# COURSE DETAIL
# ===========================================================================

def render_course_detail() -> None:
    """
    Render the selected course and its lesson list.
    """

    course_id = st.session_state.current_course

    course = data.get_course(course_id)

    if course is None:

        st.session_state.current_course = None
        st.rerun()
        return

    progress = st.session_state.progress

    pct = logic.course_lesson_progress_percent(
        progress,
        course_id,
    )

    # -----------------------------------------------------------------------
    # Back to courses
    # -----------------------------------------------------------------------

    if st.button(
        "← Back to courses",
        key="back_to_courses",
    ):

        st.session_state.current_course = None
        st.rerun()

    # -----------------------------------------------------------------------
    # Course heading
    # -----------------------------------------------------------------------

    st.markdown(
        f"<h1>{course['title']}</h1>",
        unsafe_allow_html=True,
    )

    st.markdown(
        f"<p class='vc-page-intro'>{course['short_description']}</p>",
        unsafe_allow_html=True,
    )
    st.caption(
        f"{course.get('category_label', 'Other')} · "
        f"{course.get('subject_label', 'Other')} · "
        f"{course.get('lesson_count', len(course['lessons']))} lessons · "
        f"{course.get('level', 'Level not specified')} · "
        f"{course.get('curriculum', 'General')}"
    )

    st.progress(pct)

    st.markdown(
        f"<span class='vc-muted'>{pct}% complete</span>",
        unsafe_allow_html=True,
    )

    st.markdown(
        "<h3 style='margin-top:1.3rem;'>Lessons</h3>",
        unsafe_allow_html=True,
    )

    # -----------------------------------------------------------------------
    # Lesson state
    # -----------------------------------------------------------------------

    prog = progress.get(
        course_id,
        {},
    )

    completed = set(
        prog.get(
            "completed_lessons",
            [],
        )
    )

    next_lesson = _next_learning_lesson(progress, course_id)
    diagnostic_lesson_id = logic.course_diagnostic_lesson_id(course_id)
    diagnostic_done = logic.course_diagnostic_completed(progress, course_id)
    next_lesson_id = next_lesson["id"] if next_lesson else None

    quick_target = None
    quick_is_diagnostic = bool(diagnostic_lesson_id and not diagnostic_done)
    if quick_is_diagnostic:
        quick_target, _ = data.get_lesson(course_id, diagnostic_lesson_id)
    else:
        quick_target = next_lesson

    if quick_target:
        quick_label = (
            "Take the quick starting check"
            if quick_is_diagnostic
            else f"Continue: {quick_target.get('title', 'next lesson')}"
        )
        if quick_is_diagnostic:
            st.info(
                "Start with a short check of what you already know. "
                "It helps choose a suitable starting point; it is not a graded school test."
            )
        else:
            st.caption("Pick up where you left off, or choose another available lesson below.")
        if st.button(
            quick_label,
            key=f"course_quick_continue_{course_id}",
            type="primary",
        ):
            target_id = quick_target["id"]
            st.session_state.current_lesson = target_id
            flow = state.new_lesson_flow(course_id, target_id)
            if quick_is_diagnostic:
                flow["launch_mode"] = "course_diagnostic"
            st.session_state.lesson_flow = flow
            st.rerun()

    # -----------------------------------------------------------------------
    # Lesson list
    # -----------------------------------------------------------------------

    if course_id == "word_problems":
        _render_course_diagnostic_row(course_id, progress)

    diagnostic_lesson_id = logic.course_diagnostic_lesson_id(course_id)
    if diagnostic_lesson_id:
        _render_course_diagnostic_row(course_id, progress)

    for idx, lesson in enumerate(
        course["lessons"]
    ):

        _render_lesson_row(
            course_id,
            lesson,
            idx,
            progress,
            completed,
            next_lesson_id,
            display_index=(idx + 2 if diagnostic_lesson_id else idx + 1),
        )

    # -----------------------------------------------------------------------
    # Course completed
    # -----------------------------------------------------------------------

    if next_lesson is None:
        if logic.course_diagnostic_completed(progress, course_id):
            st.markdown(
                "<div class='vc-card' style='margin-top:0.5rem;'>"
                "You've completed every item in this course. "
                "Check the Progress page for a full breakdown of how you did."
                "</div>",
                unsafe_allow_html=True,
            )
        else:
            st.info("Complete the course-entry check to unlock the course's learning lessons.")

    # Revision Sprints reuse authored questions, existing grading rules, and
    # the current durable practice-history schema.
    revision_sprint_section.render(course, progress)


def _render_course_diagnostic_row(course_id, progress) -> None:
    """Render the saved one-time diagnostic as the first item in a course."""
    course = data.get_course(course_id)
    diagnostic_lesson_id = logic.course_diagnostic_lesson_id(course_id)
    if not course or not diagnostic_lesson_id:
        return

    course_progress = progress.get(course_id, {})
    result = course_progress.get("diagnostics", {}).get(diagnostic_lesson_id)
    done = result is not None
    row_class = "vc-lesson-row" if done else "vc-lesson-row vc-lesson-row--current"
    status_icon = "✓" if done else ""
    status_text = (
        "Completed — starting point saved"
        if done
        else "First step — helps choose where to begin"
    )
    status_class = "vc-status--complete" if done else ""
    icon_markup = (
        f"<span class='vc-status__icon' aria-hidden='true'>{status_icon}</span>"
        if status_icon else ""
    )

    col_info, col_action = st.columns([3, 1], vertical_alignment="center")
    with col_info:
        st.markdown(
            f"<div class='{row_class}'><div>"
            f"<strong>1. Diagnostic — {course['title']}</strong><br>"
            f"<span class='vc-status {status_class}'>{icon_markup}<span>{status_text}</span></span>"
            f"</div></div>",
            unsafe_allow_html=True,
        )

    with col_action:
        label = "View check" if done else "Start quick check"
        if st.button(label, key=f"course_diagnostic_{course_id}", use_container_width=True):
            st.session_state.current_lesson = diagnostic_lesson_id
            flow = state.new_lesson_flow(course_id, diagnostic_lesson_id)
            flow["launch_mode"] = "course_diagnostic"
            st.session_state.lesson_flow = flow
            st.rerun()


# ===========================================================================
# LESSON ROW
# ===========================================================================

def _render_lesson_row(
    course_id,
    lesson,
    idx,
    progress,
    completed,
    next_lesson_id,
    display_index=None,
) -> None:
    """
    Render one lesson row.
    """

    if display_index is None:
        display_index = idx + 1

    diagnostic_lesson_id = logic.course_diagnostic_lesson_id(course_id)
    diagnostic_done = logic.course_diagnostic_completed(progress, course_id)
    is_done = lesson["id"] in completed

    unlocked = logic.is_lesson_unlocked(
        progress,
        course_id,
        idx,
    )
    # Preserve access to lessons learners had already completed before this
    # release, but require the diagnostic before starting new course lessons.
    if is_done:
        unlocked = True
    elif diagnostic_lesson_id and not diagnostic_done:
        unlocked = False

    is_current = lesson["id"] == next_lesson_id

    row_class = "vc-lesson-row"

    if not unlocked:

        row_class += " vc-lesson-row--locked"

    elif is_current:

        row_class += " vc-lesson-row--current"

    # -----------------------------------------------------------------------
    # Status
    # -----------------------------------------------------------------------

    status_icon = ""
    status_class = ""

    if is_done:
        status_icon = "✓"
        status_class = "vc-status--complete"
        status_text = "Completed"

    elif not unlocked:
        status_icon = "🔒"
        status_class = "vc-status--locked"
        status_text = (
            "Complete the diagnostic first"
            if diagnostic_lesson_id and not diagnostic_done
            else "Locked — finish the previous lesson first"
        )

    elif is_current:
        status_text = "Up next"

    else:
        status_text = ""

    icon_markup = (
        f"<span class='vc-status__icon' aria-hidden='true'>{status_icon}</span>"
        if status_icon else ""
    )
    status_markup = (
        f"<span class='vc-status {status_class}'>{icon_markup}<span>{status_text}</span></span>"
        if status_text else ""
    )

    # -----------------------------------------------------------------------
    # Kind badge
    # -----------------------------------------------------------------------

    kind_badge = (
        "<span class='vc-badge vc-badge--apply'>"
        "Real-World Challenge"
        "</span>"
        if lesson["kind"] == "application"
        else ""
    )

    # -----------------------------------------------------------------------
    # Layout
    # -----------------------------------------------------------------------

    col_info, col_action = st.columns(
        [3, 1],
        vertical_alignment="center",
    )

    with col_info:

        st.markdown(
            f"<div class='{row_class}'>"
            f"<div>"
            f"<strong>{display_index}. {lesson['title']}</strong> "
            f"{kind_badge}<br>"
            f"{status_markup}"
            f"</div>"
            f"</div>",
            unsafe_allow_html=True,
        )

    with col_action:

        if unlocked:

            label = (
                "Review"
                if is_done
                else (
                    "Continue"
                    if is_current
                    else "Start"
                )
            )

            if st.button(
                label,
                key=f"lesson_btn_{lesson['id']}",
                use_container_width=True,
            ):

                # These are session-only learning-flow changes.
                st.session_state.current_lesson = (
                    lesson["id"]
                )

                st.session_state.lesson_flow = (
                    state.new_lesson_flow(
                        course_id,
                        lesson["id"],
                    )
                )

                st.rerun()

        else:

            st.button(
                "Locked",
                key=f"locked_btn_{lesson['id']}",
                disabled=True,
                use_container_width=True,
            )


# ===========================================================================
# LESSON FLOW
# ===========================================================================

def render_lesson_flow() -> None:
    """Render a predictable hub -> diagnostic -> pathway -> practice flow."""
    flow = st.session_state.lesson_flow
    if not isinstance(flow, dict):
        current_course = st.session_state.get("current_course")
        current_lesson = st.session_state.get("current_lesson")
        if current_course and current_lesson:
            state.clear_active_lesson_resume(current_course, current_lesson)
        st.session_state.current_lesson = None
        st.session_state.lesson_flow = None
        st.rerun()
        return

    course_id, lesson_id = flow.get("course_id"), flow.get("lesson_id")
    course = data.get_course(course_id)
    lesson, _ = data.get_lesson(course_id, lesson_id)
    if course is None or lesson is None:
        if course_id and lesson_id:
            state.clear_active_lesson_resume(course_id, lesson_id)
        st.session_state.current_lesson = None
        st.session_state.lesson_flow = None
        st.rerun()
        return

    prog = state.get_course_progress(course_id)
    diagnostic_config = lesson.get("diagnostic")
    diagnostic_records = prog.setdefault("diagnostics", {})
    diagnostic_result = diagnostic_records.get(lesson_id)
    attempts = prog.setdefault("practice_attempts", {})
    lesson_attempts = attempts.setdefault(lesson_id, [])
    already_done = lesson_id in prog.get("completed_lessons", [])

    if st.button("← Back to course", key=f"back_to_course_{lesson_id}"):
        if not state.clear_active_lesson_resume(course_id, lesson_id):
            st.error("Your lesson is still open because its latest changes could not be saved. Retry saving before leaving.")
            return
        st.session_state.current_lesson = None
        st.session_state.lesson_flow = None
        st.rerun()

    launch_mode = flow.get("launch_mode")
    st.markdown(f"<span class='vc-muted'>{course['title']}</span>", unsafe_allow_html=True)
    display_title = f"Diagnostic — {course['title']}" if launch_mode == "course_diagnostic" else lesson["title"]
    st.markdown(f"<h2>{display_title}</h2>", unsafe_allow_html=True)

    if launch_mode == "course_diagnostic":
        if diagnostic_result is not None:
            _render_course_diagnostic_result(lesson, diagnostic_result)
        else:
            _render_diagnostic(lesson, course_id)
        return

    # Structured lessons across every course share the same three-screen flow.
    if lesson.get("worked_example") and (lesson.get("interactive_question") or lesson.get("practice_questions")):
        if diagnostic_config and diagnostic_result is None:
            st.info("Complete the course-entry check first. It helps select a suitable starting point for this lesson.")
            _render_diagnostic(lesson, course_id)
            return

        if not flow.get("structured_lesson"):
            _initialize_structured_lesson_flow(
                lesson, course_id, flow, diagnostic_result
            )

        if flow.get("view") == "attempt_complete":
            _render_attempt_complete(course, lesson, flow, diagnostic_result, lesson_attempts)
            return

        stage = flow.get("stage", "concept")
        if stage in ("concept", "worked_example"):
            _render_three_screen_lesson(lesson, flow, diagnostic_result, course_id)
        elif stage == "question":
            _render_question(lesson, flow, course_id)
        elif stage == "feedback":
            _render_feedback(lesson, flow, course_id)
        elif stage == "complete":
            _finish_practice_attempt(course, lesson, flow, course_id, diagnostic_result)
        else:
            flow["view"] = "structured_lesson"
            flow["stage"] = "concept"
            st.rerun()
        return

    # Legacy fallback remains available for any lesson not yet converted.
    if diagnostic_config and diagnostic_result is None:
        _render_diagnostic(lesson, course_id)
        return

    if diagnostic_config and diagnostic_result is not None:
        if flow.get("view") not in ("practice", "attempt_complete"):
            _render_lesson_hub(course, lesson, flow, diagnostic_result, lesson_attempts)
            return
    elif flow.get("view") not in ("practice", "attempt_complete"):
        flow["view"] = "hub"

    if flow.get("view") == "attempt_complete":
        _render_attempt_complete(course, lesson, flow, diagnostic_result, lesson_attempts)
        return

    if flow.get("view") == "practice":
        if not flow.get("active_questions"):
            route = flow.get("selected_pathway", "level_1")
            flow["active_questions"] = (
                diagnostics.get_pathway_questions(lesson, route)
                if diagnostic_config else lesson.get("questions", [])
            )
        stage = flow.get("stage", "intro")
        if stage == "intro":
            _render_intro(lesson, flow)
        elif stage == "question":
            _render_question(lesson, flow, course_id)
        elif stage == "feedback":
            _render_feedback(lesson, flow, course_id)
        elif stage == "complete":
            _finish_practice_attempt(course, lesson, flow, course_id, diagnostic_result)
        else:
            flow["stage"] = "intro"
            st.rerun()
        return

    _render_lesson_hub(course, lesson, flow, diagnostic_result, lesson_attempts)


def _render_lesson_hub(course, lesson, flow, diagnostic_result, attempts) -> None:
    """Stable lesson landing screen; diagnostics are never reset here."""
    st.markdown(f"<div class='{_box_class(lesson)}'>{lesson['explanation']}</div>", unsafe_allow_html=True)
    if diagnostic_result:
        st.markdown("### Your diagnostic")
        st.metric("Baseline score", f"{diagnostic_result.get('score', 0)} / {diagnostic_result.get('total', 5)}",
                  f"{diagnostic_result.get('percent', 0)}%")
        weaknesses = diagnostic_result.get("weaknesses", [])
        if weaknesses:
            st.markdown("**Skills to review**")
            for item in weaknesses:
                st.markdown(f"- **{item.get('skill_tag', 'Skill')}** — {item.get('recommended_action', 'Review this concept.')}")
        else:
            st.write("No weaknesses were flagged by this diagnostic.")
        unlocked = diagnostics.unlocked_pathways_for_score(diagnostic_result)
        labels = {key: value["label"] for key, value in diagnostics.PATHWAY_META.items()}
        st.markdown("### Choose a practice test")
        st.caption("You can repeat practice tests. Your original course-entry diagnostic stays unchanged.")
        selected = st.selectbox(
            "Unlocked practice tests",
            options=unlocked,
            format_func=lambda key: labels.get(key, key),
            key=f"hub_route_{lesson['id']}",
        )
        if st.button("Start practice test", type="primary", key=f"hub_start_{lesson['id']}"):
            _start_practice_attempt(lesson, flow, diagnostic_result, selected)
            st.rerun()
        if attempts:
            st.markdown("### Previous practice attempts")
            for i, attempt in enumerate(reversed(attempts), start=1):
                st.write(f"Attempt {len(attempts) - i + 1}: {attempt.get('correct', 0)}/{attempt.get('total', 0)} correct — {attempt.get('pathway_label', attempt.get('pathway', 'Practice'))}")
    else:
        if st.button("Begin lesson", type="primary", key=f"hub_start_{lesson['id']}"):
            flow.update({"view": "practice", "stage": "intro", "q_index": 0, "results": [],
                         "active_questions": lesson.get("questions", []), "attempt_number": 1})
            st.rerun()


def _select_structured_questions(lesson, diagnostic_result, course_id=None):
    """Select authored questions, using verified-only VQE retrieval for pilot lessons."""
    if course_id is None:
        # Keep the historical two-argument helper usable by tests and callers.
        course_id = next(
            (
                course.get("id")
                for course in data.all_courses_in_order()
                if any(item.get("id") == lesson.get("id") for item in course.get("lessons", []))
            ),
            None,
        )

    route = "standard"
    if lesson.get("diagnostic") and diagnostic_result:
        route = diagnostic_result.get(
            "selected_pathway",
            diagnostic_result.get("outcome_key", "level_1"),
        )
        if route == "prerequisite":
            route = "level_1"

    if course_id and question_engine.is_vqe_pilot_lesson(course_id, lesson.get("id", "")):
        # "standard"/Level 1 uses the reviewed core bank. Higher routes add
        # only the reviewed pathway items for that route; entry diagnostics
        # are never mixed into routine practice.
        selected_pathway = route if route in ("level_2", "level_3", "project") else "standard"
        records = question_engine.select_questions(
            course_id=course_id,
            lesson_id=lesson["id"],
            pathway=selected_pathway,
            verified_only=True,
            include_pathways=True,
        )
        questions = [record["question"] for record in records]
        profile = st.session_state.get("profile", {})
        preference = profile.get("preferred_difficulty", "Adaptive") if isinstance(profile, dict) else "Adaptive"
        return question_engine.order_questions_for_preference(
            questions, preference
        ), route

    authored = lesson.get("practice_questions") or []
    if not authored and lesson.get("interactive_question"):
        authored = [lesson["interactive_question"]]
    candidates = [item for item in authored if isinstance(item, dict)]
    if lesson.get("diagnostic") and diagnostic_result and route not in ("level_1", "standard"):
        pathway_questions = diagnostics.get_pathway_questions(lesson, route)
        known_ids = {item.get("id") for item in candidates}
        candidates.extend(
            item for item in pathway_questions
            if isinstance(item, dict) and item.get("id") not in known_ids
        )
    profile = st.session_state.get("profile", {})
    preference = profile.get("preferred_difficulty", "Adaptive") if isinstance(profile, dict) else "Adaptive"
    return question_engine.order_questions_for_preference(
        candidates, preference
    ), route


def _select_structured_question(lesson, diagnostic_result, course_id=None):
    """Backward-compatible helper returning the first question in a practice set."""
    candidates, route = _select_structured_questions(
        lesson, diagnostic_result, course_id=course_id
    )
    return (candidates[0] if candidates else None), route


def _find_lesson_question_by_id(lesson, question_id):
    """Find an authored question by stable ID, including diagnostic pathways."""
    if not question_id:
        return None
    candidates = []
    authored = lesson.get("interactive_question")
    if isinstance(authored, dict):
        candidates.append(authored)
    candidates.extend(lesson.get("practice_questions", []))
    candidates.extend(lesson.get("questions", []))
    diagnostic = lesson.get("diagnostic", {})
    if isinstance(diagnostic, dict):
        candidates.extend(diagnostic.get("questions", []))
        for pathway in diagnostic.get("pathways", {}).values():
            if isinstance(pathway, dict):
                candidates.extend(pathway.get("questions", []))
    return next(
        (question for question in candidates
         if isinstance(question, dict) and question.get("id") == question_id),
        None,
    )


def _save_lesson_screen_checkpoint(course_id, lesson_id, updates) -> bool:
    """Save one lesson's resumable screen state inside the existing progress record."""
    logic.update_lesson_screen_checkpoint(
        st.session_state.progress, course_id, lesson_id, updates
    )
    state.mark_persistent_dirty()
    return state.flush_persistent_save()


def _initialize_structured_lesson_flow(lesson, course_id, flow, diagnostic_result) -> None:
    """Resume an unfinished saved lesson; leave completed history intact for review."""
    progress = st.session_state.progress
    checkpoint = logic.get_lesson_screen_checkpoint(progress, course_id, lesson["id"])
    history = (
        progress.get(course_id, {})
        .get("practice_attempts", {})
        .get(lesson["id"], [])
    )
    next_attempt = len(history) + 1
    if not checkpoint.get("completed"):
        screen = checkpoint.get("current_screen", 1)
        try:
            screen = int(screen)
        except (TypeError, ValueError):
            screen = 1
        if screen not in (1, 2, 3):
            screen = 1
        attempt_number = int(checkpoint.get("attempt_number", next_attempt) or next_attempt)
        route = checkpoint.get("selected_pathway", "standard")
        base = {
            "structured_lesson": True,
            "attempt_number": attempt_number,
            "selected_pathway": route,
            "q_index": 0,
            "results": list(checkpoint.get("results", [])),
            "last_correct": None,
            "last_user_answer": None,
            "last_marking": None,
        }
        if screen in (1, 2):
            base.update({
                "view": "structured_lesson",
                "stage": "concept" if screen == 1 else "worked_example",
                "active_questions": [],
            })
        else:
            questions, route = _select_structured_questions(lesson, diagnostic_result, course_id=course_id)
            questions = transfer_check.append_transfer_question(
                questions,
                course_id=course_id,
                lesson_id=lesson["id"],
                exclude_question_ids=_previous_transfer_question_ids(
                    st.session_state.progress, course_id
                ),
            )
            question_id = checkpoint.get("question_id")
            question_index = next(
                (i for i, item in enumerate(questions) if item.get("id") == question_id),
                0,
            )
            if not questions:
                base.update({
                    "view": "structured_lesson",
                    "stage": "worked_example",
                    "active_questions": [],
                })
            else:
                submitted = bool(checkpoint.get("screen_3_submitted"))
                current_question = questions[question_index]
                base.update({
                    "view": "practice",
                    "stage": "feedback" if submitted else "question",
                    "active_questions": questions,
                    "q_index": question_index,
                    "last_correct": checkpoint.get("last_correct") if submitted else None,
                    "last_user_answer": checkpoint.get("last_answer") if submitted else None,
                    "last_marking": checkpoint.get("last_marking") if submitted else None,
                })
                if submitted and not checkpoint.get("results"):
                    base["results"] = [{
                        "answer_id": checkpoint.get("answer_id") or uuid4().hex,
                        "question_id": current_question.get("id"),
                        "question_prompt": str(current_question.get("prompt") or ""),
                        "correct": bool(checkpoint.get("last_correct")),
                        "user_answer": checkpoint.get("last_answer"),
                        "explanation": current_question.get("explanation", ""),
                        "score": (checkpoint.get("last_marking") or {}).get("score", int(bool(checkpoint.get("last_correct")))),
                        "max_marks": (checkpoint.get("last_marking") or {}).get("max_marks", 1),
                        "marking": checkpoint.get("last_marking"),
                        "typo_warning": (checkpoint.get("last_marking") or {}).get("typo_warning"),
                    }]
            if questions:
                base["selected_pathway"] = route
            else:
                base.update({
                    "view": "structured_lesson",
                    "stage": "worked_example",
                    "active_questions": [],
                })
        flow.update(base)
        return

    # A completed lesson opens at Screen 1 for review; its history is untouched.
    flow.update({
        "structured_lesson": True,
        "view": "structured_lesson",
        "stage": "concept",
        "attempt_number": next_attempt,
        "selected_pathway": "standard",
        "q_index": 0,
        "results": [],
        "active_questions": [],
        "last_correct": None,
        "last_user_answer": None,
    })


def _render_course_diagnostic_result(lesson, result) -> None:
    """Show the saved one-time course diagnostic without opening a practice route."""
    st.markdown("### Diagnostic results")
    st.metric("Fully correct items", f"{result.get('score', 0)} / {result.get('total', 5)}",
              f"{result.get('percent', 0)}%")
    if result.get("max_marks"):
        st.metric("Open-response marks", f"{result.get('marks_awarded', 0)} / {result.get('max_marks')}",
                  f"{result.get('mark_percent', 0)}%")
        st.caption("Placement is based on fully correct answers. Partial marks are shown separately.")
    st.subheader(result.get("outcome_label", "Diagnostic completed"))
    st.write(result.get("outcome_summary", "Your baseline result has been saved."))
    st.caption(result.get("next_action", "Continue to the first learning lesson."))

    weaknesses = result.get("weaknesses", [])
    if weaknesses:
        st.markdown("#### Skills to review")
        for weakness in weaknesses:
            st.markdown(
                f"- **{weakness.get('skill_tag', 'Skill')}** — "
                f"{weakness.get('recommended_action', 'Review this concept.')}"
            )
    else:
        st.success("No weaknesses were flagged by these five diagnostic items.")

    with st.expander("Review diagnostic answers"):
        for index, item in enumerate(result.get("answer_review", []), start=1):
            label = "Correct" if item.get("correct") else "Needs review"
            st.markdown(f"**{index}. {label} — {item.get('skill_tag', 'Skill')}**")
            st.caption(item.get("prompt", ""))
            st.write(f"Your answer: {item.get('user_answer')}")
            st.write(f"Expected answer: {item.get('expected_answer')}")
            if item.get("marks_awarded") is not None:
                st.write(f"Marks: {item.get('marks_awarded')} / {item.get('max_marks', 0)}")
                if item.get("typo_warning"):
                    st.warning(item["typo_warning"])
                for point in item.get("marking_points", []):
                    st.write(
                        f"{'✓' if point.get('met') else '•'} "
                        f"{point.get('criteria')}: "
                        f"{point.get('marks_awarded', 0)}/{point.get('marks_available', 0)}"
                    )
            st.write(item.get("explanation", ""))

    st.caption(
        "This quick starting check records a baseline to help guide your learning path. "
        "It is separate from lesson practice and cannot be retaken."
    )
    if st.button(
        "Continue to your learning path",
        type="primary",
        key=f"diagnostic_result_continue_{lesson.get('id', 'course')}",
    ):
        if not state.clear_active_lesson_resume(course_id, lesson.get("id")):
            st.error("Your diagnostic is saved, but Vocogni could not save the navigation change yet.")
            return
        st.session_state.current_lesson = None
        st.session_state.lesson_flow = None
        st.rerun()


def _render_three_screen_lesson(lesson, flow, diagnostic_result, course_id) -> None:
    """Render Screen 1 (concept), Screen 2 (worked example), or advance to Screen 3."""
    stage = flow.get("stage", "concept")

    if stage == "concept":
        st.markdown("### Screen 1 of 3 — Concept explanation")
        st.markdown(
            f"<div class='{_box_class(lesson)}'>{lesson['explanation']}</div>",
            unsafe_allow_html=True,
        )
        if lesson.get("visual_key"):
            if str(lesson.get("visual_key", "")).startswith("clock_"):
                clock_visuals.render_lesson_visual(
                    lesson, key_prefix=f"course_{course_id}_{lesson['id']}"
                )
            else:
                quadratics_visuals.render_lesson_visual(
                    lesson, key_prefix=f"course_{course_id}"
                )
        if lesson.get("diagnostic") and diagnostic_result:
            st.info(
                f"Diagnostic placement: {diagnostic_result.get('outcome_label', 'Start with the core idea')}. "
                f"{diagnostic_result.get('next_action', '')}"
            )
            if diagnostic_result.get("outcome_key") == "prerequisite":
                review = lesson.get("diagnostic", {}).get("prerequisite_review", "")
                if review:
                    st.caption(f"Prerequisite to review: {review}")

        next_example_label = (
            "Next: Post-test instructions" if lesson.get("kind") == "assessment"
            else "Next: Worked example"
        )
        if st.button(next_example_label, type="primary", key=f"screen1_next_{lesson['id']}"):
            _record_lesson_intervention(
                course_id, lesson, flow, "concept_explanation"
            )
            history = (
                st.session_state.progress.get(course_id, {})
                .get("practice_attempts", {})
                .get(lesson["id"], [])
            )
            attempt_number = len(history) + 1
            saved = _save_lesson_screen_checkpoint(course_id, lesson["id"], {
                "current_screen": 2,
                "completed_screens": [1],
                "completed": False,
                "screen_3_submitted": False,
                "question_id": None,
                "last_answer": None,
                "last_correct": None,
                "attempt_number": attempt_number,
            })
            flow["stage"] = "worked_example"
            flow["attempt_number"] = attempt_number
            if saved:
                st.rerun()
            else:
                st.error("Screen progress is pending save. Keep the app open and retry saving before leaving.")
        return

    if stage == "worked_example":
        screen2_label = "Post-test instructions" if lesson.get("kind") == "assessment" else "Worked example"
        st.markdown(f"### Screen 2 of 3 — {screen2_label}")
        st.markdown(
            f"<div class='{_box_class(lesson)}'>{lesson.get('worked_example', '')}</div>",
            unsafe_allow_html=True,
        )
        back_to_concept_label = "← Back to overview" if lesson.get("kind") == "assessment" else "← Back to concept"
        if st.button(back_to_concept_label, key=f"screen2_back_{lesson['id']}"):
            checkpoint = logic.get_lesson_screen_checkpoint(
                st.session_state.progress, course_id, lesson["id"]
            )
            saved = _save_lesson_screen_checkpoint(course_id, lesson["id"], {
                "current_screen": 1,
                "completed_screens": [],
                "completed": False,
                "screen_3_submitted": False,
                "question_id": None,
                "last_answer": None,
                "last_correct": None,
                "attempt_number": checkpoint.get("attempt_number", flow.get("attempt_number", 1)),
            })
            flow["stage"] = "concept"
            if saved:
                st.rerun()
            else:
                st.error("Screen progress is pending save. Keep the app open and retry saving before leaving.")

        next_practice_label = "Begin post-test" if lesson.get("kind") == "assessment" else "Next: Practice questions"
        if st.button(next_practice_label, type="primary", key=f"screen2_next_{lesson['id']}"):
            _record_lesson_intervention(
                course_id, lesson, flow, "worked_example"
            )
            questions, route = _select_structured_questions(lesson, diagnostic_result, course_id=course_id)
            questions = transfer_check.append_transfer_question(
                questions,
                course_id=course_id,
                lesson_id=lesson["id"],
                exclude_question_ids=_previous_transfer_question_ids(
                    st.session_state.progress, course_id
                ),
            )
            if not questions:
                if question_engine.is_vqe_pilot_lesson(course_id, lesson["id"]):
                    st.error(
                        "There are no reviewed questions available for this path yet. "
                        "Vocogni has paused the lesson rather than show unreviewed questions."
                    )
                else:
                    st.error("This lesson has no practice questions available yet, so it cannot continue.")
                return
            question = questions[0]

            checkpoint = logic.get_lesson_screen_checkpoint(
                st.session_state.progress, course_id, lesson["id"]
            )
            history = (
                st.session_state.progress.get(course_id, {})
                .get("practice_attempts", {})
                .get(lesson["id"], [])
            )
            attempt_number = int(checkpoint.get("attempt_number", len(history) + 1) or (len(history) + 1))
            saved = _save_lesson_screen_checkpoint(course_id, lesson["id"], {
                "current_screen": 3,
                "completed_screens": [1, 2],
                "completed": False,
                "screen_3_submitted": False,
                "question_id": question.get("id"),
                "last_answer": None,
                "last_correct": None,
                "last_marking": None,
                "results": [],
                "current_question_index": 0,
                "attempt_number": attempt_number,
                "selected_pathway": route,
            })
            flow.update({
                "view": "practice",
                "stage": "question",
                "q_index": 0,
                "results": [],
                "active_questions": questions,
                "attempt_number": attempt_number,
                "selected_pathway": route,
                "structured_lesson": True,
                "last_correct": None,
                "last_user_answer": None,
            })
            if saved:
                st.rerun()
            else:
                st.error("Screen 3 is open, but saving this checkpoint has not been confirmed. Keep the app open and retry saving before leaving.")
        return


def _start_practice_attempt(lesson, flow, diagnostic_result, pathway) -> None:
    """Initialize a clean practice attempt without touching the diagnostic."""
    previous = int(flow.get("attempt_number", 0))
    active_course_id = flow.get("course_id")
    questions = transfer_check.append_transfer_question(
        diagnostics.get_pathway_questions(lesson, pathway),
        course_id=active_course_id,
        lesson_id=lesson["id"],
        exclude_question_ids=_previous_transfer_question_ids(
            st.session_state.progress, active_course_id
        ),
    )
    flow.update({
        "view": "practice", "stage": "intro", "q_index": 0, "results": [],
        "active_questions": questions, "selected_pathway": pathway,
        "attempt_number": previous + 1, "last_correct": None, "last_user_answer": None,
    })
    # Persist the most recently selected route for a consistent return experience.
    diagnostic_result["selected_pathway"] = pathway
    diagnostic_result["selected_pathway_at"] = datetime.now(timezone.utc).isoformat()
    state.mark_persistent_dirty()
    if not state.flush_persistent_save():
        flow["save_warning"] = "Route selection could not be saved yet. Retry save before leaving."


def _finish_practice_attempt(course, lesson, flow, course_id, diagnostic_result) -> None:
    """Persist one immutable practice-attempt summary, then show its result."""
    prog = state.get_course_progress(course_id)
    history = prog.setdefault("practice_attempts", {}).setdefault(lesson["id"], [])
    attempt_number = int(flow.get("attempt_number", len(history) + 1))
    existing = next((x for x in history if x.get("attempt_number") == attempt_number), None)
    all_results = flow.get("results", [])
    transfer_results = [x for x in all_results if x.get("evidence_type") == "independent_transfer"]
    results = [x for x in all_results if x.get("evidence_type") != "independent_transfer"]
    if transfer_results:
        prog.setdefault("transfer_checks", []).extend({
            **item,
            "practice_lesson_id": lesson["id"],
            "attempt_number": attempt_number,
            "recorded_at": datetime.now(timezone.utc).isoformat(),
        } for item in transfer_results)
        state.mark_persistent_dirty()
    correct = sum(bool(x.get("correct")) for x in results)
    awarded_marks = sum(int(x.get("score", int(bool(x.get("correct"))))) for x in results)
    maximum_marks = sum(int(x.get("max_marks", 1)) for x in results)
    mark_percent = round(awarded_marks / maximum_marks * 100) if maximum_marks else 0
    accuracy_percent = round(correct / len(results) * 100) if results else 0
    has_marked_responses = any("max_marks" in x for x in results)
    if existing is None:
        route = flow.get("selected_pathway", "standard")
        label = diagnostics.PATHWAY_META.get(route, {}).get("label", "Standard practice")
        history.append({
            "attempt_number": attempt_number, "pathway": route, "pathway_label": label,
            "correct": correct, "total": len(results),
            "percent": mark_percent if has_marked_responses else accuracy_percent,
            "accuracy_percent": accuracy_percent,
            "marks_awarded": awarded_marks if has_marked_responses else None,
            "max_marks": maximum_marks if has_marked_responses else None,
            "completed_at": datetime.now(timezone.utc).isoformat(),
            "results": list(results),
        })
        state.mark_persistent_dirty()
    # Legacy completion tracking is preserved; it no longer blocks practice retakes.
    if lesson["id"] not in prog.setdefault("completed_lessons", []):
        logic.mark_lesson_complete(st.session_state.progress, course_id, lesson["id"])
        state.mark_persistent_dirty()
    if diagnostic_result and not prog.setdefault("lesson_assessments", {}).get(lesson["id"]) and results:
        baseline = diagnostic_result
        prog["lesson_assessments"][lesson["id"]] = {
            "baseline_score": baseline.get("marks_awarded", baseline.get("score", 0)),
            "baseline_total": baseline.get("max_marks", baseline.get("total", 5)),
            "baseline_percent": baseline.get("mark_percent", baseline.get("percent", 0)),
            "post_correct": correct,
            "post_total": len(results),
            "post_practice_percent": mark_percent if has_marked_responses else accuracy_percent,
            "percentage_point_difference": (mark_percent if has_marked_responses else accuracy_percent) - baseline.get("mark_percent", baseline.get("percent", 0)),
            "marks_awarded": awarded_marks if has_marked_responses else None,
            "max_marks": maximum_marks if has_marked_responses else None,
            "pathway": flow.get("selected_pathway", "unknown"),
            "completed_at": datetime.now(timezone.utc).isoformat(),
        }
        state.mark_persistent_dirty()
    if flow.get("structured_lesson"):
        active_questions = flow.get("active_questions", [])
        current_index = min(
            max(int(flow.get("q_index", 0) or 0), 0),
            max(len(active_questions) - 1, 0),
        )
        current_question = active_questions[current_index] if active_questions else {}
        logic.update_lesson_screen_checkpoint(
            st.session_state.progress, course_id, lesson["id"], {
                "current_screen": 3,
                "completed_screens": [1, 2, 3],
                "completed": True,
                "screen_3_submitted": True,
                "question_id": current_question.get("id"),
                "last_answer": flow.get("last_user_answer"),
                "last_correct": flow.get("last_correct"),
                "last_marking": flow.get("last_marking"),
                "results": list(results),
                "current_question_index": flow.get("q_index", 0),
                "attempt_number": attempt_number,
                "selected_pathway": flow.get("selected_pathway", "standard"),
            }
        )
        state.mark_persistent_dirty()

    save_ok = state.flush_persistent_save()
    flow["view"] = "attempt_complete"
    flow["stage"] = "complete"
    if not save_ok:
        st.error("Your attempt is shown, but saving failed. Retry the save before leaving.")
    _render_attempt_complete(course, lesson, flow, diagnostic_result, history)


def _render_attempt_complete(course, lesson, flow, diagnostic_result, attempts) -> None:
    if flow.get("structured_lesson"):
        results = flow.get("results", [])
        correct = sum(bool(item.get("correct")) for item in results)
        total = len(results)
        has_marked_responses = any("max_marks" in item for item in results)
        if has_marked_responses:
            marks = sum(int(item.get("score", int(bool(item.get("correct"))))) for item in results)
            max_marks = sum(int(item.get("max_marks", 1)) for item in results)
            percent = round(marks / max_marks * 100) if max_marks else 0
            checkpoint_title = "Final Check result" if lesson.get("kind") == "assessment" else "Lesson checkpoint"
            st.markdown(f"### {checkpoint_title}")
            marks_label = "Post-test marks" if lesson.get("kind") == "assessment" else "Open-response marks"
            st.metric(marks_label, f"{marks} / {max_marks}", f"{percent}%")
            st.caption("Marks follow this practice question's rubric. They are not an official Cambridge grade.")
            if marks < max_marks:
                st.info("Review the mark-by-mark feedback before retrying the question.")
        else:
            checkpoint_title = "Final Check result" if lesson.get("kind") == "assessment" else "Lesson checkpoint"
            st.markdown(f"### {checkpoint_title}")
            score_label = "Post-test score" if lesson.get("kind") == "assessment" else "Practice questions"
            st.metric(score_label, f"{correct} / {total}", f"{round(correct / total * 100) if total else 0}%")
        completion_message = (
            "Your post-test responses and feedback have been recorded."
            if lesson.get("kind") == "assessment"
            else "The concept, worked example, and practice set are complete. Your responses, marking breakdowns, and feedback have been recorded."
        )
        st.markdown(
            f"<div class='vc-card'>{completion_message}</div>",
            unsafe_allow_html=True,
        )
        course_id = flow.get("course_id")
        next_lesson = _next_learning_lesson(
            st.session_state.progress, course_id
        )
        review_col, next_col, back_col = st.columns(3)
        with review_col:
            if st.button("Review lesson", use_container_width=True,
                         key=f"structured_review_{lesson['id']}"):
                flow.update({
                    "view": "structured_lesson", "stage": "concept",
                    "q_index": 0, "results": [], "active_questions": [],
                    "last_correct": None, "last_user_answer": None,
                })
                st.rerun()
        with next_col:
            if next_lesson:
                if st.button(
                    "Next lesson",
                    type="primary",
                    use_container_width=True,
                    key=f"structured_next_{lesson['id']}",
                ):
                    next_id = next_lesson["id"]
                    st.session_state.current_lesson = next_id
                    st.session_state.lesson_flow = state.new_lesson_flow(
                        course_id, next_id
                    )
                    st.rerun()
            else:
                st.caption("Course complete")
        with back_col:
            if st.button("Course overview", use_container_width=True,
                         key=f"structured_back_{lesson['id']}"):
                if not state.clear_active_lesson_resume(course_id, lesson["id"]):
                    st.error("Your lesson is still open because its latest changes could not be saved. Retry saving before leaving.")
                    return
                st.session_state.current_lesson = None
                st.session_state.lesson_flow = None
                st.rerun()
        return

    results = flow.get("results", [])
    correct = sum(bool(x.get("correct")) for x in results)
    st.markdown("### Practice results")
    st.metric("Score", f"{correct} / {len(results)}",
              f"{round(correct / len(results) * 100) if results else 0}%")
    st.caption("This is a practice attempt, not a replacement for your original diagnostic.")
    if st.button("Return to lesson hub", type="primary", key=f"return_hub_{lesson['id']}"):
        flow["view"] = "hub"
        flow["stage"] = "intro"
        flow["results"] = []
        flow["active_questions"] = []
        st.rerun()
    if st.button("Back to course", key=f"attempt_back_{lesson['id']}"):
        if not state.clear_active_lesson_resume(course_id, lesson["id"]):
            st.error("Your lesson is still open because its latest changes could not be saved. Retry saving before leaving.")
            return
        st.session_state.current_lesson = None
        st.session_state.lesson_flow = None
        st.rerun()


# ===========================================================================
# COMPLETED LESSON
# ===========================================================================

def _render_already_completed(
    lesson,
) -> None:
    """
    Render the review screen for a previously completed lesson.
    """

    st.markdown(
        f"<div class='{_box_class(lesson)}'>"
        f"{lesson['explanation']}"
        f"</div>",
        unsafe_allow_html=True,
    )

    st.markdown(
        "<div class='vc-card'>"
        "✓ You already completed this lesson. Your original completion and "
        "one-time diagnostic remain saved. You can review the practice again "
        "without resetting the diagnostic."
        "</div>",
        unsafe_allow_html=True,
    )

    col_retake, col_back = st.columns(2)
    with col_retake:
        if st.button(
            "Retake practice test",
            type="primary",
            use_container_width=True,
            key=f"retake_practice_{lesson['id']}",
        ):
            flow = st.session_state.lesson_flow
            prog = st.session_state.progress.get(flow["course_id"], {})
            saved = prog.get("diagnostics", {}).get(lesson["id"], {})
            selected = saved.get("selected_pathway", saved.get("outcome_key", "level_1"))
            questions = diagnostics.get_pathway_questions(lesson, selected)
            attempt_number = int(flow.get("attempt_number", 1)) + 1
            flow.update({
                "stage": "intro",
                "q_index": 0,
                "results": [],
                "active_questions": questions,
                "selected_pathway": selected,
                "attempt_number": attempt_number,
                "last_correct": None,
                "last_user_answer": None,
            })
            st.rerun()

    with col_back:
        if st.button(
            "Back to course",
            use_container_width=True,
            key="completed_back_to_course",
        ):
            course_id = st.session_state.get("current_course")
            if course_id and not state.clear_active_lesson_resume(course_id, lesson.get("id")):
                st.error("Your lesson is still open because its latest changes could not be saved. Retry saving before leaving.")
                return
            st.session_state.current_lesson = None
            st.session_state.lesson_flow = None
            st.rerun()


# ===========================================================================
# INTRO
# ===========================================================================

def _render_intro(
    lesson,
    flow,
) -> None:
    """Render the lesson introduction and selected diagnostic pathway."""
    selected_pathway = flow.get("selected_pathway")
    diagnostic_config = lesson.get("diagnostic", {})
    if selected_pathway == "prerequisite":
        st.info("Recommended route: prerequisite review")
        st.markdown("#### Review the prerequisite")
        st.write(diagnostic_config.get("prerequisite_review", "Review the required foundation."))
    elif selected_pathway == "project":
        project_intro = diagnostic_config.get("pathways", {}).get("project", {}).get("intro")
        if project_intro:
            st.info("Recommended route: real-life application")
            st.write(project_intro)
    elif selected_pathway in ("level_1", "level_2", "level_3"):
        route_labels = {"level_1": "Level 1 — Easy", "level_2": "Level 2 — Medium", "level_3": "Level 3 — Hard"}
        st.info(f"Recommended route: {route_labels[selected_pathway]}")

    st.markdown(
        f"<div class='{_box_class(lesson)}'>"
        f"{lesson['explanation']}"
        f"</div>",
        unsafe_allow_html=True,
    )

    button_label = (
        "Begin Challenge"
        if selected_pathway == "project" or lesson["kind"] == "application"
        else "Begin Practice"
    )
    if st.button(button_label, type="primary", key="begin_lesson"):
        flow["stage"] = "question"
        flow["q_index"] = 0
        flow["results"] = []
        st.rerun()


# ===========================================================================
# REUSABLE LESSON DIAGNOSTIC
# ===========================================================================

def _render_diagnostic(lesson, course_id) -> None:
    """Collect a one-time baseline diagnostic while autosaving unfinished inputs."""
    config = lesson.get("diagnostic", {})
    errors = diagnostics.validate_diagnostic_config(config)
    if errors:
        st.error("This lesson's diagnostic is not configured correctly.")
        for error in errors:
            st.write(f"- {error}")
        return

    st.markdown("### Test 1 — Diagnostic")
    st.write(
        "Complete this one-time five-question test first. "
        "It is separate from ordinary practice scores and will identify skills "
        "worth reviewing before recommending a learning route."
    )
    answers = {}
    confidence = {}

    def restore_widget(key, draft_id):
        draft = state.get_lesson_input_draft(
            st.session_state.progress, course_id, lesson["id"], draft_id
        )
        if key not in st.session_state and "value" in draft:
            st.session_state[key] = draft["value"]

    # Deliberately not wrapped in st.form: form widgets do not emit changes
    # until submission, which prevents autosaving unfinished diagnostic work.
    for index, question in enumerate(config["questions"], start=1):
        qid = str(question["id"])
        st.markdown(f"**Question {index} of {len(config['questions'])}**")
        st.markdown(f"#### {question['prompt']}")
        st.caption(f"Skill checked: {question['skill_tag']}")
        key = f"diagnostic_answer_{lesson['id']}_{qid}"
        draft_id = f"diagnostic:{qid}:answer"
        restore_widget(key, draft_id)
        callback_args = (course_id, lesson["id"], draft_id, key, question["type"])
        if question["type"] == "mc":
            answers[question["id"]] = st.radio(
                "Choose one answer", question.get("options", []),
                index=None, key=key,
                on_change=state.save_lesson_input_draft, args=callback_args,
            )
        elif question["type"] == "open_ended":
            answers[question["id"]] = st.text_area(
                "Write your answer and working", key=key, height=110,
                on_change=state.save_lesson_input_draft, args=callback_args,
            )
        else:
            raw = st.text_input(
                "Your answer", key=key,
                on_change=state.save_lesson_input_draft, args=callback_args,
            )
            if raw.strip():
                try:
                    number = float(raw.strip())
                    answers[question["id"]] = (
                        int(number) if question.get("whole_number") and number.is_integer() else number
                    )
                except ValueError:
                    answers[question["id"]] = raw
            else:
                answers[question["id"]] = None

        confidence_key = f"diagnostic_confidence_{lesson['id']}_{qid}"
        confidence_draft_id = f"diagnostic:{qid}:confidence"
        restore_widget(confidence_key, confidence_draft_id)
        confidence[question["id"]] = st.selectbox(
            "Confidence (optional)",
            options=[None, "guessing", "somewhat_sure", "very_sure"],
            index=0,
            format_func=lambda value: (
                "Not recorded" if value is None
                else diagnostics.CONFIDENCE_LABELS[value]
            ),
            key=confidence_key,
            on_change=state.save_lesson_input_draft,
            args=(course_id, lesson["id"], confidence_draft_id, confidence_key, "select"),
        )

    submitted = st.button(
        "Submit diagnostic", type="primary", use_container_width=True,
        key=f"submit_diagnostic_{lesson['id']}",
    )
    if not submitted:
        return

    missing = [
        question["id"] for question in config["questions"]
        if answers.get(question["id"]) is None
        or (isinstance(answers.get(question["id"]), str) and not answers[question["id"]].strip())
    ]
    if missing:
        st.warning("Answer all five questions before submitting. Your diagnostic has not been recorded.")
        return

    prog = state.get_course_progress(course_id)
    records = prog.setdefault("diagnostics", {})
    if lesson["id"] in records:
        st.info("A diagnostic is already recorded for this lesson. It cannot be retaken.")
        return

    try:
        result = diagnostics.evaluate_diagnostic(config, answers, confidence=confidence)
    except (TypeError, ValueError) as exc:
        st.error(f"Diagnostic could not be scored: {exc}")
        return

    questions_by_id = {question["id"]: question for question in config["questions"]}
    for item in result.get("answer_review", []):
        question = questions_by_id.get(item.get("question_id"))
        if not question:
            continue
        marking = None
        if "marks_awarded" in item:
            marking = {
                "score": item.get("marks_awarded", 0),
                "max_marks": item.get("max_marks", 1),
                "marking_points": item.get("marking_points", []),
            }
        learning_memory.record_attempt(
            st.session_state.progress, course_id, lesson["id"],
            lesson.get("title", lesson["id"]), question,
            bool(item.get("correct")), marking, source="diagnostic",
        )

    records[lesson["id"]] = result
    prog["started"] = True
    state.mark_persistent_dirty()
    if state.flush_persistent_save():
        # Remove only this diagnostic's drafts after the scored result is durable.
        drafts = prog.get("lesson_drafts", {}).get(lesson["id"], {})
        for question in config["questions"]:
            qid = str(question["id"])
            drafts.pop(f"diagnostic:{qid}:answer", None)
            drafts.pop(f"diagnostic:{qid}:confidence", None)
        state.mark_persistent_dirty()
        state.flush_persistent_save()
        st.rerun()
    else:
        st.error(
            "Your result exists in this session, but saving failed. Use Retry save "
            "before refreshing or leaving this lesson; otherwise the one-time result "
            "may not be preserved across sessions."
        )

def _render_diagnostic_result(lesson, course_id, result) -> None:
    """Show score, flagged weaknesses, placement rationale, and the route entry."""
    st.markdown("### Diagnostic results")
    st.metric("Baseline score", f"{result['score']} / {result['total']}", f"{result['percent']}%")
    st.subheader(result["outcome_label"])
    st.write(result["outcome_summary"])
    st.caption(result["placement_reason"])

    weaknesses = result.get("weaknesses", [])
    if weaknesses:
        st.markdown("#### Skills to review")
        for weakness in weaknesses:
            st.markdown(f"- **{weakness['skill_tag']}** — {weakness['recommended_action']}")
    else:
        st.success("No weaknesses were flagged by these five diagnostic items.")

    with st.expander("Review your diagnostic answers"):
        for index, item in enumerate(result.get("answer_review", []), start=1):
            label = "Correct" if item["correct"] else "Needs review"
            st.markdown(f"**{index}. {label} — {item['skill_tag']}**")
            st.caption(item["prompt"])
            st.write(f"Your answer: {item.get('user_answer')}")
            st.write(f"Expected answer: {item.get('expected_answer')}")
            st.caption(item.get("confidence_interpretation", "Confidence was not recorded."))
            st.write(item["explanation"])

    if result.get("outcome_key") == "prerequisite":
        st.markdown("#### Prerequisite review")
        st.write(lesson.get("diagnostic", {}).get("prerequisite_review", ""))

    unlocked = diagnostics.unlocked_pathways_for_score(result)
    route_labels = {
        "level_1": "Level 1 — Easy",
        "level_2": "Level 2 — Medium",
        "level_3": "Level 3 — Hard",
        "project": "Real-life project",
    }
    st.markdown("#### Unlocked practice tests")
    st.caption("Choose any unlocked route. Higher routes remain locked until the diagnostic score and prerequisite check meet the rule.")
    if not result.get("pathway_started_at"):
        selected = st.selectbox(
            "Practice route",
            options=unlocked,
            format_func=lambda route: route_labels[route],
            key=f"diagnostic_route_choice_{lesson['id']}",
        )
        start_label = "Start selected pathway"
    else:
        selected = result.get("selected_pathway", result.get("outcome_key", "level_1"))
        st.info(f"Your diagnostic is already recorded. Selected route: {route_labels.get(selected, selected)}. You cannot retake the diagnostic.")
        start_label = "Continue selected pathway"
    if st.button(start_label, type="primary", key=f"start_pathway_{lesson['id']}"):
        prog = state.get_course_progress(course_id)
        saved_result = prog.setdefault("diagnostics", {}).get(lesson["id"])
        if not saved_result:
            st.error("The diagnostic result is missing. Please return to the course and reopen the lesson.")
            return
        if selected not in diagnostics.unlocked_pathways_for_score(saved_result):
            st.error("That practice route is not unlocked by the saved diagnostic.")
            return
        saved_result["pathway_started_at"] = datetime.now(timezone.utc).isoformat()
        saved_result["selected_pathway"] = selected
        flow = st.session_state.lesson_flow
        flow["selected_pathway"] = selected
        flow["active_questions"] = diagnostics.get_pathway_questions(lesson, selected)
        flow["stage"] = "intro"
        flow["q_index"] = 0
        flow["results"] = []
        state.mark_persistent_dirty()
        if state.flush_persistent_save():
            st.rerun()
        else:
            st.error("The route could not be saved yet. Use Retry save before leaving this lesson.")


# ===========================================================================
# QUESTION
# ===========================================================================

def _render_progressive_question_help(
    lesson,
    flow,
    course_id,
    question,
    review_metadata,
) -> None:
    """Reveal verified, authored question help progressively without losing work."""
    if question.get("_is_transfer_check"):
        return

    ladder = learner_help.build_help_ladder(
        question,
        lesson,
        verification_status=review_metadata.get("verification_status"),
    )
    if ladder.get("reason") == "unverified_content":
        st.caption(
            "Guided hints are unavailable because this question is not marked "
            "as verified. Check trusted course material or ask a teacher before "
            "relying on its content."
        )
        return
    if not ladder.get("available"):
        st.caption(
            "No reviewed hints are available for this question yet. You can "
            "review trusted course material or ask a teacher for help."
        )
        return

    attempt_number = flow.get("attempt_number", 1)
    question_key = f"{lesson['id']}:{attempt_number}:{question.get('id', 'unknown')}"
    if flow.get("_guided_help_question_key") != question_key:
        flow["_guided_help_question_key"] = question_key
        flow["_guided_help_level"] = 0

    try:
        level = int(flow.get("_guided_help_level", 0))
    except (TypeError, ValueError):
        level = 0
    level = min(max(level, 0), len(ladder["steps"]))

    if level == 0:
        if st.button(
            "I'm stuck — guide me",
            key=f"guided_help_open_{question_key}",
        ):
            level = 1
            flow["_guided_help_level"] = level
            _record_learning_intervention(
                course_id,
                lesson,
                flow,
                "hint",
                question=question,
                event_suffix=f"guided_help_{level}",
            )
    else:
        if level < len(ladder["steps"]) and st.button(
            "Show next hint",
            key=f"guided_help_next_{question_key}_{level}",
        ):
            level += 1
            flow["_guided_help_level"] = level
            _record_learning_intervention(
                course_id,
                lesson,
                flow,
                "hint",
                question=question,
                event_suffix=f"guided_help_{level}",
            )
        if st.button(
            "Hide help",
            key=f"guided_help_hide_{question_key}",
        ):
            level = 0
            flow["_guided_help_level"] = 0

    if level:
        focus = ladder.get("focus")
        if focus:
            st.caption(f"Skill focus: {focus}. Hints do not change your score.")
        with st.container(border=True):
            for index, step in enumerate(ladder["steps"][:level], start=1):
                st.markdown(f"**Step {index} — {step['label']}**")
                st.markdown(step["content"])


def _render_question(
    lesson,
    flow,
    course_id,
) -> None:
    """
    Render and process the current question.
    """

    questions = flow.get("active_questions", lesson["questions"])

    idx = flow["q_index"]

    total = len(questions)

    # -----------------------------------------------------------------------
    # Safety checks
    # -----------------------------------------------------------------------

    if not questions:

        flow["stage"] = "complete"
        st.rerun()
        return

    if idx < 0 or idx >= total:

        flow["q_index"] = 0
        flow["stage"] = "question"

        st.rerun()
        return

    question = questions[idx]

    settings = st.session_state.settings

    # -----------------------------------------------------------------------
    # Question heading
    # -----------------------------------------------------------------------

    if flow.get("structured_lesson"):
        practice_heading = "Post-test questions" if lesson.get("kind") == "assessment" else "Practice set"
        st.markdown(f"### Screen 3 of 3 — {practice_heading}")

    if question.get("_is_transfer_check"):
        st.info("Independent transfer check — a new application of a skill from this lesson. Work without hints or worked examples.")

    question_source_lesson = question.get("source_lesson_id") or lesson["id"]
    review_metadata = question_engine.attempt_metadata(
        question.get("id"),
        course_id=course_id,
        lesson_id=question_source_lesson,
    )
    if review_metadata.get("verification_status") != "verified":
        st.warning(
            "Content review: this question is not currently marked as verified "
            "in Vocogni's question registry. "
            "Treat its answer and explanation as prototype material, "
            "check important points against trusted course "
            "materials or a teacher, and "
            "do not treat this attempt as verified skill evidence."
        )

    st.markdown(
        f"<span class='vc-muted'>"
        f"Question {idx + 1} of {total}"
        f"</span>",
        unsafe_allow_html=True,
    )

    st.markdown(
        f"#### {question['prompt']}"
    )

    _render_progressive_question_help(
        lesson, flow, course_id, question, review_metadata
    )

    answer_key = (
        f"answer_{lesson['id']}_{flow.get('attempt_number', 1)}_{question['id']}"
    )
    # Restore a server-saved unfinished response before creating the widget.
    draft_id = f"{question['id']}:{flow.get('attempt_number', 1)}"
    saved_draft = state.get_lesson_input_draft(
        st.session_state.progress, course_id, lesson["id"], draft_id
    )
    if answer_key not in st.session_state and "value" in saved_draft:
        st.session_state[answer_key] = saved_draft["value"]

    # -----------------------------------------------------------------------
    # Answer input
    # -----------------------------------------------------------------------

    if question["type"] == "mc":

        choice = st.radio(
            "Choose your answer:",
            question["options"],
            index=None,
            key=answer_key,
            on_change=state.save_lesson_input_draft,
            args=(course_id, lesson["id"], draft_id, answer_key, "single_choice"),
        )

        user_answer = choice

        can_submit = choice is not None

    elif question["type"] == "open_ended":

        st.caption(
            f"Mark allocation: {question.get('max_marks', 1)} marks. "
            "Show your method and reasoning. Include equations and units where relevant."
        )
        user_answer = st.text_area(
            "Your answer and reasoning:",
            key=answer_key,
            height=160,
            placeholder="Explain your approach. Include equations, reasoning, and units where relevant.",
            on_change=state.save_lesson_input_draft,
            args=(course_id, lesson["id"], draft_id, answer_key, "text"),
        )
        st.caption("Your draft saves automatically after each change reaches Vocogni. Wait for the saved confirmation before refreshing or closing this page.")
        can_submit = bool(user_answer and user_answer.strip())

    else:

        hint = question.get("input_hint")
        hint_mode = settings.get("difficulty", "Adaptive")
        # Preserve a useful behavior for older learner records created before
        # Medium was retired as a separate (non-functional) option.
        if hint_mode == "Medium":
            hint_mode = "Adaptive"

        if hint:
            if hint_mode == "Easy":
                _record_learning_intervention(
                    course_id, lesson, flow, "hint", question=question,
                    event_suffix="automatically_shown",
                )
                st.caption(f"Hint: {hint}")
            elif hint_mode == "Adaptive":
                hint_state_key = (
                    f"hint_revealed_{lesson['id']}_"
                    f"{flow.get('attempt_number', 1)}_{question['id']}"
                )
                if st.button(
                    "Show hint",
                    key=f"show_hint_{lesson['id']}_"
                    f"{flow.get('attempt_number', 1)}_{question['id']}",
                ):
                    st.session_state[hint_state_key] = True
                    _record_learning_intervention(
                        course_id, lesson, flow, "hint", question=question,
                        event_suffix="revealed",
                    )
                if st.session_state.get(hint_state_key, False):
                    st.caption(f"Hint: {hint}")

        step = (
            1.0
            if question.get("whole_number")
            else 0.1
        )

        fmt = (
            "%.0f"
            if question.get("whole_number")
            else "%.2f"
        )

        user_answer = st.number_input(
            "Your answer:",
            value=None,
            placeholder="Enter a number",
            step=step,
            format=fmt,
            key=answer_key,
            on_change=state.save_lesson_input_draft,
            args=(course_id, lesson["id"], draft_id, answer_key, "numeric"),
        )

        # Zero is valid, so use None—not 0—to represent an empty input.
        can_submit = user_answer is not None

    # -----------------------------------------------------------------------
    # Submit answer
    # -----------------------------------------------------------------------

    if st.button(
        "Check answer",
        type="primary",
        disabled=not can_submit,
        key=f"submit_answer_{lesson['id']}_{flow.get('attempt_number', 1)}_{question['id']}",
    ):

        # ---------------------------------------------------------------
        # Calculate correctness
        # ---------------------------------------------------------------

        marking_result = None
        if question.get("type") == "open_ended":
            marking_result = (
                math_grading.evaluate_open_response(question, user_answer)
                if question.get("grader") == "math"
                else chemistry_grading.evaluate_open_response(question, user_answer)
            )
            is_correct = bool(marking_result["full_credit"])
        else:
            is_correct = logic.check_answer(question, user_answer)

        # Stable identity links any later reflection to this exact answer,
        # including when a structured lesson is restored after a rerun.
        answer_id = uuid4().hex

        # ---------------------------------------------------------------
        # Update durable learner progress
        # ---------------------------------------------------------------

        is_transfer_check = bool(question.get("_is_transfer_check"))
        if not is_transfer_check:
            logic.record_answer(
                st.session_state.progress,
                course_id,
                question,
                is_correct,
            )
            learning_memory.record_attempt(
                st.session_state.progress,
                course_id,
                lesson["id"],
                lesson.get("title", lesson["id"]),
                question,
                is_correct,
                marking_result,
                source="practice",
            )

        # ---------------------------------------------------------------
        # IMPORTANT V1.2 AUTOSAVE HOOK
        # ---------------------------------------------------------------
        #
        # record_answer() changes durable learner state:
        # - questions_attempted
        # - correct_answers
        # - mistakes
        #
        # Therefore the persistent state is now dirty.
        # ---------------------------------------------------------------

        if flow.get("structured_lesson"):
            logic.update_lesson_screen_checkpoint(
                st.session_state.progress, course_id, lesson["id"], {
                    "current_screen": 3,
                    "completed_screens": [1, 2, 3],
                    "completed": False,
                    "screen_3_submitted": True,
                    "question_id": question.get("id"),
                    "last_answer": user_answer,
                    "last_correct": is_correct,
                    "last_marking": marking_result,
                    "answer_id": answer_id,
                    "attempt_number": flow.get("attempt_number", 1),
                    "selected_pathway": flow.get("selected_pathway", "standard"),
                }
            )

        lesson_drafts = (
            st.session_state.progress.get(course_id, {})
            .get("lesson_drafts", {}).get(lesson["id"], {})
        )
        lesson_drafts.pop(draft_id, None)
        state.mark_persistent_dirty()

        # ---------------------------------------------------------------
        # Update transient lesson state
        # ---------------------------------------------------------------

        flow["last_correct"] = is_correct
        flow["last_user_answer"] = user_answer
        flow["last_marking"] = marking_result

        result_record = {
            "answer_id": answer_id,
            "answered_at": datetime.now(timezone.utc).isoformat(),
            "question_id": question.get("id"),
            "question_prompt": str(question.get("prompt") or ""),
            "user_answer": user_answer,
            "correct": is_correct,
            "explanation": question["explanation"],
        }
        if not is_correct:
            distractor_feedback = feedback_guidance.build_distractor_feedback(
                question, user_answer
            )
            if distractor_feedback:
                result_record["distractor_feedback"] = distractor_feedback
            else:
                guidance = feedback_guidance.build_feedback_guidance(question)
                if guidance:
                    result_record["feedback_guidance"] = guidance
        # Store the exact reviewed question provenance alongside each new
        # practice result. Older result records remain valid without these keys.
        result_record.update(question_engine.attempt_metadata(
            question.get("id"),
            course_id=course_id,
            lesson_id=question.get("source_lesson_id") or lesson["id"],
        ))
        if is_transfer_check:
            result_record["evidence_type"] = "independent_transfer"
            result_record["independent"] = True
            result_record["source_skill_id"] = question.get("skill_id")
            result_record["source_lesson_id"] = question.get("source_lesson_id")
        if marking_result is not None:
            result_record.update({
                "score": marking_result["score"],
                "max_marks": marking_result["max_marks"],
                "marking": marking_result,
                "typo_warning": marking_result.get("typo_warning"),
            })
        flow["results"].append(result_record)
        if flow.get("structured_lesson"):
            logic.update_lesson_screen_checkpoint(
                st.session_state.progress, course_id, lesson["id"], {
                    "current_screen": 3,
                    "completed_screens": [1, 2, 3],
                    "completed": False,
                    "screen_3_submitted": True,
                    "question_id": question.get("id"),
                    "last_answer": user_answer,
                    "last_correct": is_correct,
                    "last_marking": marking_result,
                    "answer_id": answer_id,
                    "results": list(flow["results"]),
                    "current_question_index": idx,
                    "attempt_number": flow.get("attempt_number", 1),
                    "selected_pathway": flow.get("selected_pathway", "standard"),
                }
            )

        # ---------------------------------------------------------------
        # Determine next stage
        # ---------------------------------------------------------------

        if (
            flow.get("structured_lesson")
            or not is_correct
            or settings.get("feedback_timing", "Immediate") == "Immediate"
        ):

            flow["stage"] = "feedback"

        elif idx + 1 < total:

            flow["q_index"] = idx + 1
            flow["stage"] = "question"

        else:

            flow["stage"] = "complete"

        # ---------------------------------------------------------------
        # IMPORTANT
        #
        # We must persist BEFORE rerun.
        #
        # st.rerun() stops this execution immediately, meaning app.py
        # will not reach its normal end-of-run flush.
        # ---------------------------------------------------------------

        if flow.get("structured_lesson"):
            if state.flush_persistent_save():
                st.rerun()
            else:
                st.error(
                    "Your answer is recorded in this session, but the save failed. "
                    "Use the retry-save option before leaving; the answer checkpoint remains pending."
                )
        else:
            _rerun_after_persistence()


# ===========================================================================
# MISTAKE REFLECTION
# ===========================================================================

def _render_mistake_reflection(course_id, lesson, flow, result) -> None:
    """Collect an optional learner explanation for this exact incorrect answer."""
    if not isinstance(result, dict) or result.get("correct") is not False:
        return

    answer_id = result.get("answer_id")
    if not isinstance(answer_id, str) or not answer_id.strip():
        answer_id = uuid4().hex
        result["answer_id"] = answer_id

    course_progress = st.session_state.progress.setdefault(course_id, {})
    if not isinstance(course_progress, dict):
        course_progress = {}
        st.session_state.progress[course_id] = course_progress
    existing = mistake_reflections.find_mistake_reflection(
        course_progress, answer_id
    )
    input_key = f"mistake_reflection_input_{answer_id}"
    if input_key not in st.session_state:
        st.session_state[input_key] = (
            existing.get("text", "") if isinstance(existing, dict) else ""
        )

    title = (
        "Edit your mistake reflection (optional)"
        if existing else "What do you think caused this mistake? (optional)"
    )
    with st.expander(title, expanded=not bool(existing)):
        st.caption(
            "Explain what you think happened in your own words. "
            "You can leave this blank and continue; this does not change your score."
        )
        reflection_text = st.text_area(
            "Mistake cause",
            key=input_key,
            height=90,
            max_chars=mistake_reflections.MAX_REFLECTION_LENGTH,
            placeholder=(
                "For example: I used the right formula but substituted the "
                "volume in the wrong units."
            ),
            label_visibility="collapsed",
        )
        if existing:
            st.caption("A reflection is already saved for this answer. You can update it.")
        if st.button(
            "Save reflection",
            key=f"save_mistake_reflection_{answer_id}",
            disabled=not bool(reflection_text.strip()),
        ):
            try:
                record = mistake_reflections.upsert_mistake_reflection(
                    course_progress,
                    answer_id=answer_id,
                    course_id=course_id,
                    lesson_id=lesson["id"],
                    question_id=str(result.get("question_id") or "unknown"),
                    attempt_number=int(flow.get("attempt_number", 1) or 1),
                    text=reflection_text,
                    question_prompt=result.get("question_prompt"),
                )
            except (TypeError, ValueError) as exc:
                st.warning(str(exc))
                return

            result["mistake_reflection_id"] = record["answer_id"]
            if flow.get("structured_lesson"):
                checkpoint = logic.get_lesson_screen_checkpoint(
                    st.session_state.progress, course_id, lesson["id"]
                )
                checkpoint = dict(checkpoint) if isinstance(checkpoint, dict) else {}
                checkpoint["results"] = list(flow.get("results", []))
                checkpoint["answer_id"] = answer_id
                logic.update_lesson_screen_checkpoint(
                    st.session_state.progress, course_id, lesson["id"], checkpoint
                )

            state.mark_persistent_dirty()
            if state.flush_persistent_save():
                st.toast("Mistake reflection saved.")
                st.rerun()
            else:
                st.error(
                    "Your reflection is in this session, but the save was not confirmed. "
                    "Retry saving before leaving this lesson."
                )


# ===========================================================================
# FEEDBACK
# ===========================================================================

def _render_feedback(
    lesson,
    flow,
    course_id=None,
) -> None:
    """
    Render immediate feedback for the current question.
    """

    questions = flow.get("active_questions", lesson["questions"])

    idx = flow["q_index"]

    question = questions[idx]

    if flow.get("structured_lesson"):
        practice_heading = "Post-test questions" if lesson.get("kind") == "assessment" else "Practice set"
        st.markdown(f"### Screen 3 of 3 — {practice_heading}")
        question_label = "Post-test question" if lesson.get("kind") == "assessment" else "Practice question"
        st.caption(f"{question_label} {idx + 1} of {len(questions)}")
        st.markdown(f"#### {question['prompt']}")
        st.caption(f"Your answer: {flow.get('last_user_answer')}")

    is_correct = flow["last_correct"]
    if question.get("_is_transfer_check"):
        st.caption("Transfer check: this result is recorded separately from ordinary practice and does not change the skill's practice accuracy.")
    marking = flow.get("last_marking") if question.get("type") == "open_ended" else None

    feedback_class = (
        "vc-feedback--correct"
        if is_correct
        else "vc-feedback--incorrect"
    )
    display_settings = st.session_state.get("settings", {})
    shake_enabled = (
        not is_correct
        and bool(display_settings.get("answer_shake", False))
        and bool(display_settings.get("animations", True))
        and not bool(display_settings.get("reduced_motion", False))
    )
    if shake_enabled:
        feedback_class += " vc-feedback--shake"

    headline = (
        f"Full marks — {marking.get('score', 0)}/{marking.get('max_marks', 0)}."
        if marking and is_correct
        else (
            f"Partial credit — {marking.get('score', 0)}/{marking.get('max_marks', 0)} marks."
            if marking and marking.get("score", 0) > 0
            else ("That's correct." if is_correct else "Not quite. Let's check the reasoning.")
        )
    )

    display_settings = st.session_state.get("settings", {})
    defer_standard_feedback = (
        not flow.get("structured_lesson")
        and display_settings.get("feedback_timing", "Immediate") != "Immediate"
    )

    current_result_for_support = next(
        (
            item for item in reversed(flow.get("results", []))
            if item.get("question_id") == question.get("id")
            and item.get("user_answer") == flow.get("last_user_answer")
        ),
        None,
    )
    support_answer_id = (
        str(current_result_for_support.get("answer_id") or "")
        if isinstance(current_result_for_support, dict)
        else ""
    )
    if not defer_standard_feedback:
        _record_learning_intervention(
            course_id or flow.get("course_id") or st.session_state.current_course,
            lesson,
            flow,
            "answer_feedback",
            question=question,
            event_suffix=support_answer_id,
        )

    if defer_standard_feedback:
        st.info(
            "Your mistake is recorded. You can add an optional reflection now; "
            "the full answer explanations will appear in the lesson summary."
        )
    else:
        st.markdown(
            f"<div class='vc-feedback {feedback_class}'>"
            f"<strong>{headline}</strong><br>"
            f"{question['explanation']}"
            f"</div>",
            unsafe_allow_html=True,
        )
        if not is_correct:
            distractor_feedback = feedback_guidance.build_distractor_feedback(
                question, flow.get("last_user_answer")
            )
            if distractor_feedback:
                st.markdown("**Why this option is incorrect**")
                st.write(distractor_feedback["explanation"])
            else:
                guidance = feedback_guidance.build_feedback_guidance(question)
                if guidance:
                    st.markdown("**What to check**")
                    st.write(guidance["likely_issue"])
                    st.markdown("**Your next step**")
                    st.write(guidance["next_step"])
                    if guidance.get("worked_example"):
                        st.markdown("**A worked example**")
                        st.write(guidance["worked_example"])
                else:
                    st.caption(
                        "Compare the worked explanation with your attempt. "
                        "No specific error type is assigned because this question has no reviewed guidance tag."
                    )

    if marking and not defer_standard_feedback:
        st.markdown(f"**Marking summary:** {marking.get('feedback', '')}")
        if marking.get("typo_warning"):
            st.warning(marking["typo_warning"])
        with st.expander("Mark-by-mark feedback", expanded=bool(marking.get("typo_warning"))):
            for point in marking.get("marking_points", []):
                icon = "✓" if point.get("met") else "•"
                st.markdown(
                    f"{icon} **{point.get('criteria', 'Marking point')}** — "
                    f"{point.get('marks_awarded', 0)}/{point.get('marks_available', 0)} marks"
                )
                if point.get("feedback"):
                    st.caption(point["feedback"])
        st.markdown("**Model explanation**")
        st.write(question.get("explanation", ""))

    if course_id and not is_correct and not question.get("_is_transfer_check"):
        nudge = learning_memory.feedback_nudge(
            st.session_state.progress,
            course_id,
            question,
            marking,
        )
        if nudge:
            _record_learning_intervention(
                course_id or flow.get("course_id") or st.session_state.current_course,
                lesson,
                flow,
                "targeted_repair",
                question=question,
                event_suffix=support_answer_id,
            )
            st.info(
                f"Learning Fingerprint noticed a repeated rubric snag: "
                f"{nudge['criterion']} has been missed on "
                f"{nudge['misses']} attempts."
            )
            st.markdown(f"**Targeted repair:** {nudge['repair']}")

    # -----------------------------------------------------------------------
    # Optional answer-specific sound cues. Both are off by default.
    # -----------------------------------------------------------------------

    current_result = None
    if not is_correct:
        current_result = next(
            (
                item for item in reversed(flow.get("results", []))
                if item.get("question_id") == question.get("id")
                and item.get("user_answer") == flow.get("last_user_answer")
            ),
            flow.get("results", [])[-1] if flow.get("results") else None,
        )
        _render_mistake_reflection(
            flow.get("course_id") or st.session_state.current_course,
            lesson,
            flow,
            current_result,
        )

    if is_correct and display_settings.get("sound", False):
        _play_beep_once()
    elif not is_correct and display_settings.get("wrong_answer_sound", False):
        answer_id = current_result.get("answer_id") if isinstance(current_result, dict) else None
        sound_key = f"wrong_answer_ting_played_{answer_id}"
        if answer_id and not st.session_state.get(sound_key, False):
            st.session_state[sound_key] = True
            _play_wrong_answer_ting_once()

    # -----------------------------------------------------------------------
    # Next question
    # -----------------------------------------------------------------------

    total = len(questions)

    is_last = (
        idx + 1 >= total
    )

    next_label = (
        "Finish Lesson"
        if is_last
        else "Next Question"
    )

    if st.button(
        next_label,
        type="primary",
        key=f"feedback_next_{lesson['id']}_{idx}",
    ):

        if is_last:
            flow["stage"] = "complete"
            st.rerun()
        else:
            next_index = idx + 1
            if flow.get("structured_lesson"):
                saved = _save_lesson_screen_checkpoint(
                    flow["course_id"], lesson["id"], {
                        "current_screen": 3,
                        "completed_screens": [1, 2, 3],
                        "completed": False,
                        "screen_3_submitted": False,
                        "question_id": questions[next_index].get("id"),
                        "last_answer": None,
                        "last_correct": None,
                        "last_marking": None,
                        "results": list(flow.get("results", [])),
                        "current_question_index": next_index,
                        "attempt_number": flow.get("attempt_number", 1),
                        "selected_pathway": flow.get("selected_pathway", "standard"),
                    }
                )
                if not saved:
                    st.error("The next question is open, but its checkpoint could not be saved. Retry save before leaving.")
                    return
            flow["q_index"] = next_index
            flow["stage"] = "question"
            st.rerun()


# ===========================================================================
# COMPLETE
# ===========================================================================

def _render_complete(
    course,
    lesson,
    flow,
    course_id,
) -> None:
    """
    Render the lesson-completion screen.

    Lesson completion is a durable mutation.

    It is performed exactly once:
        not completed → mark complete → mark dirty

    The normal app.py end-of-run flush then persists it.
    """

    progress = st.session_state.progress

    prog = progress.get(
        course_id
    )

    if prog is None:

        # Defensive creation in case older/invalid state is encountered.
        prog = state.get_course_progress(
            course_id
        )

    completed_lessons = prog.setdefault(
        "completed_lessons",
        [],
    )

    # -----------------------------------------------------------------------
    # Persist completion exactly once
    # -----------------------------------------------------------------------

    if lesson["id"] not in completed_lessons:

        logic.mark_lesson_complete(
            progress,
            course_id,
            lesson["id"],
        )

        # mark_lesson_complete() changed durable learner state.
        state.mark_persistent_dirty()

    settings = st.session_state.settings

    # -----------------------------------------------------------------------
    # Combined results
    # -----------------------------------------------------------------------

    if settings.get(
        "feedback_timing"
    ) != "Immediate":

        st.markdown(
            "<h4>Your results</h4>",
            unsafe_allow_html=True,
        )

        for i, result in enumerate(
            flow["results"],
            start=1,
        ):

            cls = (
                "vc-feedback--correct"
                if result["correct"]
                else "vc-feedback--incorrect"
            )

            mark = (
                "Correct"
                if result["correct"]
                else "Incorrect"
            )

            st.markdown(
                f"<div class='vc-feedback {cls}'>"
                f"<strong>Question {i}: {mark}</strong><br>"
                f"{result['explanation']}"
                f"</div>",
                unsafe_allow_html=True,
            )
            if not result.get("correct"):
                distractor_feedback = result.get("distractor_feedback")
                if isinstance(distractor_feedback, dict):
                    st.markdown("**Why this option is incorrect**")
                    st.write(distractor_feedback.get("explanation", ""))
                else:
                    guidance = result.get("feedback_guidance")
                    if isinstance(guidance, dict):
                        st.markdown("**What to check**")
                        st.write(guidance.get("likely_issue", ""))
                        st.markdown("**Your next step**")
                        st.write(guidance.get("next_step", ""))
                        if guidance.get("worked_example"):
                            st.markdown("**A worked example**")
                            st.write(guidance["worked_example"])


    # -----------------------------------------------------------------------
    # Summary
    # -----------------------------------------------------------------------

    ordinary_results = [x for x in flow["results"] if x.get("evidence_type") != "independent_transfer"]
    transfer_results = [x for x in flow["results"] if x.get("evidence_type") == "independent_transfer"]
    correct_count = sum(1 for result in ordinary_results if result["correct"])
    total_count = len(ordinary_results)

    # Store a single descriptive post-lesson checkpoint for comparison with
    # the one-time baseline. This is not claimed to be a validated learning-gain
    # measure because the diagnostic and practice items are not equivalent forms.
    baseline = prog.setdefault("diagnostics", {}).get(lesson["id"])
    assessments = prog.setdefault("lesson_assessments", {})
    if baseline and flow["results"] and lesson["id"] not in assessments:
        checkpoint = learning_measurement.build_post_lesson_checkpoint(
            baseline,
            flow["results"],
            pathway=baseline.get("outcome_key", "unknown"),
        )
        if checkpoint is not None:
            assessments[lesson["id"]] = checkpoint
            state.mark_persistent_dirty()

    question_word = (
        "question"
        if total_count == 1
        else "questions"
    )

    if total_count:
        st.markdown(
            f"<div class='vc-card'>"
            f"<strong>Lesson complete.</strong> "
            f"You answered {correct_count} of "
            f"{total_count} practice {question_word} correctly."
            f"</div>",
            unsafe_allow_html=True,
        )
    else:
        st.info(
            "Lesson complete. No ordinary practice questions were recorded; "
            "the independent transfer result is shown separately below."
        )
    for transfer_result in transfer_results:
        status = "correct" if transfer_result.get("correct") else "not yet correct"
        st.info(f"Independent transfer check: {status}. This is one application sample, not proof of mastery.")

    assessment = prog.get("lesson_assessments", {}).get(lesson["id"])
    if assessment:
        st.markdown("#### Starting point and practice checkpoint")
        before, after, difference = st.columns(3)
        with before:
            st.metric("Diagnostic baseline", f"{assessment['baseline_score']}/{assessment['baseline_total']}", f"{assessment['baseline_percent']}%")
        with after:
            st.metric("Post-lesson practice", f"{assessment['post_correct']}/{assessment['post_total']}", f"{assessment['post_practice_percent']}%")
        with difference:
            delta = assessment["percentage_point_difference"]
            st.metric("Descriptive difference", f"{delta:+d} pp")
        st.caption(
            "These are descriptive checkpoints, not a validated measure of learning gain: "
            "the diagnostic and lesson-practice questions are different."
        )

    # -----------------------------------------------------------------------
    # Next lesson
    # -----------------------------------------------------------------------

    next_lesson = logic.next_incomplete_lesson(
        progress,
        course_id,
    )

    col1, col2 = st.columns(2)

    with col1:

        if next_lesson is not None:

            if st.button(
                "Continue to Next Lesson",
                type="primary",
                use_container_width=True,
                key="continue_next_lesson",
            ):

                st.session_state.current_lesson = (
                    next_lesson["id"]
                )

                st.session_state.lesson_flow = (
                    state.new_lesson_flow(
                        course_id,
                        next_lesson["id"],
                    )
                )

                # There should normally be nothing pending because the
                # previous completion was flushed at the end of its run.
                # Flush defensively in case a previous save failed.
                state.flush_persistent_save()

                st.rerun()

    with col2:

        if st.button(
            "Back to Course",
            use_container_width=True,
            key="complete_back_to_course",
        ):

            # Clear the resume pointer and flush all pending progress before leaving.
            if not state.clear_active_lesson_resume(course_id, lesson["id"]):
                st.error("Your lesson is still open because its latest changes could not be saved. Retry saving before leaving.")
                return

            st.session_state.current_lesson = None
            st.session_state.lesson_flow = None

            st.rerun()

    # -----------------------------------------------------------------------
    # Add lesson note
    # -----------------------------------------------------------------------

    if st.button(
        "Add a lesson note",
        use_container_width=True,
        key="add_lesson_note",
    ):

        # Session-only note-editor navigation.
        st.session_state.note_draft_title = (
            f"{course['title']} — {lesson['title']}"
        )

        st.session_state.selected_note_id = None

        st.session_state.note_editor_open = True

        st.session_state.nav = "Notes"

        st.rerun()


# ===========================================================================
# VISUAL HELPERS
# ===========================================================================

def _box_class(
    lesson,
) -> str:
    """
    Return the appropriate lesson content box class.
    """

    return (
        "vc-challenge-box"
        if lesson["kind"] == "application"
        else "vc-summary-box"
    )


def _render_audio_cue(sound_b64: str) -> None:
    """Render one optional audio cue; unsupported playback must never break a lesson."""
    try:
        st.markdown(
            f'<audio autoplay="true" playsinline>'
            f'<source src="data:audio/wav;base64,{sound_b64}" type="audio/wav">'
            f'</audio>',
            unsafe_allow_html=True,
        )
    except Exception:
        # Sound is an optional enhancement.
        pass


def _play_beep_once() -> None:
    """Play the short, warm correct-answer cue."""
    _render_audio_cue(logic.get_correct_answer_beep_base64())


def _play_wrong_answer_ting_once() -> None:
    """Play the short descending bell cue for an incorrect answer."""
    _render_audio_cue(logic.get_wrong_answer_beep_base64())