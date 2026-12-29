import unittest
from types import SimpleNamespace

from ck_pro.ck_web.agent import WebAgent


class HtmlBudgetTest(unittest.TestCase):
    def render(self, markdown, limit, tree=""):
        return WebAgent._prep_html_md(SimpleNamespace(html_md_budget=limit), {
            "html_md": markdown, "current_accessibility_tree": tree,
        })

    def test_fallback_does_not_split_a_utf8_character(self):
        self.assertEqual(self.render("abcdefghijkl中文", 16), "abcdefghijkl中")

    def test_hit_window_charges_line_breaks(self):
        text = "first line\nsecond line"
        tree = "StaticText 'first line'"
        self.assertEqual(self.render(text, 15, tree), "first line\nseco")
        self.assertEqual(self.render(text, len(text), tree), text)

    def test_no_budget(self):
        self.assertEqual(self.render("some context", 0), "")
