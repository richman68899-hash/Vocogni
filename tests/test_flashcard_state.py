"""State integration tests for the additive flashcard learner library."""
import unittest

import state
import flashcards


class FlashcardStateTests(unittest.TestCase):
    def test_default_persistent_snapshot_contains_empty_flashcard_library(self):
        snapshot = state._build_default_persistent_state()
        self.assertEqual(snapshot["flashcard_library"], flashcards.empty_library())

    def test_library_normalization_does_not_mutate_input(self):
        raw = {
            "schema_version": 1,
            "decks": [{"deck_id": "d", "title": "Test"}],
            "cards": {
                "c": {"card_id": "c", "deck_id": "d", "front": "Q", "back": "A"}
            },
        }
        before = repr(raw)
        normalized = flashcards.normalize_library(raw)
        self.assertEqual(repr(raw), before)
        self.assertIn("c", normalized["cards"])


if __name__ == "__main__":
    unittest.main()
