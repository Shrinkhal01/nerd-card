"""Tests for deck.py. Run them with:  python3 -m unittest"""
import json
import os
import subprocess
import tempfile
import unittest
from datetime import date, timedelta
from pathlib import Path

import deck

REPO = Path(__file__).resolve().parent.parent
TODAY = date(2026, 12, 25)


def make_items(topics):
    """make_items("AAB") -> three questions: two of topic A, one of topic B."""
    items = []
    for number, topic in enumerate(topics):
        items.append({"id": f"q{number}", "topic": topic})
    return items


class ReadingQuestions(unittest.TestCase):
    def read(self, text):
        with tempfile.TemporaryDirectory() as folder:
            Path(folder, "java.txt").write_text(text, encoding="utf-8")
            return deck.read_questions(Path(folder))

    def test_reads_topic_question_and_answer(self):
        items = self.read("# Java\n\n[java-01] What is a class?\nA plan.\n\nPicture: a house plan.\n\n[java-02] Why?\nBecause.\n")
        self.assertEqual(len(items), 2)
        self.assertEqual(items[0]["id"], "java-01")
        self.assertEqual(items[0]["topic"], "Java")
        self.assertEqual(items[0]["question"], "What is a class?")
        self.assertEqual(items[0]["answer"], "A plan.\n\nPicture: a house plan.")

    def test_same_id_twice_is_an_error(self):
        with self.assertRaisesRegex(deck.DeckError, "java-01"):
            self.read("[java-01] One?\nYes.\n[java-01] Two?\nNo.\n")

    def test_missing_answer_is_an_error(self):
        with self.assertRaisesRegex(deck.DeckError, "java-01.*answer"):
            self.read("[java-01] One?\n\n[java-02] Two?\nNo.\n")

    def test_text_before_the_first_question_is_an_error(self):
        with self.assertRaisesRegex(deck.DeckError, "line 2"):
            self.read("# Java\nI forgot the id\n")


class ReadingProblems(unittest.TestCase):
    TEXT = (
        "# My list\n\n## Sliding window\n"
        "- [x] LC 3: Longest Substring Without Repeating Characters (Medium)\n"
        "## Tries\n"
        "- [ ] LC 208: Implement Trie (Prefix Tree) (Medium)\n"
    )

    def read(self, text):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder, "problems.md")
            path.write_text(text, encoding="utf-8")
            return deck.read_problems(path)

    def test_reads_solved_and_new_problems(self):
        first, second = self.read(self.TEXT)
        self.assertEqual(first["id"], "lc-3")
        self.assertEqual(first["topic"], "Sliding window")
        self.assertEqual(first["level"], "Medium")
        self.assertTrue(first["solved"])
        self.assertFalse(second["solved"])
        self.assertEqual(second["title"], "Implement Trie (Prefix Tree)")

    def test_makes_the_leetcode_link(self):
        second = self.read(self.TEXT)[1]
        self.assertEqual(second["link"], "https://leetcode.com/problems/implement-trie-prefix-tree/")

    def test_a_line_it_cannot_read_is_an_error(self):
        with self.assertRaisesRegex(deck.DeckError, "line 2"):
            self.read("## Trees\n- [x] LC104 Maximum Depth\n")


class OldCode(unittest.TestCase):
    def test_finds_the_file_by_its_number(self):
        with tempfile.TemporaryDirectory() as folder:
            Path(folder, "easy").mkdir()
            for name in ("LC_3_longest.java", "LC_0039_Combination_Sum.java", "easy/LC_33_rotated.java", "LC_3_notes.md"):
                Path(folder, name).write_text("code", encoding="utf-8")
            names = [path.name for path in deck.find_old_code(folder, 3)]
            self.assertEqual(names, ["LC_3_longest.java"])
            names = [path.name for path in deck.find_old_code(folder, 39)]
            self.assertEqual(names, ["LC_0039_Combination_Sum.java"])
            names = [path.name for path in deck.find_old_code(folder, 33)]
            self.assertEqual(names, ["LC_33_rotated.java"])

    def test_a_missing_folder_is_fine(self):
        self.assertEqual(deck.find_old_code("/no/such/folder", 3), [])


class Settings(unittest.TestCase):
    def read(self, text):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder, "settings.json")
            path.write_text(text, encoding="utf-8")
            return deck.read_settings(path)

    def test_missing_lines_get_the_normal_value(self):
        settings = self.read('{"new_per_day": 1}')
        self.assertEqual(settings["new_per_day"], 1)
        self.assertEqual(settings["explain_per_day"], 5)

    def test_a_wrong_value_is_an_error(self):
        for text in ('{"new_per_day": "yes"}', '{"new_per_day": -1}', '{"new_per_day": true}', '{"new": 1}', "{ broken", "[1]"):
            with self.subTest(text), self.assertRaisesRegex(deck.DeckError, "settings.json"):
                self.read(text)


class Dates(unittest.TestCase):
    def test_got_it_goes_3_7_21_60_days(self):
        progress = deck.empty_progress()
        gaps = []
        day = TODAY
        for _ in range(5):
            next_day = deck.mark(progress, "q0", True, day)
            gaps.append((next_day - day).days)
            day = next_day
        self.assertEqual(gaps, [3, 7, 21, 60, 60])

    def test_forgot_comes_back_tomorrow_and_starts_again(self):
        progress = deck.empty_progress()
        deck.mark(progress, "q0", True, TODAY)
        deck.mark(progress, "q0", True, TODAY)
        self.assertEqual(deck.mark(progress, "q0", False, TODAY), date(2026, 12, 26))
        self.assertEqual(deck.mark(progress, "q0", True, date(2026, 12, 26)), date(2026, 12, 29))
        self.assertEqual(progress["items"]["q0"]["forgot"], 1)


class Choosing(unittest.TestCase):
    def test_topics_take_turns(self):
        items = make_items("AAABBC")
        chosen = deck.choose(items, deck.empty_progress(), TODAY, 4)
        self.assertEqual([item["topic"] for item in chosen], ["A", "B", "C", "A"])

    def test_a_due_question_comes_before_a_new_one(self):
        items = make_items("AB")
        progress = deck.empty_progress()
        deck.mark(progress, "q1", False, TODAY)
        chosen = deck.choose(items, progress, TODAY + timedelta(days=1), 2)
        self.assertEqual([item["id"] for item in chosen], ["q1", "q0"])

    def test_a_question_that_is_not_due_stays_away(self):
        items = make_items("AB")
        progress = deck.empty_progress()
        deck.mark(progress, "q0", True, TODAY)
        chosen = deck.choose(items, progress, TODAY + timedelta(days=2), 2)
        self.assertEqual([item["id"] for item in chosen], ["q1"])

    def test_one_place_stays_free_for_something_new(self):
        items = make_items("AAAAAA")
        progress = deck.empty_progress()
        for number in range(5):
            deck.mark(progress, f"q{number}", False, TODAY)
        chosen = deck.choose(items, progress, TODAY + timedelta(days=1), 3)
        self.assertEqual([item["id"] for item in chosen], ["q0", "q1", "q5"])

    def test_no_place_for_something_new(self):
        items = make_items("AA")
        progress = deck.empty_progress()
        deck.mark(progress, "q0", False, TODAY)
        chosen = deck.choose(items, progress, TODAY + timedelta(days=1), 1, places_for_new=0)
        self.assertEqual([item["id"] for item in chosen], ["q0"])

    def test_zero_a_day_gives_nothing(self):
        self.assertEqual(deck.choose(make_items("A"), deck.empty_progress(), TODAY, 0), [])


class Progress(unittest.TestCase):
    def test_saves_and_loads(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder, "progress.json")
            progress = deck.load_progress(path)
            deck.mark(progress, "q0", True, TODAY)
            deck.save_progress(path, progress)
            self.assertEqual(deck.load_progress(path), progress)

    def test_a_broken_file_is_never_overwritten(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder, "progress.json")
            path.write_text("{ broken", encoding="utf-8")
            with self.assertRaises(deck.DeckError):
                deck.load_progress(path)
            self.assertEqual(path.read_text(encoding="utf-8"), "{ broken")

    def test_streak_counts_days_in_a_row(self):
        progress = deck.empty_progress()
        for days_ago in (0, 1, 2, 4):
            deck.mark(progress, "q0", True, TODAY - timedelta(days=days_ago))
        self.assertEqual(deck.streak(progress, TODAY), 3)
        self.assertEqual(deck.streak(progress, TODAY + timedelta(days=1)), 3)  # today is not over yet
        self.assertEqual(deck.streak(progress, TODAY + timedelta(days=2)), 0)

    def test_counts_what_was_done_today(self):
        items = make_items("AB")
        progress = deck.empty_progress()
        deck.mark(progress, "q0", True, TODAY)
        self.assertEqual(len(deck.done_today(items, progress, TODAY)), 1)
        self.assertEqual(deck.done_today(items, progress, TODAY + timedelta(days=1)), [])


class Ideas(unittest.TestCase):
    """The lines below a problem: the key idea, and a free page if LeetCode wants money."""

    def read(self, text):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder, "problems.md")
            path.write_text(text, encoding="utf-8")
            return deck.read_problems(path)

    def test_idea_and_link(self):
        first, second = self.read(
            "- [ ] LC 1: Two Sum (Easy)\n  Idea: Use a hash map.\n"
            "- [ ] LC 261: Graph Valid Tree (Medium)\n  Idea: Count edges.\n  Link: https://neetcode.io/problems/valid-tree\n")
        self.assertEqual(first["idea"], "Use a hash map.")
        self.assertEqual(first["link"], "https://leetcode.com/problems/two-sum/")
        self.assertEqual(second["idea"], "Count edges.")
        self.assertEqual(second["link"], "https://neetcode.io/problems/valid-tree")

    def test_a_problem_without_an_idea_is_fine(self):
        self.assertEqual(self.read("- [ ] LC 1: Two Sum (Easy)\n")[0]["idea"], "")

    def test_mistakes_are_loud(self):
        good = "- [ ] LC 1: Two Sum (Easy)\n"
        for text in ("  Idea: before any problem\n", good + "  Ide: typo\n", good + "  Link: leetcode.com\n",
                     good + '  Link: https://x.com/"; rm -rf ~\n'):
            with self.subTest(text), self.assertRaisesRegex(deck.DeckError, "line"):
                self.read(text)


class PlanOfTheDay(unittest.TestCase):
    """plan() must give the same day, also when you stop in the middle and start again."""

    def setUp(self):
        self.items = [{"id": f"a-{number:02}", "topic": "A"} for number in range(1, 64)]
        self.progress = deck.empty_progress()
        self.monday = date(2026, 12, 28)

    def test_something_new_every_day_even_when_you_answer_one_by_one(self):
        yesterday = self.monday - timedelta(days=1)
        for item in self.items[:10]:
            deck.mark(self.progress, item["id"], False, yesterday)   # all ten are due today
        answered = []
        while True:
            left = deck.plan(self.items, self.progress, self.monday, 5)
            if not left:
                break
            answered.append(left[0]["id"])
            deck.mark(self.progress, left[0]["id"], True, self.monday)
        self.assertEqual(len(answered), 5)
        self.assertEqual(len([one for one in answered if one > "a-10"]), 1)

    def test_with_one_place_old_and_new_take_turns(self):
        seen = set()
        day = self.monday
        for _ in range(42):
            for item in deck.plan(self.items, self.progress, day, 1):
                deck.mark(self.progress, item["id"], True, day)
                seen.add(item["id"])
            day += timedelta(days=1)
        self.assertGreater(len(seen), 20)

    def test_nothing_is_left_when_the_day_is_done(self):
        for item in deck.plan(self.items, self.progress, self.monday, 5):
            deck.mark(self.progress, item["id"], True, self.monday)
        self.assertEqual(deck.plan(self.items, self.progress, self.monday, 5), [])


class SmallThings(unittest.TestCase):
    def test_link_of_a_title_with_an_apostrophe(self):
        self.assertEqual(deck.leetcode_link("Pascal's Triangle"), "https://leetcode.com/problems/pascals-triangle/")

    def test_a_line_that_only_looks_like_a_question_is_an_error(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder, "java.txt")
            path.write_text("# Java\n[java-01] First?\nSteps:\n[x] one\nmore text\n", encoding="utf-8")
            with self.assertRaisesRegex(deck.DeckError, "line 4"):
                deck.read_question_file(path)


class Install(unittest.TestCase):
    """install.sh runs in an empty pretend home folder."""

    def install(self, home):
        return subprocess.run(["bash", str(REPO / "install.sh")], env={**os.environ, "HOME": home},
                              capture_output=True, text=True)

    def test_it_creates_the_command(self):
        with tempfile.TemporaryDirectory() as home:
            self.assertEqual(self.install(home).returncode, 0)
            self.assertEqual(Path(home, ".local/bin/nerd").resolve(), REPO / "nerd.py")
            self.assertEqual(self.install(home).returncode, 0)     # a second time is fine

    def test_it_never_replaces_another_program(self):
        with tempfile.TemporaryDirectory() as home:
            other = Path(home, ".local/bin/nerd")
            other.parent.mkdir(parents=True)
            other.write_text("important", encoding="utf-8")
            result = self.install(home)
            self.assertEqual(result.returncode, 1)
            self.assertEqual(other.read_text(encoding="utf-8"), "important")


class RealFiles(unittest.TestCase):
    """The question files that come with this project must always be readable."""

    def test_questions(self):
        items = deck.read_questions(REPO / "questions")
        self.assertGreaterEqual(len(items), 60)

    def test_problems(self):
        problems = deck.read_problems(REPO / "problems.md")
        self.assertEqual(len(problems), 75)
        for problem in problems:
            self.assertTrue(problem["idea"], problem["title"])

    def test_more_problems(self):
        """The second list is not used by nerd, but its lines must fit into problems.md."""
        numbers = {problem["number"] for problem in deck.read_problems(REPO / "problems.md")}
        more = {problem["number"] for problem in deck.read_problems(REPO / "more-problems.md")}
        self.assertGreater(len(more), 50)
        self.assertEqual(numbers & more, set())

    def test_settings(self):
        settings = json.loads((REPO / "settings.json").read_text(encoding="utf-8"))
        self.assertEqual(sorted(settings), ["code_folder", "explain_per_day", "new_per_day", "redo_per_day"])


if __name__ == "__main__":
    unittest.main()
