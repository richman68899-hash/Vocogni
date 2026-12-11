# Flashcards v1 — implementation notes

**Status:** Initial implementation on a feature branch; requires CI and manual acceptance testing.
**Scope:** Private learner-owned Mathematics decks, multi-panel cards, MCQ variants, recall and MCQ review scheduling, and basic activity analytics.

## Product behavior

- Each card has a front, answer/back, and up to 12 optional supporting panels.
- Supporting panel types: explanation, worked example, hint, visual (Markdown/text only), common mistake, and related concept.
- Each card can hold multiple single-answer MCQ variants. The first renderer uses the first variant.
- Learners can create decks, add cards, edit front/back content, inspect cards, and delete cards.
- Review mode offers recall or MCQ practice. Recall ratings are self-assessment; MCQ results are deterministic against the learner-authored answer key.
- Review events are versioned and bounded to the latest 2,000 events per learner library.
- The scheduler is deterministic and versioned conceptually through the library schema. Initial intervals are product defaults and are not claimed to be scientifically optimal.

## Evidence and safety boundaries

Personal flashcard events are stored under `flashcard_library`. They do not create or update verified course-question attempts, diagnostic scores, mastery receipts, or official skill mastery. Learner approval of their own card does not verify its academic correctness.

The initial feature uses no external AI provider. AI card drafting, source-grounded generation, matching, ordering, multiple-select, image upload, written-response grading, sharing and public decks are deferred.

## Persistence

The library is an additive field in the existing learner-state JSON bundle. Old accounts receive an empty library during restore. The field is included in the normal learner-data export. Existing local synthetic backups created before this feature remain restorable.

No new database table, authentication pathway, provider, or secret is introduced.

## Main modules

- `flashcards.py`: framework-independent card/deck validation, CRUD, review events, normalization and aggregate counts.
- `flashcard_scheduler.py`: bounded due-card selection.
- `sections/flashcards.py`: Streamlit dashboard, deck list, creation/editor and study renderers.
- `state.py`: default, restore and serialization integration.
- `app.py`: navigation and local snapshot integration.
- `persistence.py`: compatibility with synthetic workspace backup validation.
- `developer_mode.py`: empty flashcard library in synthetic learner data.

## Verification

Run:

```bash
python -m unittest discover -s tests -v
python -m compileall -q -x '(^|[\\/])(\\.git|\\.venv|venv)([\\/]|$)' .
```

Manual acceptance must use synthetic accounts/data and verify create/edit/delete, recall reveal/rating, MCQ correctness/incorrectness, reload persistence, export inclusion, local synthetic workspace restore, desktop/mobile layout, and no change to existing lesson mastery or diagnostic records.

The existing private-preview and child-facing release gates remain unchanged. This implementation is not legal approval or permission to use real learner data.
