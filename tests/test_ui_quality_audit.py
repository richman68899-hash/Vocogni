"""Regression checks for confirmed Vocogni UI and language defects."""
import ast
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class UIQualityRegressionTests(unittest.TestCase):
    def test_course_detail_renders_the_course_diagnostic_once(self):
        source = (ROOT / "sections" / "course.py").read_text(encoding="utf-8")
        module = ast.parse(source)
        render = next(
            node for node in module.body
            if isinstance(node, ast.FunctionDef) and node.name == "render_course_detail"
        )
        calls = [
            node for node in ast.walk(render)
            if isinstance(node, ast.Call)
            and isinstance(node.func, ast.Name)
            and node.func.id == "_render_course_diagnostic_row"
        ]
        self.assertEqual(len(calls), 1)

    def test_interface_translation_catalogue_uses_us_english_keys(self):
        path = ROOT / "interface_locales" / "id.json"
        raw = path.read_text(encoding="utf-8")
        pairs = json.loads(raw, object_pairs_hook=list)
        keys = [key for key, _ in pairs]
        self.assertEqual(len(keys), len(set(keys)), "Duplicate translation keys found")
        british_ui = re.compile(
            r"\b(personalised|personalise|colour|colours|practise|practising|"
            r"organise|organised|favourite|centre|behaviour|optimise|analyse|maths)\\b",
            re.IGNORECASE,
        )
        offenders = [key for key in keys if british_ui.search(key)]
        self.assertEqual(offenders, [])

    def test_settings_and_onboarding_copy_matches_translation_catalogue(self):
        interface = json.loads(
            (ROOT / "interface_locales" / "id.json").read_text(encoding="utf-8")
        )
        course = json.loads(
            (ROOT / "course_locales" / "id.json").read_text(encoding="utf-8")
        )
        expected = [
            "Choose your font, color palette, and interface style.",
            "These settings affect the interface, not lesson content. Change fonts, colors, and card corners in Appearance.",
            "Create notes, organize them, and break larger learning goals into manageable steps with milestone checklists.",
            "Use Settings to personalize the interface and adjust text size, fonts, colors, feedback, hints, and motion.",
        ]
        for phrase in expected:
            with self.subTest(phrase=phrase):
                self.assertTrue(phrase in interface or phrase in course)

    def test_final_css_contract_has_consistent_canvas_and_touch_targets(self):
        import styles
        css = styles.build_css({"appearance": "Light"})
        self.assertIn("--vc-content-max-width: 1200px;", css)
        self.assertIn("min-height: 2.75rem !important;", css)
        self.assertIn("@media (max-width: 760px)", css)
        self.assertIn("outline: 2px solid var(--vc-accent) !important;", css)
        self.assertIn("display: flex;", css)
        self.assertNotIn("$", css)


if __name__ == "__main__":
    unittest.main()
