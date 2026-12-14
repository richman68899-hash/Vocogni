"""Regression tests for Vocogni's shared responsive layout contract."""
import unittest


class UILayoutRegressionTests(unittest.TestCase):
    def test_final_layout_contract_uses_one_canvas_width_and_44px_controls(self):
        import styles

        css = styles.build_css({"appearance": "Light"})
        self.assertIn("--vc-content-max-width: 1200px;", css)
        self.assertIn("max-width: var(--vc-content-max-width) !important;", css)
        self.assertIn("min-height: 2.75rem !important;", css)
        self.assertIn("@media (max-width: 760px)", css)
        self.assertIn("outline: 2px solid var(--vc-accent) !important;", css)
