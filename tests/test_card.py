"""Tests for card.py: the data that the desktop card shows."""
import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from datetime import date
from pathlib import Path

import card
import deck

TODAY = date(2026, 12, 25)


class Card(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.home = Path(folder.name)
        (self.home / "questions").mkdir()
        (self.home / "questions" / "java.txt").write_text(
            "# Java\n[java-01] First question?\nFirst line.\nSecond line.\n[java-02] Second question?\nAnswer.\n", encoding="utf-8")
        (self.home / "problems.md").write_text(
            "## Windows\n- [x] LC 3: Longest Substring (Medium)\n- [ ] LC 76: Minimum Window (Hard)\n", encoding="utf-8")
        self.set_settings(explain=2, redo=1, new=1)

    def set_settings(self, explain, redo, new):
        settings = {"explain_per_day": explain, "redo_per_day": redo, "new_per_day": new}
        (self.home / "settings.json").write_text(json.dumps(settings), encoding="utf-8")

    def run_card(self, *arguments):
        screen = io.StringIO()
        with redirect_stdout(screen):
            card.main(list(arguments), self.home, TODAY)
        return json.loads(screen.getvalue())

    def test_a_new_day(self):
        data = self.run_card()
        self.assertEqual(data["left"], 4)
        self.assertEqual(data["question"]["id"], "java-01")
        self.assertEqual(data["question"]["answer"], "First line.\nSecond line.")
        self.assertEqual(data["redo"]["title"], "Longest Substring")
        self.assertEqual(data["redo"]["link"], "https://leetcode.com/problems/longest-substring/")
        self.assertEqual(data["new"]["number"], 76)
        self.assertEqual(data["streak"], 0)
        self.assertFalse((self.home / "progress.json").exists())    # looking changes nothing

    def test_got_it(self):
        data = self.run_card("answer", "java-01", "y")
        self.assertEqual(data["message"], "Back in 3 days, 28 Dec.")
        self.assertEqual(data["question"]["id"], "java-02")
        self.assertEqual(data["left"], 3)
        self.assertEqual(data["streak"], 1)

    def test_forgot(self):
        data = self.run_card("answer", "java-01", "n")
        self.assertEqual(data["message"], "Back tomorrow, 26 Dec.")

    def test_a_double_click_counts_once(self):
        self.run_card("answer", "java-01", "y")
        data = self.run_card("answer", "java-01", "y")
        self.assertIn("already", data["message"])
        self.assertEqual(deck.load_progress(self.home / "progress.json")["items"]["java-01"]["times"], 1)

    def test_the_day_is_done(self):
        for item in ("java-01", "java-02", "lc-3", "lc-76"):
            data = self.run_card("answer", item, "y")
        self.assertEqual(data["left"], 0)
        self.assertIsNone(data["question"])
        self.assertIsNone(data["redo"])
        self.assertIsNone(data["new"])
        self.assertIn({"name": "Java", "seen": 2, "all": 2}, data["topics"])

    def test_wrong_calls_save_nothing(self):
        for arguments in (["answer", "nothing-99", "y"], ["answer", "java-01", "maybe"], ["answer"], ["hello"]):
            with self.subTest(arguments):
                self.assertIn("error", self.run_card(*arguments))
        self.assertFalse((self.home / "progress.json").exists())

    def test_a_broken_file_is_shown_on_the_card(self):
        (self.home / "progress.json").write_text("{ broken", encoding="utf-8")
        self.assertIn("damaged", self.run_card()["error"])


if __name__ == "__main__":
    unittest.main()
