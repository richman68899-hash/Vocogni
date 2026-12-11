"""
app.py — Vocogni application entry point.

Streamlit/Auth0/Supabase remain the application foundation. The optional
LLM-powered Study Guide is rendered by vocogni_ai.py and is isolated from
learner-state persistence.
"""
from __future__ import annotations

import html
import os
from urllib.parse import urlsplit

from i18n import st
import persistence
import state
import styles
from verified_account import is_current_account_verified, verified_badge_html
import onboarding
import release_gate
from vocogni_ai import render_assistant
from legal_notices import render_legal_notices

from sections import browse as browse_section
from sections import flashcards as flashcards_section
from sections import notes as notes_section
from sections import profile as profile_section
from sections import progress as progress_section
from sections import settings as settings_section


NAV_ITEMS = [
    # Put the primary learner action first; supporting areas follow the learning loop.
    ("Learn", "Browse"),
    ("Progress", "Progress"),
    ("Flashcards", "Flashcards"),
    ("Notes", "Notes"),
    ("Profile", "Profile"),
    ("Settings", "Settings"),
]

SECTION_RENDERERS = {
    "Profile": profile_section.render,
    "Progress": progress_section.render,
    "Flashcards": flashcards_section.render,
    "Browse": browse_section.render,
    "Notes": notes_section.render,
    "Settings": settings_section.render,
}




def _render_preauth_language_control() -> None:
    """Allow visitors to choose a temporary language before signing in."""
    options = ["English", "Bahasa Indonesia"]
    current = st.session_state.get("_preauth_language", "English")
    try:
        index = options.index(current)
    except ValueError:
        index = 0
    selected = st.selectbox(
        "Display language",
        options,
        index=index,
        key="preauth_language_selector",
        help="This temporary choice applies before sign-in. Your saved account language takes over after sign-in.",
    )
    st.session_state["_preauth_language"] = selected


def _render_login() -> None:
    """Render the authentication entry screen."""
    _render_preauth_language_control()
    _left, hero, _right = st.columns([1, 2, 1], gap="small")
    with hero:
        st.markdown(
            "<div class='vc-login-hero'>"
            "<h1>Make every learning session count.</h1>"
            "<p class='vc-page-intro'>Explore clear explanations, focused practice, and progress you can track. Vocogni is a prototype, currently available in a limited preview for invited testers.</p>"
            "</div>",
            unsafe_allow_html=True,
        )
        st.warning(
            "**Prototype preview only.** Vocogni is not open to general learners yet. "
            "Access is limited to invited testers. Please use test accounts and do not "
            "enter personal or sensitive information; features and saved data may change."
        )
        st.button(
            "Continue to prototype preview",
            type="primary",
            on_click=st.login,
            args=["auth0"],
            use_container_width=True,
        )

    st.divider()
    st.markdown("#### Terms, privacy & AI safety")
    st.caption("Review these prototype notices before accessing the preview.")
    render_legal_notices(st, compact=True)
    st.stop()


def _render_logo() -> None:
    """Render a compact, accessible Vocogni wordmark in the sidebar."""
    logo_path = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "assets",
        "vocogni_logo.png",
    )
    if os.path.exists(logo_path):
        st.sidebar.image(logo_path, width=132)
    else:
        st.sidebar.markdown(
            "<div class='vc-logo-wrap'>"
            "<div class='vc-logo-row'><span class='vc-logo-mark'>V</span>"
            "<div class='vc-logo-text'>Vocogni</div></div>"
            "</div>",
            unsafe_allow_html=True,
        )
    st.sidebar.markdown(
        "<div class='vc-sidebar-tagline'>Understand <span>·</span> Practice <span>·</span> Progress</div>",
        unsafe_allow_html=True,
    )
    st.sidebar.markdown("<hr class='vc-sidebar-divider'>", unsafe_allow_html=True)


def _render_nav() -> None:
    """Render the persistent sidebar navigation."""
    for label, route in NAV_ITEMS:
        active = st.session_state.nav == route
        if st.sidebar.button(
            label,
            key=f"nav_{route}",
            type="primary" if active else "secondary",
            use_container_width=True,
        ):
            st.session_state.nav = route

    user_name = ""
    email_hint = ""
    try:
        user_name = str(st.user.get("name", "") or "").strip()
        email_hint = str(st.user.get("email", "") or "").strip()
    except Exception:
        user_name = ""
        email_hint = ""

    if not user_name:
        profile = st.session_state.get("profile", {})
        if isinstance(profile, dict):
            user_name = str(profile.get("name", "") or "").strip()

    if user_name or email_hint:
        identity = user_name or email_hint
        initial = html.escape(identity[:1].upper() or "A", quote=True)
        hover_label = html.escape(
            f"Signed in as {user_name}" if user_name else "Signed-in account",
            quote=True,
        )
        st.sidebar.markdown("<hr>", unsafe_allow_html=True)
        verified_badge = (
            verified_badge_html(18) if is_current_account_verified() else ""
        )
        visible_name = html.escape(identity, quote=True)
        st.sidebar.markdown(
            "<div style='display:flex;align-items:center;gap:.55rem;padding:.2rem 0;min-width:0;'>"
            f"<span title='{hover_label}' aria-label='{hover_label}' "
            "style='display:inline-flex;align-items:center;justify-content:center;"
            "width:2rem;height:2rem;flex:0 0 2rem;border-radius:50%;border:1px solid var(--vc-border,#d8e1dc);"
            "font-weight:700;cursor:default;'>"
            f"{initial}</span>"
            f"<span class='vc-muted' style='min-width:0;overflow-wrap:anywhere;'>{visible_name}</span>"
            f"{verified_badge}</div>",
            unsafe_allow_html=True,
        )


def _render_persistence_status() -> None:
    st.sidebar.markdown("<hr>", unsafe_allow_html=True)
    state.render_save_status()


def _render_logout() -> None:
    """Save pending learner state before ending the authenticated session."""
    if not st.sidebar.button(
        "Log out",
        key="vocogni_logout",
        use_container_width=True,
    ):
        return

    # Force a final save through the normal autosave path so a failure
    # remains visible, keeps the data marked dirty, and exposes Retry save.
    state.mark_persistent_dirty()

    if not state.flush_persistent_save():
        error = st.session_state.get("_persistent_save_error")
        message = (
            "Vocogni could not save your latest progress. "
            "You have not been logged out. Use Retry save before leaving."
        )
        if error:
            message += f" Details: {error}"
        st.error(message)
        return

    st.logout()


def _load_persistent_state() -> None:
    state.load_saved_learner_state()


def _load_persistent_state_safely() -> bool:
    """Block the learner UI when durable state could not be restored."""
    try:
        _load_persistent_state()
    except Exception:
        # Never continue into an empty default workspace after a load failure:
        # the normal end-of-run autosave could overwrite valid data with defaults.
        st.error(
            "Vocogni could not load your saved learning data. "
            "Your lessons are paused, and no empty learner state will be saved. "
            "Check your connection and retry."
        )
        st.caption(
            "If the problem continues, contact the person operating Vocogni. "
            "Do not refresh repeatedly while a save or account change is in progress."
        )
        if st.button(
            "Retry loading saved learning data",
            key="retry_persistent_state_load",
            type="primary",
        ):
            st.rerun()
        st.stop()
        return False
    return True


def _mobile_dev_preview_enabled() -> bool:
    """Return whether the operator explicitly enabled private LAN preview."""
    return os.environ.get("VOCogni_MOBILE_DEV_PREVIEW", "").strip().casefold() in {
        "1", "true", "yes", "on"
    }


def _mobile_dev_access_token() -> str:
    """Read the LAN-preview token from server-side Streamlit secrets."""
    try:
        token = str(st.secrets["mobile_dev"]["access_token"]).strip()
    except Exception:
        return ""
    return token if len(token) >= 32 else ""


def _require_mobile_dev_access() -> None:
    """Require a server-side token before rendering the LAN developer workspace."""
    import hmac

    expected_token = _mobile_dev_access_token()
    if not expected_token:
        st.error(
            "Mobile developer preview is not configured safely. "
            "Add a token of at least 32 characters to "
            ".streamlit/secrets.toml under [mobile_dev]."
        )
        st.stop()

    if st.session_state.get("_mobile_dev_access_granted") is True:
        return

    st.title("Vocogni Mobile Developer Preview")
    st.caption("Enter the private access code configured by the operator.")
    with st.form("vocogni_mobile_dev_access"):
        supplied_token = st.text_input("Access code", type="password")
        submitted = st.form_submit_button("Unlock developer preview")

    if submitted:
        if hmac.compare_digest(supplied_token, expected_token):
            st.session_state["_mobile_dev_access_granted"] = True
            st.rerun()
        else:
            st.error("Incorrect access code.")
    st.stop()


def _request_uses_loopback_host() -> bool:
    """Allow the local developer entry point only through a loopback URL."""
    try:
        host_header = str(st.context.headers.get("host", "") or "").strip()
    except Exception:
        return False
    if not host_header:
        return False
    try:
        hostname = (urlsplit(f"//{host_header}").hostname or "").casefold()
    except ValueError:
        return False
    return hostname in {"localhost", "127.0.0.1", "::1"}


_LOCAL_PERSISTENT_STATE_KEYS = {
    "profile",
    "progress",
    "flashcard_library",
    "notes",
    "whiteboards",
    "note_folders",
    "next_note_folder_id",
    "milestones",
    "next_milestone_id",
    "settings",
    "streak_garden",
    "next_note_id",
}


def _apply_local_learner_snapshot(snapshot: dict) -> None:
    """Replace the durable local learner bundle and clear transient UI state."""
    if not isinstance(snapshot, dict) or not _LOCAL_PERSISTENT_STATE_KEYS.issubset(snapshot):
        raise ValueError("The learner snapshot is incomplete and cannot be restored safely.")

    snapshot = dict(snapshot)
    # Backups created before Flashcards remain restorable.
    snapshot.setdefault("flashcard_library", __import__("flashcards").empty_library())
    for key in _LOCAL_PERSISTENT_STATE_KEYS:
        st.session_state[key] = snapshot[key]

    state.reset_transient_learning_state()
    st.session_state.nav = "Browse"


def _render_local_developer_tools() -> None:
    """Expose local-only tools, including reversible synthetic learner testing."""
    st.info(
        "Local developer workspace · data is stored on this computer in "
        ".vocogni_dev/learner_progress.json. This entry point does not use "
        "Auth0 or Supabase."
    )
    with st.expander("Developer tools", expanded=False):
        st.markdown(
            "**Synthetic learner mode** uses a fictional Grade 8 profile and "
            "generated practice/diagnostic evidence based on Vocogni's verified "
            "question catalogue. It populates Progress, Learning Intelligence, "
            "recommendations, Mastery Receipt, Coach, and Notes so you can test "
            "those screens without entering real learner data. It is test data, "
            "not a real learner or evidence of actual learning outcomes."
        )

        current_snapshot = state._build_persistent_state()
        has_backup = persistence.synthetic_learner_backup_exists()

        from developer_mode import is_synthetic_learner_state

        legacy_sample_detected = (
            not has_backup and is_synthetic_learner_state(current_snapshot)
        )

        if has_backup:
            st.success(
                "Synthetic learner mode is active. Your previous local workspace "
                "has been backed up and can be restored."
            )
            st.caption(
                "Exiting restores the exact learner data that was present before "
                "the sample was loaded. Any changes made while using the synthetic "
                "learner will be discarded."
            )
            if st.button(
                "Exit synthetic learner and restore previous workspace",
                key="exit_synthetic_restore_previous",
                type="primary",
                use_container_width=True,
            ):
                try:
                    previous_snapshot = persistence.load_synthetic_learner_backup()
                    _apply_local_learner_snapshot(previous_snapshot)
                    state.mark_persistent_dirty()
                    restored = state.flush_persistent_save()
                    if not restored:
                        st.error(
                            "The previous workspace is loaded in this session, but "
                            "saving it did not succeed. Your backup has been kept. "
                            "Use Retry save, then press Exit again if needed."
                        )
                    else:
                        persistence.clear_synthetic_learner_backup()
                        st.toast("Previous local workspace restored.", icon="✅")
                        st.rerun()
                except Exception as exc:
                    st.error(f"Could not restore the previous workspace: {exc}")

        elif legacy_sample_detected:
            st.warning(
                "This synthetic learner was loaded by an older version of Vocogni. "
                "That version did not create a backup, so the workspace that existed "
                "before the sample was loaded cannot be restored automatically."
            )
            st.caption(
                "You can still exit synthetic mode by resetting the local workspace "
                "to a clean, blank learner. This removes the synthetic profile, "
                "practice evidence, and test note."
            )
            if st.button(
                "Exit synthetic learner and reset to blank workspace",
                key="exit_synthetic_reset_blank",
                type="primary",
                use_container_width=True,
            ):
                try:
                    _apply_local_learner_snapshot(state._build_default_persistent_state())
                    state.mark_persistent_dirty()
                    if not state.flush_persistent_save():
                        st.error(
                            "The blank workspace is active in this session, but saving "
                            "failed. Your changes remain pending; use Retry save."
                        )
                    else:
                        st.toast("Synthetic learner removed. Blank workspace restored.", icon="✅")
                        st.rerun()
                except Exception as exc:
                    st.error(f"Could not reset the local workspace: {exc}")

        else:
            st.caption(
                "Loading the sample first saves a private backup of your current "
                "local workspace. Use the Exit button to restore it later."
            )
            if st.button(
                "Load synthetic sample learner",
                key="activate_local_synthetic_learner",
                type="primary",
                use_container_width=True,
            ):
                try:
                    from developer_mode import build_synthetic_learner_state

                    sample = build_synthetic_learner_state()
                    persistence.save_synthetic_learner_backup(current_snapshot)
                    _apply_local_learner_snapshot(sample)
                    state.mark_persistent_dirty()

                    if not state.flush_persistent_save():
                        # Put the original data back into the current session.
                        # Keep the backup until that original state is confirmed saved.
                        _apply_local_learner_snapshot(current_snapshot)
                        state.mark_persistent_dirty()
                        if state.flush_persistent_save():
                            persistence.clear_synthetic_learner_backup()
                        st.error(
                            "The synthetic sample could not be saved. Your previous "
                            "workspace has been restored in this session; check the "
                            "save status before trying again."
                        )
                    else:
                        st.toast("Synthetic learner loaded. Your previous workspace is backed up.", icon="✅")
                        st.rerun()
                except Exception as exc:
                    # If setup failed after creating the backup, restore it rather
                    # than leaving a half-activated synthetic mode.
                    if persistence.synthetic_learner_backup_exists():
                        try:
                            previous_snapshot = persistence.load_synthetic_learner_backup()
                            _apply_local_learner_snapshot(previous_snapshot)
                            state.mark_persistent_dirty()
                            if state.flush_persistent_save():
                                persistence.clear_synthetic_learner_backup()
                        except Exception:
                            pass
                    st.error(f"Could not load the synthetic learner: {exc}")


def main() -> None:
    """Run Vocogni, either as the authenticated app or the loopback-only local workspace."""
    st.set_page_config(
        page_title="Vocogni",
        page_icon="🎓",
        layout="wide",
    )

    local_developer_mode = persistence.local_developer_mode_enabled()
    if local_developer_mode:
        # The dedicated dev_app.py entry point sets this process-local flag.
        # LAN access is opt-in and requires a server-side access token.
        if not _request_uses_loopback_host():
            if not _mobile_dev_preview_enabled():
                st.error(
                    "Remote access to Local Developer Mode is disabled. "
                    "Enable the protected mobile preview explicitly to use LAN access."
                )
                st.stop()
            _require_mobile_dev_access()
        is_logged_in = True
    else:
        # Fail closed for learner-facing access until the operator has completed
        # the required child-safety, privacy, consent, and support prerequisites.
        # The private-preview flag is for restricted operator testing only; it is
        # not a public-launch approval and must never be set on a public deployment.
        # Check preview identity before loading any learner state. A configured
        # allowlist may let an unauthenticated visitor reach Auth0, but the gate is
        # re-evaluated after login and before Supabase is queried.
        try:
            is_logged_in = bool(st.user.is_logged_in)
        except Exception:
            # An unknown authentication state must never be downgraded to anonymous:
            # that could otherwise bypass the authenticated preview allowlist.
            st.error(
                "Vocogni could not verify your sign-in state. "
                "Access is paused and no learner data was loaded."
            )
            st.stop()

        authenticated_subject = release_gate.authenticated_subject_from_user(
            st.user,
            is_logged_in=is_logged_in,
        )

        block_reason = release_gate.learner_access_block_reason(
            is_logged_in=is_logged_in,
            authenticated_subject=authenticated_subject,
        )
        if block_reason:
            if not is_logged_in:
                _render_preauth_language_control()
            st.title("Vocogni is not open to learners yet")
            st.warning(block_reason)
            st.caption(
                "This is a pre-launch safeguard. The application has not loaded an "
                "account, course progress, notes, or other learner data."
            )
            render_legal_notices(st, compact=True)
            if is_logged_in and st.button("Sign out of this account", key="release_gate_sign_out"):
                st.logout()
            st.stop()

        if not st.user.is_logged_in:
            st.markdown(styles.build_css({}), unsafe_allow_html=True)
            _render_login()

    state.init_session_state()
    if not _load_persistent_state_safely():
        return

    # Restore the last active lesson after a full browser refresh. The lesson
    # pointer and answer drafts are durable; the live Streamlit flow is not.
    state.restore_active_lesson_session()

    # Apply the learner's saved theme before rendering any authenticated UI.
    # This avoids a late style injection after the page content has appeared.
    accessibility_overrides = "<style>\n/* Keep inactive sidebar navigation readable in every theme. */\nsection[data-testid=\"stSidebar\"] .stButton > button[kind=\"secondary\"],\nsection[data-testid=\"stSidebar\"] button[data-testid=\"stBaseButton-secondary\"] {\n    color: var(--vc-text) !important;\n    opacity: 1 !important;\n}\nsection[data-testid=\"stSidebar\"] .stButton > button[kind=\"secondary\"] *,\nsection[data-testid=\"stSidebar\"] button[data-testid=\"stBaseButton-secondary\"] * {\n    color: inherit !important;\n    opacity: 1 !important;\n}\n.vc-account-status {\n    display: block;\n    color: var(--vc-text) !important;\n    font-size: 0.88rem !important;\n    font-weight: 550;\n    line-height: 1.5;\n    overflow-wrap: anywhere;\n}\n/* The guided-tour Back button can be disabled on its first step. */\n.st-key-tutorial_back button[data-testid=\"stBaseButton-secondary\"]:disabled {\n    color: var(--vc-subtext) !important;\n    opacity: 1 !important;\n    border-color: var(--vc-border) !important;\n}\n</style>"
    st.markdown(
        styles.build_css(st.session_state.settings) + accessibility_overrides,
        unsafe_allow_html=True,
    )
    if local_developer_mode:
        _render_local_developer_tools()
    onboarding.render_tutorial(st)

    _render_logo()
    _render_nav()
    if not local_developer_mode:
        _render_logout()
    else:
        st.sidebar.caption("LOCAL DEVELOPER MODE · loopback only")

    renderer = SECTION_RENDERERS.get(
        st.session_state.nav,
        browse_section.render,
    )
    renderer()

    # The Study Guide uses the current session's learner context but does not
    # mutate or persist learner state. External AI calls require session opt-in.
    if st.session_state.nav == "Browse":
        render_assistant(
            st,
            st.session_state.profile,
            st.session_state.progress,
            settings=st.session_state.settings,
            notes=st.session_state.notes,
            milestones=st.session_state.milestones,
        )

    previous_save_count = int(st.session_state.get("_persistent_save_count", 0) or 0)
    state.flush_persistent_save()
    current_save_count = int(st.session_state.get("_persistent_save_count", 0) or 0)
    settings_save_confirmation = bool(
        st.session_state.pop("_settings_save_confirmation_pending", False)
    )
    if current_save_count > previous_save_count or settings_save_confirmation:
        st.toast("Changes saved", icon="✅")

    _render_persistence_status()


if __name__ == "__main__":
    main()
