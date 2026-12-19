"""Tests for the formula converter (scripts/catalogue_math.py)."""

import unittest

from catalogue_math import inline_math, plain_math, render_formula, tex_plain, tex_source


class FormulaTests(unittest.TestCase):
    def test_formulas_from_titles_and_docstrings_render(self):
        for source in (r"\Pi_c(b) = \frac{b-2}{2(b-1)}", r"E_{\rm odd}", r"\operatorname{ord}_d b", r"\sqrt[3]6",
                       r"\text{for all } n \ge 1", r"\mathcal{K}_b", r"\bar{x} \ne y"):
            self.assertTrue(render_formula(source, display=False).startswith("<math>"), source)

    def test_a_root_index_is_a_root_index(self):
        self.assertEqual(render_formula(r"\sqrt[3]6", display=False),
                         "<math><mrow><mroot><mn>6</mn><mrow><mn>3</mn></mrow></mroot></mrow></math>")

    def test_upright_words_keep_their_spaces(self):
        self.assertIn("<mtext>for all </mtext>", render_formula(r"\text{for all } n", display=False))

    def test_plain_reading_has_no_tex(self):
        self.assertEqual(tex_plain(r"\Pi_c(b) = \frac{b-2}{2(b-1)}"), "Π_c(b) = (b-2)/(2(b-1))")
        self.assertEqual(tex_plain(r"\sqrt[3]{2/3}"), "(2/3)^(1/3)")
        self.assertEqual(plain_math(r"Literal $\ln 2$ and $\pi$ reports"), "Literal ln 2 and π reports")

    def test_inline_math_never_returns_source(self):
        html = inline_math(r"Mode $D^- < 1$, \(K_b^+\) and $\unknowncommand{x}$ & co")
        self.assertEqual(html.count("<math>"), 2)
        self.assertIn("&amp; co", html)
        self.assertEqual(tex_source(html), [])

    def test_tex_source_ignores_code_and_mathml(self):
        self.assertEqual(tex_source(r"<p>x <code>\frac{a}{b}</code> <math><mi>a</mi></math></p>"), [])
        self.assertEqual(tex_source(r"<p>where $x\ge 1$ holds</p>"), [r"$x\ge 1$"])


if __name__ == "__main__":
    unittest.main()
