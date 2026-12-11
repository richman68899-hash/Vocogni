"""Framework-independent flashcard domain logic for Vocogni.

Learner-created cards and their question variants are private study material.
Their results are deliberately not written into verified course-question
evidence or official mastery records.
"""
from __future__ import annotations

from copy import deepcopy
from datetime import datetime, timedelta, timezone
from typing import Any
from uuid import uuid4

SCHEMA_VERSION = 1
MAX_DECKS = 200
MAX_CARDS = 5000
MAX_PANELS_PER_CARD = 12
MAX_EVENTS = 2000
MAX_TEXT = 12000
PANEL_TYPES = {
    "explanation", "worked_example", "hint", "visual",
    "common_mistake", "related_concept",
}
RATINGS = {"again", "hard", "good", "easy"}


def _safe_int(value: Any, default: int = 0, minimum: int = 0, maximum: int = 1000000) -> int:
    try:
        parsed = int(value)
    except (TypeError, ValueError, OverflowError):
        return default
    return max(minimum, min(maximum, parsed))


def _now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def empty_library() -> dict[str, Any]:
    return {
        "schema_version": SCHEMA_VERSION,
        "decks": [],
        "cards": {},
        "review_state": {},
        "review_events": [],
    }


def normalize_library(raw: Any) -> dict[str, Any]:
    """Return a bounded, backward-compatible library without trusting input."""
    if not isinstance(raw, dict):
        return empty_library()
    decks = []
    seen_decks = set()
    for item in raw.get("decks", []) if isinstance(raw.get("decks"), list) else []:
        if not isinstance(item, dict):
            continue
        deck_id = item.get("deck_id")
        title = item.get("title")
        if not isinstance(deck_id, str) or not deck_id or deck_id in seen_decks:
            continue
        if not isinstance(title, str) or not title.strip() or len(title) > 120:
            continue
        seen_decks.add(deck_id)
        decks.append({
            "deck_id": deck_id,
            "title": title.strip(),
            "subject_id": str(item.get("subject_id") or "mathematics")[:80],
            "course_id": str(item.get("course_id") or "")[:120] or None,
            "created_at": str(item.get("created_at") or _now_iso()),
            "updated_at": str(item.get("updated_at") or _now_iso()),
        })
        if len(decks) >= MAX_DECKS:
            break

    raw_cards = raw.get("cards") if isinstance(raw.get("cards"), dict) else {}
    cards = {}
    for card_id, item in list(raw_cards.items())[:MAX_CARDS]:
        if not isinstance(card_id, str) or not isinstance(item, dict):
            continue
        if card_id != item.get("card_id") or item.get("deck_id") not in seen_decks:
            continue
        front, back = item.get("front"), item.get("back")
        if not isinstance(front, str) or not isinstance(back, str):
            continue
        panels = []
        for panel in item.get("panels", []) if isinstance(item.get("panels"), list) else []:
            if not isinstance(panel, dict) or panel.get("type") not in PANEL_TYPES:
                continue
            title, content = panel.get("title"), panel.get("content")
            if not isinstance(title, str) or not isinstance(content, str):
                continue
            panels.append({
                "panel_id": str(panel.get("panel_id") or uuid4().hex),
                "type": panel["type"],
                "title": title[:100],
                "content": content[:MAX_TEXT],
            })
            if len(panels) >= MAX_PANELS_PER_CARD:
                break
        variants = []
        for variant in item.get("question_variants", []) if isinstance(item.get("question_variants"), list) else []:
            if not isinstance(variant, dict) or variant.get("type") != "mc":
                continue
            options = variant.get("options")
            answer = variant.get("answer")
            prompt = variant.get("prompt")
            if (isinstance(options, list) and 2 <= len(options) <= 6
                    and all(isinstance(x, str) and x.strip() for x in options)
                    and isinstance(answer, str) and answer in options
                    and isinstance(prompt, str) and prompt.strip()):
                variants.append({
                    "variant_id": str(variant.get("variant_id") or uuid4().hex),
                    "type": "mc",
                    "prompt": prompt[:1000],
                    "options": [x[:300] for x in options],
                    "answer": answer[:300],
                    "explanation": str(variant.get("explanation") or "")[:MAX_TEXT],
                })
        cards[card_id] = {
            "card_id": card_id,
            "card_version": _safe_int(item.get("card_version", 1), 1, 1, 1000000),
            "deck_id": item["deck_id"],
            "skill_id": str(item.get("skill_id") or "")[:160] or None,
            "front": front[:MAX_TEXT],
            "back": back[:MAX_TEXT],
            "panels": panels,
            "question_variants": variants,
            "tags": [str(x)[:60] for x in item.get("tags", [])[:20]] if isinstance(item.get("tags"), list) else [],
            "created_at": str(item.get("created_at") or _now_iso()),
            "updated_at": str(item.get("updated_at") or _now_iso()),
        }

    valid_card_ids = set(cards)
    for deck in decks:
        deck["card_ids"] = [cid for cid, card in cards.items() if card["deck_id"] == deck["deck_id"]]

    review_state = {}
    raw_states = raw.get("review_state") if isinstance(raw.get("review_state"), dict) else {}
    for card_id, state in raw_states.items():
        if card_id not in valid_card_ids or not isinstance(state, dict):
            continue
        recall = state.get("recall") if isinstance(state.get("recall"), dict) else {}
        mcq = state.get("mcq") if isinstance(state.get("mcq"), dict) else {}
        review_state[card_id] = {
            "recall": {
                "due_at": recall.get("due_at"),
                "last_reviewed_at": recall.get("last_reviewed_at"),
                "interval_days": _safe_int(recall.get("interval_days", 0), 0, 0, 3650),
                "repetitions": _safe_int(recall.get("repetitions", 0)),
                "lapses": _safe_int(recall.get("lapses", 0)),
                "last_rating": recall.get("last_rating"),
            },
            "mcq": {
                "due_at": mcq.get("due_at"),
                "attempts": _safe_int(mcq.get("attempts", 0)),
                "correct": _safe_int(mcq.get("correct", 0)),
                "incorrect": _safe_int(mcq.get("incorrect", 0)),
            },
        }
    events = raw.get("review_events") if isinstance(raw.get("review_events"), list) else []
    safe_events = [
        deepcopy(event) for event in events[-MAX_EVENTS:]
        if isinstance(event, dict) and event.get("card_id") in valid_card_ids
    ]
    return {
        "schema_version": SCHEMA_VERSION,
        "decks": decks,
        "cards": cards,
        "review_state": review_state,
        "review_events": safe_events,
    }


def create_deck(library: dict, title: str, subject_id: str = "mathematics", course_id: str | None = None) -> str:
    title = str(title or "").strip()
    if not title or len(title) > 120:
        raise ValueError("Deck title must contain 1–120 characters.")
    if len(library["decks"]) >= MAX_DECKS:
        raise ValueError("The deck limit has been reached.")
    deck_id = "deck_" + uuid4().hex
    library["decks"].append({
        "deck_id": deck_id, "title": title, "subject_id": str(subject_id)[:80],
        "course_id": course_id, "card_ids": [], "created_at": _now_iso(), "updated_at": _now_iso(),
    })
    return deck_id


def create_card(library: dict, deck_id: str, front: str, back: str, *, panels=None, skill_id=None, variant=None) -> str:
    if not any(deck["deck_id"] == deck_id for deck in library["decks"]):
        raise ValueError("Choose a valid deck.")
    if len(library["cards"]) >= MAX_CARDS:
        raise ValueError("The card limit has been reached.")
    front, back = str(front or "").strip(), str(back or "").strip()
    if not front or not back or len(front) > MAX_TEXT or len(back) > MAX_TEXT:
        raise ValueError("Front and answer are required and must be at most 12,000 characters.")
    panels = panels or []
    if not isinstance(panels, list) or len(panels) > MAX_PANELS_PER_CARD:
        raise ValueError("A card can have at most 12 supporting panels.")
    card_id = "card_" + uuid4().hex
    card = {
        "card_id": card_id, "card_version": 1, "deck_id": deck_id,
        "skill_id": str(skill_id or "")[:160] or None,
        "front": front, "back": back, "panels": [], "question_variants": [],
        "tags": [], "created_at": _now_iso(), "updated_at": _now_iso(),
    }
    for panel in panels:
        add_panel(card, panel.get("type"), panel.get("title"), panel.get("content"))
    if variant:
        add_mcq_variant(card, **variant)
    library["cards"][card_id] = card
    deck = next(item for item in library["decks"] if item["deck_id"] == deck_id)
    deck.setdefault("card_ids", []).append(card_id)
    deck["updated_at"] = _now_iso()
    return card_id


def add_panel(card: dict, panel_type: str, title: str, content: str) -> str:
    if panel_type not in PANEL_TYPES:
        raise ValueError("Unsupported panel type.")
    title, content = str(title or "").strip(), str(content or "").strip()
    if not title or not content or len(title) > 100 or len(content) > MAX_TEXT:
        raise ValueError("Panel title and content are required and must be within limits.")
    if len(card["panels"]) >= MAX_PANELS_PER_CARD:
        raise ValueError("A card can have at most 12 supporting panels.")
    panel_id = "panel_" + uuid4().hex
    card["panels"].append({"panel_id": panel_id, "type": panel_type, "title": title, "content": content})
    return panel_id


def add_mcq_variant(card: dict, prompt: str, options: list[str], answer: str, explanation: str = "") -> str:
    prompt = str(prompt or "").strip()
    options = [str(x).strip() for x in options]
    if not prompt or len(prompt) > 1000 or not 2 <= len(options) <= 6:
        raise ValueError("MCQs need a prompt and 2–6 options.")
    if any(not x or len(x) > 300 for x in options) or len({x.casefold() for x in options}) != len(options):
        raise ValueError("Options must be non-empty, unique, and at most 300 characters.")
    if answer not in options:
        raise ValueError("The correct answer must match one of the options.")
    variant_id = "variant_" + uuid4().hex
    card["question_variants"].append({
        "variant_id": variant_id, "type": "mc", "prompt": prompt,
        "options": options, "answer": answer, "explanation": str(explanation or "")[:MAX_TEXT],
    })
    return variant_id


def update_card(library: dict, card_id: str, *, front: str, back: str, panels: list | None = None) -> None:
    card = library["cards"].get(card_id)
    if not card:
        raise ValueError("Card not found.")
    front, back = str(front or "").strip(), str(back or "").strip()
    if not front or not back or len(front) > MAX_TEXT or len(back) > MAX_TEXT:
        raise ValueError("Front and answer are required and must be at most 12,000 characters.")
    if panels is not None and len(panels) > MAX_PANELS_PER_CARD:
        raise ValueError("A card can have at most 12 supporting panels.")
    card["front"], card["back"] = front, back
    if panels is not None:
        card["panels"] = []
        for panel in panels:
            add_panel(card, panel.get("type"), panel.get("title"), panel.get("content"))
    card["card_version"] += 1
    card["updated_at"] = _now_iso()
    # A content change invalidates the previous due schedule; historical
    # events remain available with their original card_version.
    library["review_state"].pop(card_id, None)


def delete_card(library: dict, card_id: str) -> None:
    card = library["cards"].pop(card_id, None)
    if not card:
        return
    library["review_state"].pop(card_id, None)
    library["review_events"] = [event for event in library["review_events"] if event.get("card_id") != card_id]
    for deck in library["decks"]:
        if deck["deck_id"] == card["deck_id"]:
            deck["card_ids"] = [item for item in deck.get("card_ids", []) if item != card_id]


def record_event(library: dict, card_id: str, activity: str, correct: bool | None, *, rating: str | None = None) -> None:
    card = library["cards"].get(card_id)
    if not card or activity not in {"recall", "mcq"}:
        raise ValueError("Invalid card or activity.")
    if rating is not None and rating not in RATINGS:
        raise ValueError("Invalid recall rating.")
    event = {
        "event_id": "event_" + uuid4().hex,
        "card_id": card_id,
        "card_version": card["card_version"],
        "activity": activity,
        "correct": correct if activity == "mcq" else None,
        "rating": rating if activity == "recall" else None,
        "completed_at": _now_iso(),
    }
    library["review_events"].append(event)
    library["review_events"] = library["review_events"][-MAX_EVENTS:]
    state = library["review_state"].setdefault(card_id, {
        "recall": {"due_at": None, "last_reviewed_at": None, "interval_days": 0, "repetitions": 0, "lapses": 0, "last_rating": None},
        "mcq": {"due_at": None, "attempts": 0, "correct": 0, "incorrect": 0},
    })
    now = datetime.now(timezone.utc)
    if activity == "recall":
        recall = state["recall"]
        old = max(0, int(recall.get("interval_days", 0)))
        intervals = {"again": 0, "hard": max(1, round(max(old, 1) * 1.2)), "good": 1 if old == 0 else max(2, round(old * 2)), "easy": 3 if old == 0 else max(4, round(old * 2.8))}
        days = intervals[rating]
        recall.update({
            "due_at": (now + timedelta(minutes=10) if rating == "again" else now + timedelta(days=days)).isoformat(),
            "last_reviewed_at": now.isoformat(),
            "interval_days": days,
            "repetitions": 0 if rating == "again" else recall["repetitions"] + 1,
            "lapses": recall["lapses"] + int(rating == "again"),
            "last_rating": rating,
        })
    else:
        mcq = state["mcq"]
        mcq["attempts"] += 1
        mcq["correct" if correct else "incorrect"] += 1
        mcq["due_at"] = (now + timedelta(days=3 if correct else 1)).isoformat()


def due_cards(library: dict, activity: str = "recall", now: datetime | None = None) -> list[dict]:
    now = now or datetime.now(timezone.utc)
    due = []
    for card in library["cards"].values():
        state = library["review_state"].get(card["card_id"], {})
        activity_state = state.get(activity, {}) if isinstance(state, dict) else {}
        due_at = activity_state.get("due_at")
        try:
            is_due = not due_at or datetime.fromisoformat(due_at) <= now
        except (TypeError, ValueError):
            is_due = True
        if is_due:
            due.append(card)
    return sorted(due, key=lambda card: (
        library["review_state"].get(card["card_id"], {}).get(activity, {}).get("due_at") or "",
        card["created_at"],
    ))


def analytics(library: dict) -> dict[str, int]:
    events = library["review_events"]
    recall = [e for e in events if e.get("activity") == "recall"]
    mcq = [e for e in events if e.get("activity") == "mcq"]
    return {
        "cards": len(library["cards"]),
        "decks": len(library["decks"]),
        "reviews": len(events),
        "recall_reviews": len(recall),
        "mcq_attempts": len(mcq),
        "mcq_correct": sum(e.get("correct") is True for e in mcq),
        "recall_again": sum(e.get("rating") == "again" for e in recall),
    }
