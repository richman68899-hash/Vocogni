"""Deterministic per-card review selection helpers."""
from __future__ import annotations

from datetime import datetime, timezone
from typing import Any

import flashcards


def get_due_cards(library: dict[str, Any], activity: str = "recall", now: datetime | None = None) -> list[dict[str, Any]]:
    if activity not in {"recall", "mcq"}:
        raise ValueError("activity must be recall or mcq")
    return flashcards.due_cards(library, activity, now)


def build_session(library: dict[str, Any], *, deck_id: str | None = None, activity: str = "recall", limit: int = 20, now: datetime | None = None) -> list[dict[str, Any]]:
    """Return due cards first, bounded by a learner-selected session size."""
    limit = max(1, min(100, int(limit)))
    candidates = get_due_cards(library, activity, now)
    if deck_id:
        candidates = [card for card in candidates if card["deck_id"] == deck_id]
    if activity == "mcq":
        candidates = [card for card in candidates if card.get("question_variants")]
    return candidates[:limit]


def explain_selection(card: dict[str, Any], library: dict[str, Any], activity: str) -> str:
    state = library["review_state"].get(card["card_id"], {}).get(activity, {})
    if not state.get("last_reviewed_at"):
        return "New card: no review history yet."
    due = state.get("due_at")
    if due:
        return "Selected by the review schedule; its next review is due."
    return "Selected for practice."
