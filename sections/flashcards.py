"""Flashcards learner interface: private decks, multi-panel cards and practice."""
from __future__ import annotations

from copy import deepcopy

from i18n import st
import flashcards as fc
import flashcard_scheduler as scheduler
import state


def _library() -> dict:
    raw = st.session_state.get("flashcard_library")
    normalized = fc.normalize_library(raw)
    if normalized != raw:
        st.session_state["flashcard_library"] = normalized
    return normalized


def _save() -> None:
    state.mark_persistent_dirty()
    # The app's normal end-of-run autosave performs the write. Never show a
    # success state here; persistence status remains authoritative.


def _deck_map(library: dict) -> dict[str, dict]:
    return {deck["deck_id"]: deck for deck in library["decks"]}


def render() -> None:
    library = _library()
    st.title("Flashcards")
    st.caption(
        "Build reusable study cards, test recall, and review material on a schedule. "
        "Results from personal cards are kept separate from verified course assessments."
    )
    overview = fc.analytics(library)
    metrics = st.columns(4)
    metrics[0].metric("Decks", overview["decks"])
    metrics[1].metric("Cards", overview["cards"])
    metrics[2].metric("Reviews", overview["reviews"])
    metrics[3].metric("MCQ accuracy", (
        f"{round(100 * overview['mcq_correct'] / overview['mcq_attempts'])}%"
        if overview["mcq_attempts"] else "—"
    ))

    tabs = st.tabs(["Study", "My decks", "Create"])
    with tabs[0]:
        _render_study(library)
    with tabs[1]:
        _render_decks(library)
    with tabs[2]:
        _render_create(library)


def _render_study(library: dict) -> None:
    decks = _deck_map(library)
    if not decks:
        st.info("Create a deck and add cards before starting a study session.")
        return
    deck_options = {"All decks": ""}
    deck_options.update({deck["title"]: deck_id for deck_id, deck in decks.items()})
    selected_title = st.selectbox("Deck", list(deck_options), key="fc_study_deck")
    deck_id = deck_options[selected_title]
    activity = st.radio("Activity", ["Flashcard recall", "Multiple-choice practice"], horizontal=True, key="fc_activity")
    activity_key = "mcq" if activity.startswith("Multiple") else "recall"
    session = scheduler.build_session(library, deck_id=deck_id or None, activity=activity_key, limit=50)
    if not session:
        st.success("No cards are currently due in this selection.")
        st.caption("You can create cards or choose another deck. New cards are available immediately.")
        return
    card_ids = [card["card_id"] for card in session]
    chosen_id = st.selectbox(
        f"Due cards ({len(session)})",
        card_ids,
        format_func=lambda cid: session[card_ids.index(cid)]["front"][:75],
        key="fc_current_card",
    )
    card = library["cards"][chosen_id]
    if activity_key == "recall":
        _render_recall(library, card)
    else:
        _render_mcq(library, card)


def _render_recall(library: dict, card: dict) -> None:
    st.markdown("#### Recall")
    st.markdown(card["front"])
    reveal_key = f"fc_revealed_{card['card_id']}_{card['card_version']}"
    if not st.session_state.get(reveal_key, False):
        if st.button("Reveal answer", type="primary", key=f"fc_reveal_{card['card_id']}"):
            st.session_state[reveal_key] = True
            st.rerun()
        return
    st.divider()
    st.markdown("**Answer**")
    st.markdown(card["back"])
    for panel in card["panels"]:
        with st.expander(panel["title"]):
            st.markdown(panel["content"])
    st.caption("Rate how well you recalled the answer. This is self-assessment, not a verified mastery result.")
    cols = st.columns(4)
    labels = [("Again", "again"), ("Hard", "hard"), ("Good", "good"), ("Easy", "easy")]
    for col, (label, rating) in zip(cols, labels):
        if col.button(label, key=f"fc_rate_{card['card_id']}_{rating}", use_container_width=True):
            fc.record_event(library, card["card_id"], "recall", None, rating=rating)
            _save()
            st.session_state[reveal_key] = False
            st.toast("Review recorded.")
            st.rerun()


def _render_mcq(library: dict, card: dict) -> None:
    variants = card.get("question_variants", [])
    if not variants:
        st.info("This card has no multiple-choice variant yet. Add one from the Create tab.")
        return
    variant = variants[0]
    st.markdown("#### Multiple-choice practice")
    st.markdown(variant["prompt"])
    answer = st.radio("Choose one answer", variant["options"], key=f"fc_mcq_answer_{variant['variant_id']}")
    if st.button("Check answer", type="primary", key=f"fc_mcq_check_{variant['variant_id']}"):
        correct = answer == variant["answer"]
        fc.record_event(library, card["card_id"], "mcq", correct)
        _save()
        st.session_state[f"fc_mcq_result_{variant['variant_id']}"] = {
            "answer": answer, "correct": correct,
        }
    result = st.session_state.get(f"fc_mcq_result_{variant['variant_id']}")
    if result:
        if result["correct"]:
            st.success("Correct.")
        else:
            st.warning(f"Not quite. Correct answer: {variant['answer']}")
        if variant.get("explanation"):
            st.markdown(variant["explanation"])
        st.caption("This result belongs to your personal deck; it does not update verified course mastery.")


def _render_decks(library: dict) -> None:
    if not library["decks"]:
        st.info("No decks yet.")
        return
    for deck in library["decks"]:
        cards = [card for card in library["cards"].values() if card["deck_id"] == deck["deck_id"]]
        with st.container(border=True):
            st.subheader(deck["title"])
            st.caption(f"{len(cards)} cards · {deck['subject_id'].title()}")
            if cards:
                for card in cards:
                    with st.expander(card["front"][:100]):
                        st.markdown(card["back"])
                        for panel in card["panels"]:
                            st.markdown(f"**{panel['title']}**")
                            st.markdown(panel["content"])
                        st.caption(f"Version {card['card_version']}")
                        panels_default = "\n".join(
                            f"{panel['type']} | {panel['title']} | {panel['content']}"
                            for panel in card["panels"]
                        )
                        with st.form(f"fc_edit_form_{card['card_id']}"):
                            edited_front = st.text_area("Edit front / question", value=card["front"], key=f"fc_edit_front_{card['card_id']}", max_chars=fc.MAX_TEXT)
                            edited_back = st.text_area("Edit back / answer", value=card["back"], key=f"fc_edit_back_{card['card_id']}", max_chars=fc.MAX_TEXT)
                            edited_panels_raw = st.text_area(
                                "Supporting panels (one per line: type | title | content)",
                                value=panels_default,
                                key=f"fc_edit_panels_{card['card_id']}",
                                help="Use the supported panel types listed in the creation form. Leave blank to remove all supporting panels.",
                            )
                            edited = st.form_submit_button("Save card changes")
                        if edited:
                            try:
                                edited_panels = []
                                for line in edited_panels_raw.splitlines():
                                    parts = [part.strip() for part in line.split("|", 2)]
                                    if len(parts) != 3:
                                        raise ValueError("Each supporting panel must use: type | title | content")
                                    edited_panels.append({"type": parts[0], "title": parts[1], "content": parts[2]})
                                fc.update_card(library, card["card_id"], front=edited_front, back=edited_back, panels=edited_panels)
                                _save()
                                st.success("Card updated. Its content version has been incremented.")
                                st.rerun()
                            except ValueError as exc:
                                st.error(str(exc))
                        if st.button("Delete card", key=f"fc_delete_{card['card_id']}"):
                            fc.delete_card(library, card["card_id"])
                            _save()
                            st.rerun()
            else:
                st.caption("This deck is empty.")


def _render_create(library: dict) -> None:
    st.subheader("Create a deck")
    with st.form("fc_create_deck_form"):
        title = st.text_input("Deck name", max_chars=120)
        subject = st.selectbox("Subject", ["Mathematics"])
        create = st.form_submit_button("Create deck")
    if create:
        try:
            fc.create_deck(library, title, subject.casefold())
            _save()
            st.success("Deck created.")
            st.rerun()
        except ValueError as exc:
            st.error(str(exc))

    if not library["decks"]:
        return
    st.divider()
    st.subheader("Create a card")
    decks = _deck_map(library)
    with st.form("fc_create_card_form"):
        deck_title = st.selectbox("Save to deck", list(decks.values()), format_func=lambda d: d["title"])
        front = st.text_area("Front / question", max_chars=fc.MAX_TEXT)
        back = st.text_area("Back / answer", max_chars=fc.MAX_TEXT)
        st.markdown("**Optional supporting panel**")
        panel_type = st.selectbox("Panel type", ["explanation", "worked_example", "hint", "visual", "common_mistake", "related_concept"])
        panel_title = st.text_input("Panel title")
        panel_content = st.text_area("Panel content", max_chars=fc.MAX_TEXT)
        additional_panels_raw = st.text_area("Additional panels (one per line: type | title | content)", help="Supported types: explanation, worked_example, hint, visual, common_mistake, related_concept. Use | between the three fields.")
        st.markdown("**Optional multiple-choice variant**")
        mcq_prompt = st.text_input("MCQ prompt")
        options_text = st.text_area("Options (one per line; leave blank to skip)")
        correct_option = st.text_input("Correct option (must exactly match one line)")
        mcq_explanation = st.text_area("MCQ explanation")
        submitted = st.form_submit_button("Save card", type="primary")
    if submitted:
        try:
            panels = []
            if panel_title.strip() or panel_content.strip():
                panels.append({"type": panel_type, "title": panel_title, "content": panel_content})
            for line in additional_panels_raw.splitlines():
                parts = [part.strip() for part in line.split("|", 2)]
                if len(parts) != 3:
                    raise ValueError("Each additional panel must use: type | title | content")
                panels.append({"type": parts[0], "title": parts[1], "content": parts[2]})
            variant = None
            if mcq_prompt.strip() or options_text.strip() or correct_option.strip():
                options = [line.strip() for line in options_text.splitlines() if line.strip()]
                variant = {
                    "prompt": mcq_prompt,
                    "options": options,
                    "answer": correct_option,
                    "explanation": mcq_explanation,
                }
            fc.create_card(library, deck_title["deck_id"], front, back, panels=panels, variant=variant)
            _save()
            st.success("Card saved.")
            st.rerun()
        except (ValueError, TypeError, KeyError) as exc:
            st.error(str(exc))
    st.caption("Cards are private to this learner. AI-generated drafts, image uploads, matching and ordering activities are not part of this first release.")
