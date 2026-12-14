"""sections/progress.py — Progress tracker (spec sections 10-13, 18)."""

import html

from i18n import st
import data
import logic
import coach
import state
import adaptive_learning
import intervention_tracking
import skill_confirmation
import learner_choices


# The overview stays open on first use; detailed panels start collapsed to
# reduce the amount of information shown at once. Learner choices are saved
# inside the existing durable settings object.
_PROGRESS_SECTION_DEFAULTS = {
    "overview": True,
    "topic_detail": False,
    "mastery_receipt": False,
    "recommendations": True,
    "coach": False,
    "lesson_diagnostics": False,
    "ai_summary": False,
}


def _section_widget_key(section_id):
    return f"progress_section_expanded_{section_id}"


def _ensure_section_widget_state(section_id):
    """Seed the expander from the learner's saved layout preference."""
    key = _section_widget_key(section_id)
    if key in st.session_state:
        return

    settings = st.session_state.get("settings", {})
    saved_sections = settings.get("progress_sections", {}) if isinstance(settings, dict) else {}
    saved_value = saved_sections.get(section_id) if isinstance(saved_sections, dict) else None
    if isinstance(saved_value, bool):
        st.session_state[key] = saved_value
    else:
        st.session_state[key] = _PROGRESS_SECTION_DEFAULTS[section_id]


def _save_section_state(section_id):
    """Persist expander changes using Vocogni's existing learner autosave."""
    key = _section_widget_key(section_id)
    expanded = bool(st.session_state.get(key, _PROGRESS_SECTION_DEFAULTS[section_id]))

    settings = st.session_state.get("settings")
    if not isinstance(settings, dict):
        settings = {}
        st.session_state.settings = settings

    saved_sections = settings.get("progress_sections")
    if not isinstance(saved_sections, dict):
        saved_sections = {}
    else:
        saved_sections = dict(saved_sections)

    if saved_sections.get(section_id) != expanded:
        saved_sections[section_id] = expanded
        settings["progress_sections"] = saved_sections
        state.mark_persistent_dirty()


# Make scope visible before opening a section. "All courses" means the
# feature aggregates learner activity and does not depend on the course
# currently selected elsewhere. Course-specific panels have their own selector.
_PROGRESS_SECTION_SCOPE = {
    "overview": "All courses",
    "topic_detail": "Course selection required",
    "mastery_receipt": "Course selection required",
    "recommendations": "All courses",
    "coach": "Course + lesson selection",
    "lesson_diagnostics": "Course selection required",
    "ai_summary": "All courses",
}


def _progress_section(section_id, title):
    """Create a stateful expander with a clear course-dependency label."""
    _ensure_section_widget_state(section_id)
    scope = _PROGRESS_SECTION_SCOPE.get(section_id, "Scope not specified")
    return st.expander(
        f"{title} · {scope}",
        expanded=_PROGRESS_SECTION_DEFAULTS[section_id],
        key=_section_widget_key(section_id),
        on_change=_save_section_state,
        args=(section_id,),
    )


def render():
    st.markdown("<h1>Progress</h1>", unsafe_allow_html=True)
    st.markdown(
        "<p class='vc-page-intro'>Review your practice, spot recurring mistakes, and choose a useful next step.</p>",
        unsafe_allow_html=True,
    )

    progress = st.session_state.progress
    profile = st.session_state.profile
    stats = logic.overall_stats(progress)

    if not _has_learning_activity(stats):
        with st.container(border=True):
            st.subheader("Your learning progress will appear here")
            st.write(
                "You haven't recorded any course activity yet. Start a course to build "
                "your first progress record. Your dashboard will update as you complete "
                "lessons and answer practice questions."
            )
            if st.button(
                "Explore courses",
                key="progress_empty_state_explore",
                type="primary",
                use_container_width=True,
            ):
                st.session_state.current_course = None
                st.session_state.current_lesson = None
                st.session_state.lesson_flow = None
                st.session_state.nav = "Browse"
                st.rerun()
        return

    with _progress_section("overview", "Overview"):
        _render_overview(progress)

    # Surface the next useful action directly after the overview.
    with _progress_section("recommendations", "Recommended next steps"):
        _render_recommendations(progress)

    with _progress_section("topic_detail", "Topic progress"):
        _render_topic_detail(progress)

    with _progress_section("mastery_receipt", "Mastery Receipt"):
        _render_mastery_receipt(progress)

    with _progress_section("coach", "Coach"):
        coach.render(progress, show_heading=False)

    with _progress_section("lesson_diagnostics", "Lesson diagnostics"):
        _render_lesson_diagnostics(progress)

    with _progress_section("ai_summary", "Learning summary"):
        _render_ai_summary(profile, progress)


def _has_learning_activity(stats):
    """Return whether the learner has started or recorded course activity."""
    for key in (
        "courses_attempted",
        "courses_completed",
        "lessons_completed",
        "questions_attempted",
    ):
        try:
            if int((stats or {}).get(key, 0) or 0) > 0:
                return True
        except (TypeError, ValueError, OverflowError):
            continue
    return False


def _stat_block(label, value):
    st.markdown(
        f"<div class='vc-stat-number'>{value}</div><div class='vc-stat-label'>{label}</div>",
        unsafe_allow_html=True,
    )


def _render_overview(progress):
    st.caption("A snapshot of courses, completed lessons, practice attempts, and recorded results.")
    st.caption("Start with the key learning measures. Open additional details when you need them.")
    stats = logic.overall_stats(progress)
    attempted = max(0, int(stats.get("questions_attempted", 0) or 0))
    correct = max(0, int(stats.get("correct_answers", 0) or 0))
    accuracy = f"{round(correct / attempted * 100)}%" if attempted else "—"

    measures = (
        ("Courses started", stats.get("courses_attempted", 0)),
        ("Lessons completed", stats.get("lessons_completed", 0)),
        ("Questions attempted", attempted),
        ("Practice accuracy", accuracy),
    )
    # Two-column rows stay legible on narrow screens and retain visual balance on desktop.
    for start in range(0, len(measures), 2):
        columns = st.columns(2, gap="medium")
        for column, (label, value) in zip(columns, measures[start:start + 2]):
            with column:
                _stat_block(label, value)

    if st.checkbox("Show more activity details", key="progress_show_more_stats"):
        details = (
            ("Courses completed", stats.get("courses_completed", 0)),
            ("Correct answers", correct),
            ("Mistakes recorded", stats.get("total_mistakes", 0)),
        )
        for start in range(0, len(details), 2):
            columns = st.columns(2, gap="medium")
            for column, (label, value) in zip(columns, details[start:start + 2]):
                with column:
                    _stat_block(label, value)

        diagnostic_records = [
            record
            for course_progress in progress.values()
            if isinstance(course_progress, dict)
            for record in course_progress.get("diagnostics", {}).values()
            if isinstance(record, dict)
        ]
        lesson_assessments = [
            record
            for course_progress in progress.values()
            if isinstance(course_progress, dict)
            for record in course_progress.get("lesson_assessments", {}).values()
            if isinstance(record, dict)
        ]
        avg_baseline = (
            round(sum(item.get("percent", 0) for item in diagnostic_records) / len(diagnostic_records))
            if diagnostic_records else "—"
        )
        avg_post = (
            round(sum(item.get("post_practice_percent", 0) for item in lesson_assessments) / len(lesson_assessments))
            if lesson_assessments else "—"
        )
        checkpoints = (
            ("Diagnostics completed", len(diagnostic_records)),
            ("Average baseline", f"{avg_baseline}%" if diagnostic_records else "—"),
            ("Average post-lesson practice", f"{avg_post}%" if lesson_assessments else "—"),
        )
        for start in range(0, len(checkpoints), 2):
            columns = st.columns(2, gap="medium")
            for column, (label, value) in zip(columns, checkpoints[start:start + 2]):
                with column:
                    _stat_block(label, value)
        st.caption(
            "Practice accuracy uses recorded practice questions only. Entry diagnostics and "
            "post-lesson checks are shown separately; comparisons are descriptive and do not "
            "establish learning gain."
        )
    else:
        st.caption(
            "Practice accuracy uses recorded practice questions only. Entry diagnostics are "
            "separate and can be reviewed in the additional activity details."
        )


_STRENGTH_BADGE_CLASS = {"Strength": "vc-badge--success", "Weakness": "vc-badge--warn", "Developing": ""}



def _render_topic_detail(progress):
    st.caption("Choose a course to review lesson progress, answer accuracy, and recurring mistakes.")
    courses = data.all_courses_in_order()
    labels = [c["topic_label"] for c in courses]
    selected_label = st.selectbox("Select a topic", labels, key="progress_topic_select")
    course = next(c for c in courses if c["topic_label"] == selected_label)
    course_id = course["id"]
    prog = progress.get(course_id, {})

    pct = logic.course_lesson_progress_percent(progress, course_id)
    accuracy = logic.course_accuracy(progress, course_id)
    strength = logic.classify_strength(accuracy)

    st.progress(pct)
    lessons_done = len(prog.get("completed_lessons", []))
    st.markdown(
        f"<span class='vc-muted'>{pct}% course progress — {lessons_done} of "
        f"{len(course['lessons'])} learning lessons completed</span>",
        unsafe_allow_html=True,
    )
    diagnostic_id = logic.course_diagnostic_lesson_id(course_id)
    if diagnostic_id:
        diagnostic_done = diagnostic_id in prog.get("diagnostics", {})
        st.caption(
            "Course-entry diagnostic: completed and saved."
            if diagnostic_done
            else "Course-entry diagnostic: not completed yet."
        )

    row = st.columns(3)
    with row[0]:
        _stat_block("Questions attempted", prog.get("questions_attempted", 0))
    with row[1]:
        _stat_block("Correct answers", prog.get("correct_answers", 0))
    with row[2]:
        _stat_block("Mistakes", sum(prog.get("mistakes", {}).values()))

    st.markdown("<div style='margin-top:0.6rem;'>", unsafe_allow_html=True)
    if strength:
        badge_class = _STRENGTH_BADGE_CLASS.get(strength, "")
        st.markdown(
            f"<span class='vc-badge {badge_class}'>{strength}</span> "
            f"<span class='vc-muted'>{accuracy:.0f}% accuracy \u2014 prototype logic based on "
            f"your activity data, not an AI-diagnosed assessment</span>",
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            "<span class='vc-muted'>No practice questions attempted yet in this topic.</span>",
            unsafe_allow_html=True,
        )
    st.markdown("</div>", unsafe_allow_html=True)

    if st.button(
        f"Open {course['title']} in Learn",
        key=f"progress_open_course_{course_id}",
        use_container_width=True,
    ):
        st.session_state.current_course = course_id
        st.session_state.current_lesson = None
        st.session_state.lesson_flow = None
        st.session_state.nav = "Browse"
        st.rerun()

    mistakes = logic.common_mistakes_for_course(progress, course_id)
    if mistakes:
        st.markdown("<h4 style='margin-top:1rem;'>Common mistakes</h4>", unsafe_allow_html=True)
        for tag, count in mistakes:
            st.markdown(f"- {tag} ({count})")




def _render_mastery_receipt(progress):
    """Render question-level learning evidence for the selected course."""
    courses = data.all_courses_in_order()
    if not courses:
        return

    labels = [course.get("topic_label", course.get("title", course["id"])) for course in courses]
    selected_label = st.session_state.get("progress_topic_select", labels[0])
    course = next(
        (
            item for item in courses
            if item.get("topic_label", item.get("title", item["id"])) == selected_label
        ),
        courses[0],
    )
    receipt = logic.mastery_receipt_for_course(progress, course["id"])

    st.caption(
        "A skill-by-skill view of evidence from practice questions and course diagnostics. "
        "Results reflect the evidence recorded so far, not a guarantee of long-term mastery."
    )

    if not receipt or not receipt["skills"]:
        st.info("This course does not yet expose question-level skills that can be tracked.")
        return

    counts = receipt["status_counts"]
    columns = st.columns(4)
    with columns[0]:
        _stat_block("Skills tracked", receipt["skills_total"])
    with columns[1]:
        _stat_block("Need review", counts.get("Needs review", 0))
    with columns[2]:
        _stat_block("Developing", counts.get("Developing", 0))
    with columns[3]:
        _stat_block("Promising evidence", counts.get("Promising evidence", 0))

    st.markdown("**Recommended next action**")
    st.write(receipt["next_action"])

    status_order = {
        "Needs review": 0,
        "Developing": 1,
        "Not tested": 2,
        "Promising evidence": 3,
    }
    skills = sorted(
        receipt["skills"],
        key=lambda item: status_order.get(item["status"], 4),
    )
    st.markdown("#### Skill-by-skill evidence")
    for item in skills:
        status = item["status"]
        with st.container(border=True):
            st.markdown(f"**{item['skill']} — {status}**")
            if item["lesson_titles"]:
                st.caption("Course content: " + ", ".join(item["lesson_titles"]))

            if item["practice_performance_percent"] is None:
                st.write("Practice performance: no question-level practice answers recorded.")
            else:
                st.write(
                    f"Practice performance: {item['practice_performance_percent']}% "
                    f"across {item['practice_answers']} answered "
                    f"{'item' if item['practice_answers'] == 1 else 'items'}, with "
                    f"{item['distinct_practice_questions']} distinct "
                    f"{'question ID' if item['distinct_practice_questions'] == 1 else 'question IDs'}."
                )
                latest = item["latest_practice_percent"]
                if latest is not None:
                    st.caption(f"Latest recorded item: {latest}% performance.")
                latest_at = item.get("latest_practice_completed_at")
                if latest_at:
                    st.caption(f"Most recent recorded practice: {latest_at}.")
                else:
                    st.caption(
                        "Attempt dates are unavailable for this evidence, so its recency "
                        "cannot be assessed."
                    )
                st.caption(
                    f"Full-credit answers: {item['full_credit_answers']} of "
                    f"{item['practice_answers']} answered "
                    f"{'item' if item['practice_answers'] == 1 else 'items'}."
                )

            if item["diagnostic_performance_percent"] is not None:
                st.caption(
                    f"Entry diagnostic baseline: {item['diagnostic_performance_percent']}% "
                    f"across {item['diagnostic_items']} "
                    f"{'item' if item['diagnostic_items'] == 1 else 'items'}. A diagnostic is baseline "
                    "evidence, not proof of current mastery."
                )
            if item["diagnostic_flagged"]:
                st.warning(
                    "The entry diagnostic flagged this skill. Current practice evidence "
                    "takes priority once practice has been recorded."
                )
            if item["legacy_error_count"]:
                st.caption(
                    f"Older aggregate error counter: {item['legacy_error_count']} "
                    f"{'error' if item['legacy_error_count'] == 1 else 'errors'}. "
                    "This counter has no item-level timeline."
                )

            st.write("**Next action:** " + item["next_action"])

    st.caption(receipt["evidence_note"])

def _render_lesson_diagnostics(progress):
    courses = data.all_courses_in_order()
    labels = [course["topic_label"] for course in courses]
    if not labels:
        return
    selected_label = st.session_state.get("progress_topic_select", labels[0])
    course = next((item for item in courses if item["topic_label"] == selected_label), courses[0])
    course_id = course["id"]
    prog = progress.get(course_id, {})

    st.caption("Shows the selected topic's entry-diagnostic baseline, flagged skills, and any saved post-lesson practice comparison.")
    diagnostic_records = prog.get("diagnostics", {})
    lesson_assessments = prog.get("lesson_assessments", {})
    if not diagnostic_records:
        st.caption("No lesson diagnostics have been completed for this topic yet.")
    else:
        for lesson_id, result in diagnostic_records.items():
            lesson, _ = data.get_lesson(course_id, lesson_id)
            lesson_title = lesson.get("title", lesson_id) if lesson else lesson_id
            st.markdown(f"**{lesson_title}**")
            st.write(
                f"Baseline: {result.get('score', 0)}/{result.get('total', 5)} "
                f"({result.get('percent', 0)}%) — {result.get('outcome_label', 'Placement unavailable')}"
            )
            weaknesses = [
                item.get("skill_tag")
                for item in result.get("weaknesses", [])
                if item.get("skill_tag")
            ]
            if weaknesses:
                st.write("Skills flagged: " + ", ".join(dict.fromkeys(weaknesses)))
            assessment = lesson_assessments.get(lesson_id)
            if assessment:
                st.write(
                    f"Post-lesson practice: {assessment.get('post_correct', 0)}/"
                    f"{assessment.get('post_total', 0)} "
                    f"({assessment.get('post_practice_percent', 0)}%); descriptive difference "
                    f"{assessment.get('percentage_point_difference', 0):+d} percentage points."
                )
    st.caption("These prototype diagnostics highlight topics to review. They are not a validated measure of ability or mastery.")

def _start_skill_confirmation(action):
    """Open one unused, verified practice question for a provisional skill signal."""
    record = skill_confirmation.select_confirmation_question(
        course_id=action["course_id"],
        skill_id=action["skill_id"],
        exclude_question_ids=action.get("evidence_question_ids", []),
    )
    if record is None:
        st.info(
            "There is no unused, verified practice question for this exact skill "
            "in the current course bank. Vocogni will not repeat an item or use "
            "an unreviewed question as confirmation."
        )
        return False
    st.session_state["skill_confirmation_flow"] = {
        "status": "in_progress",
        "course_id": action["course_id"],
        "skill_id": action["skill_id"],
        "skill": action["skill"],
        "question_record": record,
    }
    return True


def _render_skill_confirmation():
    """Render and persist an independent one-question diagnostic confirmation."""
    flow = st.session_state.get("skill_confirmation_flow")
    if not isinstance(flow, dict):
        return
    with st.container(border=True):
        st.markdown("#### One-question skill confirmation")
        if flow.get("status") == "invalid":
            st.error(flow.get("error_message", "This question can no longer be used for confirmation."))
            if st.button("Close confirmation", key="close_invalid_skill_confirmation"):
                st.session_state.pop("skill_confirmation_flow", None)
                st.rerun()
            return

        record = flow.get("question_record", {})
        question = record.get("question", {}) if isinstance(record, dict) else {}
        st.caption(
            "A different, currently verified question for the same skill. "
            "This is a second evidence point, not proof of mastery."
        )
        if flow.get("status") == "complete":
            result = flow.get("result", {})
            st.markdown(f"**{flow.get('skill', 'Skill')}**")
            st.metric(
                "Confirmation result",
                "Correct" if result.get("correct") else "Not yet correct",
                "1 distinct verified question",
            )
            if not result.get("correct"):
                st.write(f"Expected answer: {result.get('expected_answer')}")
            st.write(result.get("explanation", "Review the explanation in the lesson."))
            if not flow.get("save_confirmed") and not state.has_pending_persistence():
                flow["save_confirmed"] = True
            if flow.get("save_confirmed"):
                st.success("Your confirmation answer is saved.")
            else:
                st.warning(
                    "This result is still in the current session and has not yet "
                    "been confirmed as saved."
                )
                if st.button(
                    "Retry saving confirmation",
                    key=f"retry_skill_confirmation_{record.get('question_id', 'item')}",
                ):
                    if state.flush_persistent_save():
                        flow["save_confirmed"] = True
                        st.rerun()
            if st.button(
                "Close confirmation",
                key=f"close_skill_confirmation_{record.get('question_id', 'item')}",
            ):
                st.session_state.pop("skill_confirmation_flow", None)
                st.rerun()
            return

        st.markdown(f"**{question.get('prompt', 'Question unavailable')}**")
        with st.form(
            f"skill_confirmation_form_{question.get('id', 'item')}",
            clear_on_submit=False,
        ):
            if question.get("type") == "mc":
                answer = st.radio(
                    "Choose one answer",
                    question.get("options", []),
                    index=None,
                    key=f"skill_confirmation_answer_{question.get('id')}",
                )
            elif question.get("type") == "numeric":
                answer = st.text_input(
                    question.get("input_hint", "Enter your answer"),
                    key=f"skill_confirmation_answer_{question.get('id')}",
                )
            else:
                st.error("This confirmation question uses an unsupported response type.")
                return
            submitted = st.form_submit_button(
                "Submit confirmation", type="primary", use_container_width=True
            )
        if st.button(
            "Cancel confirmation",
            key=f"cancel_skill_confirmation_{question.get('id', 'item')}",
        ):
            st.session_state.pop("skill_confirmation_flow", None)
            st.rerun()
        if not submitted:
            return
        if answer is None or (isinstance(answer, str) and not answer.strip()):
            st.warning("Enter an answer before submitting.")
            return
        try:
            result = skill_confirmation.record_confirmation(
                st.session_state.progress, record, answer
            )
        except (TypeError, ValueError) as exc:
            flow["status"] = "invalid"
            flow["error_message"] = f"This confirmation could not be recorded: {exc}"
            st.rerun()
            return
        state.mark_persistent_dirty()
        saved = state.flush_persistent_save()
        flow.update({"status": "complete", "result": result, "save_confirmed": saved})
        st.rerun()


def _render_recommendations(progress):
    settings = st.session_state.get("settings", {})
    if not learner_choices.choice_enabled(
        settings, "personalized_progress_recommendations"
    ):
        st.info(
            "Personalized Progress recommendations are off. Your ordinary course "
            "progress and feedback still work. You can enable this panel later in "
            "Settings → Privacy & safety."
        )
        st.caption(
            "This choice controls the Progress page's Learning Intelligence "
            "recommendations, skill trajectories, and intervention timeline. It "
            "does not disable core account saving, diagnostics, or every use of "
            "learning results elsewhere in Vocogni."
        )
        return

    st.caption("Turns saved activity into suggested next actions, so you know what to practice next.")
    recs = logic.generate_recommendations(progress)
    if recs:
        chips = "".join(f"<span class='vc-recommend-chip'>{r}</span>" for r in recs)
        st.markdown(f"<div>{chips}</div>", unsafe_allow_html=True)
    else:
        st.markdown(
            "<span class='vc-muted'>No broad course recommendation yet. "
            "Complete a diagnostic or practice set to build useful evidence.</span>",
            unsafe_allow_html=True,
        )

    st.markdown("#### Learning Intelligence")
    plan = adaptive_learning.build_learning_plan(progress, limit=3)
    st.caption(
        "Offline skill-gap recommendations use verified practice first, then mapped "
        "baseline diagnostic evidence and separately recorded confirmation checks "
        "when practice is not yet available. No LLM or network request is used."
    )
    _render_skill_confirmation()
    st.markdown("#### Skill trajectory")
    trajectory = adaptive_learning.build_skill_trajectories(progress, limit=5)
    st.caption(
        "For registered math skills, compares the latest three recorded answers "
        "with the three immediately before them. Six answers are required before "
        "Vocogni reports a direction of change."
    )
    counts = trajectory["trend_counts"]
    trend_columns = st.columns(4)
    for column, label in zip(
        trend_columns,
        ("Improving", "Needs attention", "Steady", "Building evidence"),
    ):
        with column:
            _stat_block(label, counts.get(label, 0))

    if not trajectory["skills"]:
        st.info("No registered skill-level practice evidence is available yet. Complete a verified practice set to start a trajectory.")
    else:
        for item in trajectory["skills"]:
            with st.container(border=True):
                st.markdown(f"**{item['skill']} · {item['trend']}**")
                previous = item["previous_window_accuracy_percent"]
                recent = item["recent_window_accuracy_percent"]
                if previous is None:
                    remaining = max(0, 6 - item["attempts"])
                    st.caption(
                        f"{item['attempts']} recorded answers so far. "
                        f"{remaining} more needed before a trend can be shown."
                    )
                    st.write(f"Latest three-answer window: {recent}%")
                else:
                    change = item["change_percentage_points"]
                    st.write(
                        f"Previous three answers: {previous}% → "
                        f"Latest three answers: {recent}% "
                        f"({change:+d} percentage points)."
                    )
                st.caption(
                    f"{item['attempts']} recorded answers · "
                    f"{item['overall_accuracy_percent']}% overall performance"
                )
    st.caption(trajectory["evidence_note"])

    st.markdown("#### Teaching support and follow-up")
    support_report = intervention_tracking.build_intervention_report(progress, limit=8)
    st.caption(
        "Records when a teaching support is shown in the lesson flow. For each "
        "support, the follow-up shows up to the next three verified answers for that skill. "
        "These observations are descriptive and do not prove that a support caused improvement."
    )
    if not support_report["events"]:
        st.info("No teaching-support exposures have been recorded yet.")
    else:
        for event in support_report["events"]:
            with st.container(border=True):
                st.markdown(f"**{event['intervention_label']} — {event['skill'] or 'Lesson support'}**")
                st.caption(
                    f"{event['course_title']} · {event['lesson_title']} · "
                    f"{event['occurred_at'][:16].replace('T', ' ')}"
                )
                if event["follow_up_answer_count"]:
                    st.write(
                        f"Next verified answers: {event['follow_up_accuracy_percent']}% "
                        f"across {event['follow_up_answer_count']} item(s)."
                    )
                    if event["follow_up_answer_count"] < 3:
                        st.caption("Early follow-up only; three later answers are needed for the full descriptive window.")
                else:
                    st.caption("No later verified practice answers have been recorded for this skill.")
    st.caption(support_report["evidence_note"])

    st.markdown("#### Intervention timeline")
    timeline = adaptive_learning.build_intervention_timeline(progress, limit=10)
    st.caption(
        "A per-skill history connecting diagnostic starting points with later "
        "lesson pathways, Revision Sprints, and verified Coach practice."
    )
    timeline_columns = st.columns(3)
    with timeline_columns[0]:
        _stat_block("Skills tracked", timeline["skills_tracked"])
    with timeline_columns[1]:
        _stat_block("Recorded events", timeline["events_total"])
    with timeline_columns[2]:
        _stat_block("Comparable events", timeline["comparable_events"])

    if not timeline["events"]:
        st.info(
            "The timeline will appear after a mapped diagnostic and verified "
            "question-level practice have been saved."
        )
    else:
        for event in timeline["events"]:
            with st.container(border=True):
                title = html.escape(event["skill"])
                label = html.escape(event["intervention_label"])
                st.markdown(f"**{title}**")
                st.caption(
                    f"{label} · {html.escape(event['course_title'])} · "
                    f"{html.escape(event['lesson_title'])} · "
                    f"{event['completed_at'][:16].replace('T', ' ')}"
                )
                st.metric(
                    "Recorded performance",
                    f"{event['accuracy_percent']}%",
                    f"{event['correct_answers']}/{event['total_items']} answers",
                )
                comparison = event.get("comparison")
                if comparison:
                    st.write(
                        f"{comparison['direction']}: "
                        f"{comparison['change_percentage_points']:+d} percentage points "
                        f"compared with {comparison['previous_label']} "
                        f"({comparison['previous_accuracy_percent']}% across "
                        f"{comparison['previous_items']} answers)."
                    )
                elif event["total_items"] < 2:
                    st.caption(
                        "Limited sample: at least two answers per event are "
                        "required before comparing performance."
                    )
                else:
                    st.caption("Starting comparable evidence for this skill.")
    st.caption(timeline["evidence_note"])

    if not plan["actions"]:
        st.info(
            "No mapped diagnostic or practice evidence currently identifies a specific "
            "skill to review. Complete a course starting check or verified practice set."
        )
    else:
        for index, action in enumerate(plan["actions"], start=1):
            with st.container(border=True):
                st.markdown(f"**{index}. {action['skill']}**")
                st.caption(
                    f"{action['course_title']} · {action['lesson_title']} · "
                    f"{action['attempts']} {action['evidence_source']} answers"
                )
                st.write(action["reason"])
                st.write("**Recommended action:** " + action["action"])
                if action.get("confirmation_required"):
                    st.caption(
                        "Preliminary diagnostic signal: confirm it with another "
                        "distinct question before treating it as a persistent gap."
                    )
                    if action.get("confirmation_items"):
                        st.caption(
                            f"{action['confirmation_items']} separate confirmation "
                            "question(s) already recorded for this skill."
                        )
                    if st.button(
                        "Check with a different question",
                        key=f"confirm_skill_{action['course_id']}_{action['skill_id']}_{index}",
                        type="primary",
                        use_container_width=True,
                    ):
                        if _start_skill_confirmation(action):
                            st.rerun()
                elif action.get("confirmation_items"):
                    st.caption(
                        f"Includes {action['confirmation_items']} separate, verified "
                        "confirmation question(s). This remains a small sample, not proof of mastery."
                    )
                if action["is_prerequisite_review"]:
                    source_label = (
                        "practice evidence" if action["evidence_source"] == "practice"
                        else "multiple diagnostic items"
                    )
                    st.caption(
                        f"Prerequisite review signal: {source_label} are "
                        "below the review threshold."
                    )
                elif action.get("is_prerequisite_check"):
                    st.caption("Prerequisite check: evidence has not been collected yet.")
                if action["accuracy_percent"] is not None:
                    evidence_label = "Diagnostic starting-check result" if action["evidence_source"] == "diagnostic" else "Recorded practice performance"
                    st.caption(f"{evidence_label}: {action['accuracy_percent']}%")
                if action.get("common_error"):
                    st.caption(f"Most common recorded error: {action['common_error']}")
                if st.button(
                    "Open recommended lesson",
                    key=f"learning_intelligence_open_{action['course_id']}_{action['lesson_id']}_{index}",
                    use_container_width=True,
                    type="primary" if index == 1 else "secondary",
                ):
                    st.session_state.current_course = action["course_id"]
                    st.session_state.current_lesson = action["lesson_id"]
                    st.session_state.lesson_flow = state.new_lesson_flow(
                        action["course_id"], action["lesson_id"]
                    )
                    st.session_state.nav = "Browse"
                    st.rerun()
    st.caption(plan["evidence_note"])


def _render_ai_summary(profile, progress):
    st.markdown(
        "<span class='vc-muted'>A locally generated, rule-based learning summary. "
        "It uses saved learning preferences and activity; it does not use an AI model, "
        "an external provider, or a network request. The summary refreshes when its learning data or preferences change.</span>",
        unsafe_allow_html=True,
    )

    settings = st.session_state.get("settings", {})
    preferences = settings.get("ai_preferences", {}) if isinstance(settings, dict) else {}
    if not isinstance(preferences, dict):
        preferences = {}

    current_signature = logic.progress_summary_signature(
        profile,
        progress,
        preferences=preferences,
    )
    has_summary = bool(st.session_state.get("ai_summary_text"))
    previous_signature = st.session_state.get("ai_summary_signature")
    manual_refresh = st.button(
        "Generate learning summary" if not has_summary else "Refresh learning summary",
        type="primary",
        key="generate_learning_summary",
    )
    automatic_refresh = has_summary and previous_signature != current_signature

    if manual_refresh or automatic_refresh:
        st.session_state.ai_summary_text = logic.generate_progress_summary(
            profile,
            progress,
            preferences=preferences,
        )
        st.session_state.ai_summary_signature = current_signature
        if automatic_refresh and not manual_refresh:
            st.caption("Summary automatically updated to match your current preferences and saved learning data.")

    summary = st.session_state.get("ai_summary_text")
    if summary:
        # Summary content can include learner-entered course labels; escape before HTML rendering.
        st.markdown(f"<div class='vc-summary-box'>{html.escape(summary)}</div>", unsafe_allow_html=True)