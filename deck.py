"""The brain of NERD. It reads your question files and decides what you practise today.

There are no screens in this file, so it is easy to test. The screens are in nerd.py.
"""
import json
import os
import re
from datetime import date, timedelta
from pathlib import Path

# Days until an item comes back.
# "Got it" moves one step to the right. "Forgot" goes back to the start.
STEPS = [1, 3, 7, 21, 60]

# Used when a line is missing in settings.json.
NORMAL_SETTINGS = {
    "explain_per_day": 5,
    "redo_per_day": 1,
    "new_per_day": 0,
    "code_folder": "",
}


class DeckError(Exception):
    """Something in your files needs your attention. The message says what and where."""


# ---------- reading your files ----------

def read_questions(folder):
    """Read every .txt file in the folder. Each file is one topic."""
    items = []
    for path in sorted(folder.glob("*.txt")):
        items += read_question_file(path)
    check_ids(items)
    return items


def read_question_file(path):
    """The format is:

    # Topic
    [java-01] The question?
    The answer, in as many lines as you like.
    """
    topic = path.stem
    items = []
    lines = path.read_text(encoding="utf-8").splitlines()
    for number, line in enumerate(lines, start=1):
        new_question = re.match(r"\[([\w-]+)\] (.+)", line)
        if new_question:
            items.append({
                "id": new_question.group(1),
                "topic": topic,
                "question": new_question.group(2).strip(),
                "answer": "",
            })
        elif items:
            items[-1]["answer"] += line + "\n"
        elif line.startswith("# "):
            topic = line[2:].strip()
        elif line.strip():
            raise DeckError(f"{path.name}, line {number}: a question must start with an id, like [java-01]")

    for item in items:
        item["answer"] = item["answer"].strip()
        if not item["answer"]:
            raise DeckError(f"{path.name}: [{item['id']}] has no answer")
    return items


def read_problems(path):
    """Read the LeetCode list. A ticked box [x] means that you solved it before."""
    problems = []
    topic = ""
    lines = path.read_text(encoding="utf-8").splitlines()
    for number, line in enumerate(lines, start=1):
        if line.startswith("## "):
            topic = line[3:].strip()
        elif line.startswith("- "):
            found = re.match(r"- \[([ x])\] LC (\d+): (.+) \((Easy|Medium|Hard)\)$", line)
            if not found:
                raise DeckError(f"{path.name}, line {number}: write it like this:  - [ ] LC 1: Two Sum (Easy)")
            box, problem_number, title, level = found.groups()
            problems.append({
                "id": f"lc-{problem_number}",
                "topic": topic,
                "number": int(problem_number),
                "title": title,
                "level": level,
                "solved": box == "x",
                "link": leetcode_link(title),
            })
    check_ids(problems)
    return problems


def find_old_code(folder, problem_number):
    """Find your solutions. The names look like LC_3_longest.java or LC_0039_Combination_Sum.java."""
    folder = Path(folder).expanduser()
    if not folder.is_dir():
        return []
    name = re.compile(rf"LC_0*{problem_number}_.*\.(java|py|cpp|c)$")
    return sorted(path for path in folder.rglob("LC_*") if name.match(path.name))


def read_settings(path):
    try:
        yours = json.loads(path.read_text(encoding="utf-8"))
    except ValueError:
        raise DeckError("settings.json is damaged. Check the commas and the quotes.") from None
    if not isinstance(yours, dict):
        raise DeckError("settings.json must start with { and end with }")

    for name, value in yours.items():
        if name not in NORMAL_SETTINGS:
            raise DeckError(f"settings.json: I do not know {name}")
        if name.endswith("_per_day") and (type(value) is not int or value < 0):
            raise DeckError(f"settings.json: {name} must be a whole number, like 1")
        if name == "code_folder" and not isinstance(value, str):
            raise DeckError("settings.json: code_folder must be a path in quotes")
    return {**NORMAL_SETTINGS, **yours}


def leetcode_link(title):
    """Two Sum II - Input Array Is Sorted  ->  .../two-sum-ii-input-array-is-sorted/"""
    words = re.findall(r"[a-z0-9]+", title.lower())
    return "https://leetcode.com/problems/" + "-".join(words) + "/"


def check_ids(items):
    """Your progress is saved by id, so every id may exist only once."""
    seen = set()
    for item in items:
        if item["id"] in seen:
            raise DeckError(f"The id {item['id']} is used twice. Give one of them a new id.")
        seen.add(item["id"])


# ---------- your progress ----------

def empty_progress():
    """items: when each item comes back.  days: how many items you did on each day."""
    return {"items": {}, "days": {}}


def load_progress(path):
    if not path.exists():
        return empty_progress()
    try:
        progress = json.loads(path.read_text(encoding="utf-8"))
    except ValueError:
        progress = None
    if not isinstance(progress, dict) or "items" not in progress or "days" not in progress:
        raise DeckError(f"{path} is damaged. Repair it, or move it away to start again.")
    return progress


def save_progress(path, progress):
    """Write a new file first, then swap. A crash in the middle cannot damage the old one."""
    new_file = path.with_suffix(".new")
    new_file.write_text(json.dumps(progress, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    os.replace(new_file, path)


def mark(progress, item_id, got_it, today):
    """Save your result and return the day on which the item comes back."""
    record = progress["items"].setdefault(item_id, {"step": 0, "times": 0, "forgot": 0})
    if got_it:
        record["step"] = min(record["step"] + 1, len(STEPS) - 1)
    else:
        record["step"] = 0
        record["forgot"] += 1
    next_day = today + timedelta(days=STEPS[record["step"]])
    record["times"] += 1
    record["last"] = today.isoformat()
    record["next"] = next_day.isoformat()

    day = today.isoformat()
    progress["days"][day] = progress["days"].get(day, 0) + 1
    return next_day


def done_today(items, progress, today):
    count = 0
    for item in items:
        record = progress["items"].get(item["id"])
        if record and record["last"] == today.isoformat():
            count += 1
    return count


def streak(progress, today):
    """How many days in a row you practised. Today counts only once you have done something."""
    day = today
    if day.isoformat() not in progress["days"]:
        day -= timedelta(days=1)
    count = 0
    while day.isoformat() in progress["days"]:
        count += 1
        day -= timedelta(days=1)
    return count


# ---------- choosing for today ----------

def due_items(items, progress, today):
    """Items whose day has come. The one that waits longest comes first."""
    due = []
    for item in items:
        record = progress["items"].get(item["id"])
        if record and date.fromisoformat(record["next"]) <= today:
            due.append(item)
    due.sort(key=lambda item: progress["items"][item["id"]]["next"])
    return due


def new_items(items, progress):
    """Items you never did. The topics take turns, so you never get ten Java questions in a row."""
    waiting = []
    used = {}  # topic -> how many of its items you already did, or are in the list below
    for item in items:
        used.setdefault(item["topic"], 0)
        if item["id"] in progress["items"]:
            used[item["topic"]] += 1
        else:
            waiting.append(item)

    ordered = []
    while waiting:
        item = min(waiting, key=lambda waiting_item: used[waiting_item["topic"]])
        waiting.remove(item)
        ordered.append(item)
        used[item["topic"]] += 1
    return ordered


def choose(items, progress, today, how_many):
    """Pick the items for today: first what is due, then something new.

    With two or more places, one place always stays free for something new.
    Otherwise a full pile of old questions would stop you from ever seeing the rest.
    """
    if how_many <= 0:
        return []
    due = due_items(items, progress, today)
    new = new_items(items, progress)
    places_for_due = how_many
    if new and how_many > 1:
        places_for_due = how_many - 1
    chosen = due[:places_for_due]
    chosen += new[:how_many - len(chosen)]
    return chosen
