#!/usr/bin/env python3
"""The data for the desktop card. The card runs this file and draws what it prints.

python3 card.py                   what is open today
python3 card.py answer java-01 y  save an answer (y = got it, n = forgot), then the same
"""
import json
import sys
from datetime import date

import deck
import nerd


def first(items):
    return items[0] if items else None


def what_is_open(session, message=""):
    questions, redo, new = session.plan()
    return {
        "left": len(questions) + len(redo) + len(new),
        "streak": deck.streak(session.progress, session.today),
        "question": first(questions),
        "redo": first(redo),
        "new": first(new),
        "topics": session.topics(),
        "message": message,
    }


def save_answer(session, arguments):
    """arguments is ["java-01", "y"]. Returns the message for the card."""
    if len(arguments) != 2 or arguments[1] not in ("y", "n"):
        raise deck.DeckError("Use it like this: card.py answer java-01 y")
    item_id, key = arguments
    known_ids = [item["id"] for item in session.questions + session.problems]
    if item_id not in known_ids:
        raise deck.DeckError(f"I do not know {item_id}")
    return session.answer(item_id, key == "y")


def main(arguments, home=nerd.HOME, today=None):
    try:
        session = nerd.Session(home, today or date.today())
        if not arguments:
            result = what_is_open(session)
        elif arguments[0] == "answer":
            message = save_answer(session, arguments[1:])
            result = what_is_open(session, message)
        else:
            raise deck.DeckError(f"I do not know the command {arguments[0]}")
    except (deck.DeckError, OSError) as problem:
        result = {"error": str(problem)}
    print(json.dumps(result))


if __name__ == "__main__":
    main(sys.argv[1:])
