"""Tests for the screens in nerd.py: we type the answers and read what it prints."""
import io
import json
import tempfile
import threading
import unittest
from contextlib import redirect_stdout
from datetime import date
from pathlib import Path
from unittest.mock import patch

import deck
import nerd

TODAY = date(2026, 12, 25)


class Screens(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.home = Path(folder.name)
        (self.home / "questions").mkdir()
        (self.home / "questions" / "java.txt").write_text(
            "# Java\n\n[java-01] First question?\nFirst answer.\n\n[java-02] Second question?\nSecond answer.\n", encoding="utf-8")
        (self.home / "problems.md").write_text(
            "## Sliding window\n- [x] LC 3: Longest Substring (Medium)\n- [ ] LC 76: Minimum Window (Hard)\n", encoding="utf-8")
        (self.home / "code").mkdir()
        (self.home / "code" / "LC_3_longest.java").write_text("class MyOldCode {}\n", encoding="utf-8")
        self.set_settings(explain=2, redo=1, new=0)

    def set_settings(self, explain, redo, new):
        settings = {"explain_per_day": explain, "redo_per_day": redo, "new_per_day": new,
                    "code_folder": str(self.home / "code")}
        (self.home / "settings.json").write_text(json.dumps(settings), encoding="utf-8")

    def run_nerd(self, command="", keys="", today=TODAY):
        """Run one command. keys = what you type, one letter for each question. "." is an empty Return."""
        typed = iter([key.replace(".", "") for key in keys])

        def fake_input(prompt=""):
            print(prompt, end="")
            try:
                return next(typed)
            except StopIteration:
                raise EOFError from None

        screen = io.StringIO()
        arguments = [command] if command else []
        with patch("builtins.input", fake_input), redirect_stdout(screen):
            self.exit_code = nerd.main(arguments, self.home, today)
        return screen.getvalue()

    def progress(self):
        return deck.load_progress(self.home / "progress.json")

    def test_a_full_day(self):
        screen = self.run_nerd(keys=".y.ny")
        self.assertIn("First question?", screen)
        self.assertIn("First answer.", screen)
        self.assertIn("28 Dec", screen)   # got it: 3 days
        self.assertIn("26 Dec", screen)   # forgot: tomorrow
        self.assertIn("LC 3: Longest Substring", screen)
        self.assertIn("Done for today", screen)
        self.assertEqual(sorted(self.progress()["items"]), ["java-01", "java-02", "lc-3"])
        self.assertEqual(self.exit_code, 0)

    def test_the_answer_stays_hidden_until_you_press_return(self):
        screen = self.run_nerd(keys="")
        self.assertIn("First question?", screen)
        self.assertNotIn("First answer.", screen)
        self.assertIn("[Return]", screen)

    def test_stopping_keeps_what_you_did(self):
        screen = self.run_nerd(keys=".y.q")
        self.assertIn("saved", screen)
        self.assertEqual(list(self.progress()["items"]), ["java-01"])
        self.assertIn("Second question?", self.run_nerd(keys="."))

    def test_a_wrong_key_asks_again(self):
        self.run_nerd(keys=".xy.y")
        self.assertEqual(len(self.progress()["items"]), 2)

    def test_the_second_time_on_one_day_there_is_nothing_left(self):
        self.run_nerd(keys=".y.yy")
        self.assertIn("Done for today", self.run_nerd())

    def test_redo_shows_my_old_code_only_when_i_ask(self):
        self.assertNotIn("MyOldCode", self.run_nerd(keys=".y.y"))
        self.assertIn("MyOldCode", self.run_nerd(keys="c"))

    def test_open_uses_the_browser(self):
        with patch("webbrowser.open") as browser:
            self.run_nerd(keys=".y.yo")
        browser.assert_called_once_with("https://leetcode.com/problems/longest-substring/")

    def test_the_idea_stays_hidden_until_you_ask(self):
        (self.home / "problems.md").write_text(
            "- [x] LC 3: Longest Substring (Medium)\n  Idea: Use a window.\n- [ ] LC 76: Minimum Window (Hard)\n  Idea: Grow and shrink.\n",
            encoding="utf-8")
        self.set_settings(explain=0, redo=1, new=1)
        self.assertNotIn("Use a window", self.run_nerd())
        self.assertIn("Use a window", self.run_nerd(keys="i"))
        screen = self.run_nerd(keys="yi")
        self.assertIn("Grow and shrink", screen)
        self.assertEqual(list(self.progress()["items"]), ["lc-3"])      # looking at the idea saves nothing

    def test_no_idea_no_key(self):
        self.set_settings(explain=0, redo=1, new=0)
        self.assertNotIn("[i]", self.run_nerd())

    def test_skip_saves_nothing(self):
        self.run_nerd(keys=".y.ys")
        self.assertNotIn("lc-3", self.progress()["items"])

    def test_new_problems_are_off_until_you_turn_them_on(self):
        self.assertNotIn("LC 76", self.run_nerd(keys=".y.yy"))
        self.set_settings(explain=0, redo=0, new=1)
        screen = self.run_nerd(keys="n")          # not solved yet: it stays
        self.assertIn("LC 76", screen)
        self.assertNotIn("lc-76", self.progress()["items"])
        self.run_nerd(keys="y")
        self.assertIn("lc-76", self.progress()["items"])

    def test_redo_and_new_do_not_take_each_others_place(self):
        self.set_settings(explain=0, redo=1, new=1)
        screen = self.run_nerd(keys="yq")         # redo done, then stop
        self.assertIn("LC 3", screen)
        screen = self.run_nerd("today")
        self.assertIn("Redo: 0 left", screen)
        self.assertIn("New: 1 left", screen)
        self.run_nerd(keys="y")
        screen = self.run_nerd("today")
        self.assertIn("Redo: 0 left", screen)
        self.assertIn("New: 0 left", screen)

    def test_a_new_problem_that_you_solved_comes_back_as_a_redo(self):
        self.set_settings(explain=0, redo=0, new=1)
        self.run_nerd(keys="y")
        self.set_settings(explain=0, redo=2, new=0)
        screen = self.run_nerd(keys="yy", today=date(2026, 12, 28))
        self.assertIn("LC 76", screen)

    def test_today_changes_nothing(self):
        screen = self.run_nerd("today")
        self.assertIn("LC 3: Longest Substring", screen)
        self.assertFalse((self.home / "progress.json").exists())

    def test_stats(self):
        self.run_nerd(keys=".y.ny")
        screen = self.run_nerd("stats")
        self.assertIn("Java", screen)
        self.assertIn("2 of 2", screen)
        self.assertIn("java-02", screen)          # the one I forgot

    def test_more_gives_extra_questions_after_the_day_is_done(self):
        self.set_settings(explain=1, redo=0, new=0)
        self.run_nerd(keys=".y")
        self.assertIn("Second question?", self.run_nerd("more", keys=".y"))
        self.assertIn("Nothing left", self.run_nerd("more"))

    def test_an_unknown_command_shows_the_help(self):
        screen = self.run_nerd("hello")
        self.assertIn("nerd stats", screen)
        self.assertEqual(self.exit_code, 1)

    def test_a_broken_file_gives_a_clear_message(self):
        for text in ("{ broken", "[]", '{"items": {}}'):
            with self.subTest(text):
                (self.home / "progress.json").write_text(text, encoding="utf-8")
                screen = self.run_nerd()
                self.assertIn("damaged", screen)
                self.assertEqual(self.exit_code, 1)
                self.assertEqual((self.home / "progress.json").read_text(encoding="utf-8"), text)

    def test_two_windows_at_once_lose_nothing(self):
        with redirect_stdout(io.StringIO()):
            first = nerd.Session(self.home, TODAY)
            second = nerd.Session(self.home, TODAY)
            second.save(second.questions[0], True)
            first.save(first.questions[1], True)
        self.assertEqual(sorted(self.progress()["items"]), ["java-01", "java-02"])

    def test_many_programs_at_the_same_moment(self):
        path = self.home / "progress.json"

        def answer_five(worker):
            for number in range(5):
                deck.answer(path, f"t{worker}-{number}", True, TODAY)

        workers = [threading.Thread(target=answer_five, args=(worker,)) for worker in range(8)]
        for worker in workers:
            worker.start()
        for worker in workers:
            worker.join()
        self.assertEqual(len(self.progress()["items"]), 40)

    def test_the_same_answer_in_two_windows_counts_once(self):
        with redirect_stdout(io.StringIO()):
            first = nerd.Session(self.home, TODAY)
            second = nerd.Session(self.home, TODAY)
            second.save(second.questions[0], True)
            first.save(first.questions[0], True)
        self.assertEqual(self.progress()["items"]["java-01"]["times"], 1)

    def test_a_very_narrow_window(self):
        with patch.dict("os.environ", {"COLUMNS": "3"}):
            self.assertIn("NERD", self.run_nerd("today"))

    def test_a_missing_file_gives_a_clear_message(self):
        (self.home / "problems.md").unlink()
        screen = self.run_nerd()
        self.assertIn("problems.md", screen)
        self.assertEqual(self.exit_code, 1)

    def test_progress_of_a_deleted_question_does_no_harm(self):
        self.run_nerd(keys=".y.yy")
        (self.home / "questions" / "java.txt").write_text("# Java\n[java-03] Third question?\nThird answer.\n", encoding="utf-8")
        self.assertIn("0 of 1", self.run_nerd("stats"))
        self.assertIn("Third question?", self.run_nerd(keys="."))


if __name__ == "__main__":
    unittest.main()
