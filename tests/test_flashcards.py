"""Unit tests for private flashcard content and review scheduling."""
import unittest
from datetime import datetime, timedelta, timezone

import flashcards
import flashcard_scheduler


class FlashcardDomainTests(unittest.TestCase):
    def setUp(self):
        self.library = flashcards.empty_library()
        self.deck_id = flashcards.create_deck(self.library, "Algebra")

    def test_create_card_with_panels_and_mcq(self):
        card_id = flashcards.create_card(
            self.library, self.deck_id, "What is 2x = 8?", "x = 4",
            panels=[{"type": "explanation", "title": "Why", "content": "Divide both sides by 2."}],
            variant={"prompt": "Solve 2x = 8", "options": ["2", "4", "8"], "answer": "4"},
        )
        card = self.library["cards"][card_id]
        self.assertEqual(card["panels"][0]["type"], "explanation")
        self.assertEqual(self.library["decks"][0]["card_ids"], [card_id])
        self.assertEqual(card["question_variants"][0]["answer"], "4")

    def test_rejects_invalid_deck_and_mcq(self):
        with self.assertRaises(ValueError):
            flashcards.create_card(self.library, "missing", "Q", "A")
        card_id = flashcards.create_card(self.library, self.deck_id, "Q", "A")
        card = self.library["cards"][card_id]
        with self.assertRaises(ValueError):
            flashcards.add_mcq_variant(card, "Q?", ["A", "A"], "A")

    def test_card_update_increments_version(self):
        card_id = flashcards.create_card(self.library, self.deck_id, "Old", "Answer")
        flashcards.update_card(self.library, card_id, front="New", back="Answer 2")
        self.assertEqual(self.library["cards"][card_id]["card_version"], 2)
        self.assertEqual(self.library["cards"][card_id]["front"], "New")

    def test_mcq_attempt_is_not_written_to_course_mastery(self):
        card_id = flashcards.create_card(
            self.library, self.deck_id, "Q", "A",
            variant={"prompt": "Q?", "options": ["A", "B"], "answer": "A"},
        )
        flashcards.record_event(self.library, card_id, "mcq", True)
        self.assertEqual(len(self.library["review_events"]), 1)
        self.assertNotIn("progress", self.library)

    def test_recall_rating_creates_activity_specific_due_date(self):
        card_id = flashcards.create_card(self.library, self.deck_id, "Q", "A")
        flashcards.record_event(self.library, card_id, "recall", None, rating="good")
        due_at = self.library["review_state"][card_id]["recall"]["due_at"]
        self.assertGreater(datetime.fromisoformat(due_at), datetime.now(timezone.utc) - timedelta(seconds=5))
        self.assertIsNone(self.library["review_state"][card_id]["mcq"]["due_at"])

    def test_scheduler_filters_by_deck_and_limits_session(self):
        first = flashcards.create_card(self.library, self.deck_id, "Q1", "A1")
        flashcards.create_card(self.library, self.deck_id, "Q2", "A2")
        other_deck = flashcards.create_deck(self.library, "Geometry")
        flashcards.create_card(self.library, other_deck, "Q3", "A3")
        session = flashcard_scheduler.build_session(self.library, deck_id=self.deck_id, limit=1)
        self.assertEqual(len(session), 1)
        self.assertEqual(session[0]["card_id"], first)

    def test_mcq_session_excludes_cards_without_question_variants(self):
        flashcards.create_card(self.library, self.deck_id, "Recall only", "Answer")
        flashcards.create_card(
            self.library, self.deck_id, "Has quiz", "Answer",
            variant={"prompt": "Pick", "options": ["A", "B"], "answer": "A"},
        )
        session = flashcard_scheduler.build_session(self.library, activity="mcq")
        self.assertEqual(len(session), 1)
        self.assertEqual(session[0]["front"], "Has quiz")

    def test_normalization_drops_orphaned_and_malformed_records(self):
        raw = {
            "decks": [{"deck_id": "d", "title": "Deck"}],
            "cards": {
                "good": {"card_id": "good", "deck_id": "d", "front": "Q", "back": "A"},
                "orphan": {"card_id": "orphan", "deck_id": "missing", "front": "Q", "back": "A"},
            },
            "review_events": [{"card_id": "orphan"}],
        }
        normalized = flashcards.normalize_library(raw)
        self.assertEqual(set(normalized["cards"]), {"good"})
        self.assertEqual(normalized["review_events"], [])

    def test_delete_removes_card_schedule_and_events(self):
        card_id = flashcards.create_card(self.library, self.deck_id, "Q", "A")
        flashcards.record_event(self.library, card_id, "recall", None, rating="good")
        flashcards.delete_card(self.library, card_id)
        self.assertNotIn(card_id, self.library["cards"])
        self.assertNotIn(card_id, self.library["review_state"])
        self.assertFalse(self.library["review_events"])
        self.assertNotIn(card_id, self.library["decks"][0]["card_ids"])


if __name__ == "__main__":
    unittest.main()
