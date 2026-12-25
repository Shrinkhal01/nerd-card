#!/usr/bin/env python3
"""NERD: New problem, Explain aloud, Redo from a blank page, Date when it comes back.

This file shows the screens and reads your keys. The thinking happens in deck.py.
"""
import os
import shutil
import sys
import textwrap
import webbrowser
from datetime import date
from pathlib import Path

import deck

HOME = Path(__file__).resolve().parent

HELP = """
nerd          practise what is planned for today
nerd today    show the plan and change nothing
nerd more     extra questions when today is done
nerd stats    how much you know in each topic
nerd help     this text

Your questions:  the .txt files in the folder questions
Your problems:   problems.md
How many a day:  settings.json
"""

# Colours of the terminal in Ubuntu. The numbers are from the 256 colours that every terminal knows.
COLOURS = {"orange": 202, "green": 113, "yellow": 221, "purple": 176, "grey": 245}


class Stop(Exception):
    """You pressed q."""


# ---------- writing on the screen ----------

def paint(text, colour):
    if not sys.stdout.isatty() or "NO_COLOR" in os.environ:
        return text
    return f"\033[38;5;{COLOURS[colour]}m{text}\033[0m"


def say(text, colour=None):
    """Print a text. Long lines are broken so that they fit into the window."""
    width = min(shutil.get_terminal_size().columns, 90) - 4
    width = max(width, 20)
    for line in text.splitlines():
        indent = " " * (len(line) - len(line.lstrip()))
        pieces = textwrap.wrap(line, width, break_on_hyphens=False, subsequent_indent=indent) or [""]
        for piece in pieces:
            if colour:
                piece = paint(piece, colour)
            print("  " + piece)


def headline(kind, topic):
    print()
    print("  " + paint(kind, "orange") + "  " + paint(topic, "grey"))


def ask(choices):
    """Show the choices, for example {"y": "got it", "n": "forgot"}, and return the key you pressed."""
    texts = []
    for key, meaning in choices.items():
        name = key or "Return"
        texts.append(paint(f"[{name}]", "yellow") + " " + meaning)
    prompt = "  " + "   ".join(texts) + "  > "
    while True:
        key = input(prompt).strip().lower()
        if key == "q":
            raise Stop
        if key in choices:
            return key


def nice_date(day):
    return f"{day.day} {day:%b}"


# ---------- one practice session ----------

class Session:
    def __init__(self, home, today):
        self.today = today
        self.settings = deck.read_settings(home / "settings.json")
        self.questions = deck.read_questions(home / "questions")
        self.problems = deck.read_problems(home / "problems.md")
        self.progress_file = home / "progress.json"
        self.progress = deck.load_progress(self.progress_file)

    def old_problems(self):
        """Problems that you solved before today: ticked in the list, or solved since you use nerd."""
        solved_today = self.solved_today()
        old = []
        for problem in self.problems:
            if problem in solved_today:
                continue
            if problem["solved"] or problem["id"] in self.progress["items"]:
                old.append(problem)
        return old

    def new_problems(self):
        return [p for p in self.problems if not p["solved"] and p["id"] not in self.progress["items"]]

    def solved_today(self):
        """New problems that you solved today for the first time."""
        first_time = deck.first_time_today(self.problems, self.progress, self.today)
        return [problem for problem in first_time if not problem["solved"]]

    def plan(self):
        """What is left for today: (questions, redo, new)."""
        new_left = self.settings["new_per_day"] - len(self.solved_today())
        return (
            deck.plan(self.questions, self.progress, self.today, self.settings["explain_per_day"]),
            deck.plan(self.old_problems(), self.progress, self.today, self.settings["redo_per_day"]),
            deck.choose(self.new_problems(), self.progress, self.today, new_left),
        )

    def answer(self, item_id, got_it):
        """Save one answer at once, so that nothing is lost when you stop. Returns a message."""
        self.progress, next_day = deck.answer(self.progress_file, item_id, got_it, self.today)
        if next_day is None:
            return "You already answered this one today."
        days = (next_day - self.today).days
        when = "tomorrow" if days == 1 else f"in {days} days"
        return f"Back {when}, {nice_date(next_day)}."

    def topics(self):
        """For each topic: how many questions you have seen."""
        groups = {}
        for question in self.questions:
            groups.setdefault(question["topic"], []).append(question)
        groups["LeetCode, solved before"] = self.old_problems()

        result = []
        for name, items in groups.items():
            seen = [item for item in items if item["id"] in self.progress["items"]]
            result.append({"name": name, "seen": len(seen), "all": len(items)})
        return result

    def save(self, item, got_it):
        say(self.answer(item["id"], got_it), "green" if got_it else "yellow")

    # E
    def explain(self, question, number, total):
        headline(f"EXPLAIN {number} of {total}", question["topic"])
        say(question["question"])
        print()
        ask({"": "I said my answer aloud", "q": "stop"})
        print()
        say(question["answer"], "purple")
        print()
        self.save(question, ask({"y": "got it", "n": "forgot", "q": "stop"}) == "y")

    # R
    def redo(self, problem):
        headline("REDO from a blank page", problem["topic"])
        say(f"LC {problem['number']}: {problem['title']} ({problem['level']})")
        print()
        choices = {"o": "open it", "i": "idea", "c": "my old code",
                   "y": "got it", "n": "forgot", "s": "skip", "q": "stop"}
        if not problem["idea"]:
            del choices["i"]
        while True:
            key = ask(choices)
            if key == "o":
                webbrowser.open(problem["link"])
            elif key == "i":
                say(problem["idea"], "purple")
            elif key == "c":
                self.show_old_code(problem)
            elif key == "s":
                return
            else:
                self.save(problem, key == "y")
                return

    def show_old_code(self, problem):
        files = deck.find_old_code(self.settings["code_folder"], problem["number"])
        if not files:
            say(f"I found no file that starts with LC_{problem['number']}_ in your code folder.", "yellow")
        for path in files:
            print()
            say(path.name, "grey")
            print(path.read_text(encoding="utf-8", errors="replace").rstrip())
            print()

    # N
    def new(self, problem):
        headline("NEW problem", problem["topic"])
        say(f"LC {problem['number']}: {problem['title']} ({problem['level']})")
        print()
        choices = {"o": "open it", "i": "idea", "y": "solved", "n": "not yet", "q": "stop"}
        if not problem["idea"]:
            del choices["i"]
        while True:
            key = ask(choices)
            if key == "o":
                webbrowser.open(problem["link"])
            elif key == "i":
                say(problem["idea"], "purple")
            elif key == "y":
                self.save(problem, True)
                return
            else:
                say("Fine. It waits for you.", "yellow")
                return


# ---------- the commands ----------

def practise(session):
    questions, redo, new = session.plan()
    for number, question in enumerate(questions, start=1):
        session.explain(question, number, len(questions))
    for problem in redo:
        session.redo(problem)
    for problem in new:
        session.new(problem)
    print()
    if any(session.plan()):
        say("Something is still open today. Run nerd again when you like.", "yellow")
    else:
        say(f"Done for today. Days in a row: {deck.streak(session.progress, session.today)}", "green")
        say("Want extra questions? nerd more", "grey")


def more(session):
    how_many = max(session.settings["explain_per_day"], 1)
    questions = deck.choose(session.questions, session.progress, session.today, how_many)
    if not questions:
        say("Nothing left. Every question is waiting for its date.", "green")
    for number, question in enumerate(questions, start=1):
        session.explain(question, number, len(questions))


def show_today(session):
    questions, redo, new = session.plan()
    headline("NERD", f"{session.today:%A}, {nice_date(session.today)}")
    say(f"Explain: {len(questions)} left")
    for question in questions:
        say(f"  {question['topic']}: {question['question']}", "grey")
    for name, problems, setting in (("Redo", redo, "redo_per_day"), ("New", new, "new_per_day")):
        if session.settings[setting] == 0:
            say(f"{name}: off. Turn it on in settings.json ({setting})")
        else:
            say(f"{name}: {len(problems)} left")
        for problem in problems:
            say(f"  LC {problem['number']}: {problem['title']} ({problem['level']})", "grey")


def show_stats(session):
    headline("NERD", f"days in a row: {deck.streak(session.progress, session.today)}")
    for topic in session.topics():
        filled = round(10 * topic["seen"] / topic["all"]) if topic["all"] else 0
        bar = paint("#" * filled, "orange") + paint("." * (10 - filled), "grey")
        print(f"  {topic['name']:<26}{bar}  {topic['seen']} of {topic['all']}")

    records = session.progress["items"]
    everything = session.questions + session.problems
    forgotten = [item for item in everything if records.get(item["id"], {}).get("forgot")]
    forgotten.sort(key=lambda item: records[item["id"]]["forgot"], reverse=True)
    if forgotten:
        print()
        say("Forgotten most often:")
    for item in forgotten[:5]:
        text = item.get("question") or item["title"]
        say(f"{records[item['id']]['forgot']}x  {item['id']}  {text}", "yellow")


COMMANDS = {"": practise, "today": show_today, "more": more, "stats": show_stats}


def main(arguments, home=HOME, today=None):
    command = arguments[0] if arguments else ""
    if command in ("help", "-h", "--help"):
        print(HELP)
        return 0
    if command not in COMMANDS:
        say(f"I do not know the command {command}.", "yellow")
        print(HELP)
        return 1

    try:
        session = Session(home, today or date.today())
        COMMANDS[command](session)
    except (deck.DeckError, OSError) as problem:
        say(str(problem), "yellow")
        return 1
    except (Stop, KeyboardInterrupt, EOFError):
        print()
        say("Stopped. Everything you answered is saved.", "grey")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
