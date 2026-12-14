"""Regression tests for the course catalog's responsive metadata and filters."""
from pathlib import Path

from course_presentation import course_card_metadata

ROOT = Path(__file__).resolve().parents[1]


def test_missing_level_metadata_is_hidden_instead_of_exposed_as_a_placeholder():
    course = {
        "category_label": "Mathematics",
        "subject_label": "Mathematics",
        "lesson_count": 4,
        "level": "Not specified",
        "lessons": [{}, {}, {}, {}],
    }

    metadata = course_card_metadata(course)

    assert "Not specified" not in metadata
    assert "Level not specified" not in metadata
    assert metadata == "Mathematics · Mathematics · 4 lessons"


def test_blank_level_is_hidden_but_real_level_is_preserved():
    base = {
        "category_label": "Science",
        "subject_label": "Chemistry",
        "lesson_count": 3,
        "lessons": [{}, {}, {}],
    }

    assert course_card_metadata({**base, "level": ""}) == "Science · Chemistry · 3 lessons"
    assert course_card_metadata({**base, "level": "IGCSE"}) == (
        "Science · Chemistry · 3 lessons · IGCSE"
    )


def test_course_metadata_escapes_user_visible_values():
    course = {
        "category_label": "<script>alert(1)</script>",
        "subject_label": "Science",
        "lesson_count": 1,
        "level": None,
        "lessons": [{}],
    }

    metadata = course_card_metadata(course)

    assert "<script>" not in metadata
    assert "&lt;script&gt;" in metadata



def test_course_count_uses_translatable_words_instead_of_a_hard_coded_sentence():
    source = (ROOT / "sections" / "browse.py").read_text(encoding="utf-8")
    assert "translate_text('Showing')" in source
    assert "translate_text('out of')" in source
    assert "translate_text('Courses').lower()" in source
