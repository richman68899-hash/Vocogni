"""Regression tests for the course diagnostic and responsive layout defects."""
import ast
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class UILayoutRegressionTests(unittest.TestCase):
    def test_course_detail_renders_the_entry_diagnostic_once(self):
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

    def test_final_layout_contract_uses_one_canvas_width_and_44px_controls(self):
        import styles
        css = styles.build_css({"appearance": "Light"})
        self.assertIn("--vc-content-max-width: 1200px;", css)
        self.assertIn("max-width: var(--vc-content-max-width) !important;", css)
        self.assertIn("min-height: 2.75rem !important;", css)
        self.assertIn("@media (max-width: 760px)", css)
        self.assertIn("outline: 2px solid var(--vc-accent) !important;", css)
        self.assertNotIn("$", css)


if __name__ == "__main__":
    unittest.main()
