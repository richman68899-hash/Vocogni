"""Regression tests for refreshing Vocogni without losing lesson drafts."""

import unittest
from unittest.mock import patch

import state


class FakeSessionState(dict):
    def __getattr__(self, name):
        try:
            return self[name]
        except KeyError as exc:
            raise AttributeError(name) from exc

    def __setattr__(self, name, value):
        self[name] = value


class ActiveLessonResumeTests(unittest.TestCase):
    def test_draft_callback_saves_unsubmitted_answer_inside_course_progress(self):
        session = FakeSessionState({
            "progress": {"math": state._default_course_progress()},
            "answer_widget": "My unfinished working",
            "_persistent_state_loaded": False,
        })

        with patch.object(state.st, "session_state", session):
            state.save_lesson_input_draft(
                "math", "fractions", "question-1:2", "answer_widget", "text"
            )

        draft = state.get_lesson_input_draft(
            session["progress"], "math", "fractions", "question-1:2"
        )
        self.assertEqual(draft["value"], "My unfinished working")
        self.assertEqual(draft["input_type"], "text")
        self.assertTrue(session["_persistent_dirty"])

    def test_refresh_restores_last_lesson_and_reopens_question_with_saved_draft(self):
        course_progress = state._default_course_progress()
        course_progress["active_lesson_id"] = "fractions-lesson"
        course_progress["lesson_drafts"] = {
            "fractions-lesson": {
                "question-1:2": {
                    "value": "Saved working",
                    "input_type": "text",
                    "updated_at": "2026-12-10T10:00:00+00:00",
                }
            }
        }
        session = FakeSessionState({
            "progress": {"math": course_progress},
            "current_course": None,
            "current_lesson": None,
            "_persistent_state_loaded": False,
        })
        lesson = {
            "id": "fractions-lesson",
            "questions": [{"id": "question-1", "type": "open_ended"}],
        }

        with (
            patch.object(state.st, "session_state", session),
            patch.object(state.data, "get_course", return_value={"id": "math"}),
            patch.object(state.data, "get_lesson", return_value=(lesson, None)),
            patch("logic.course_diagnostic_lesson_id", return_value=None),
        ):
            restored = state.restore_active_lesson_session()

        self.assertTrue(restored)
        self.assertEqual(session["nav"], "Browse")
        self.assertEqual(session["current_course"], "math")
        self.assertEqual(session["current_lesson"], "fractions-lesson")
        self.assertEqual(session["lesson_flow"]["view"], "practice")
        self.assertEqual(session["lesson_flow"]["stage"], "question")
        self.assertEqual(session["lesson_flow"]["q_index"], 0)
        self.assertEqual(session["lesson_flow"]["attempt_number"], 2)

    def test_opening_another_lesson_keeps_only_one_resume_pointer(self):
        first = state._default_course_progress()
        first["active_lesson_id"] = "old-lesson"
        second = state._default_course_progress()
        session = FakeSessionState({
            "progress": {"math": first, "science": second},
            "_persistent_state_loaded": False,
        })

        with patch.object(state.st, "session_state", session):
            state.new_lesson_flow("science", "new-lesson")

        self.assertIsNone(session["progress"]["math"]["active_lesson_id"])
        self.assertEqual(session["progress"]["science"]["active_lesson_id"], "new-lesson")

    def test_leaving_a_lesson_clears_only_the_matching_resume_pointer(self):
        course_progress = state._default_course_progress()
        course_progress["active_lesson_id"] = "lesson-a"
        session = FakeSessionState({
            "progress": {"math": course_progress},
            "_persistent_state_loaded": False,
        })

        with patch.object(state.st, "session_state", session):
            result = state.clear_active_lesson_resume("math", "lesson-b")
            self.assertTrue(result)
            self.assertEqual(session["progress"]["math"]["active_lesson_id"], "lesson-a")

            result = state.clear_active_lesson_resume("math", "lesson-a")

        self.assertTrue(result)
        self.assertIsNone(session["progress"]["math"]["active_lesson_id"])


if __name__ == "__main__":
    unittest.main()
