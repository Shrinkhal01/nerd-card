# Phase 2: the desktop card

Prediction (written at start):
<!-- You: will you practise more with the card or with the terminal? Write one line. -->

What it does: shows the open question and the LeetCode problem of the day on the Mac desktop.

Flow: Übersicht runs `card.py` every 5 minutes (because a new day may have started) -> `card.py` prints JSON (because a drawing program cannot read Python objects) -> `index.jsx` draws it -> your click runs `card.py answer java-01 y` (because only Python writes the progress file)

## Decisions
| Used | Why | Rejected alternative | Number that justified it |
|---|---|---|---|
| Übersicht | Your other cards already use it | An app of its own | 0 new programs to install |
| The card only draws, Python thinks | Python is easy to test | Rules in JavaScript | 7 tests for `card.py`, none needs a screen |
| One question at a time | You must answer before you see the next one | A list of all 5 | 1 open question, 1 choice |
| The same progress file as the terminal | You can switch at any time | A second file | 8 programs wrote at once: 40 of 40 answers saved |
| "Got it" on the right | A double-click on "Show answer" must not save | Both on the left | 0 answers saved after a double-click |

## Worked example (real numbers from my own data)

You click "Got it" on `db-01` on 25 Dec:

1. The card runs `card.py answer db-01 y`
2. `card.py` prints `{"left": 5, "message": "Back in 3 days, 28 Dec.", "question": {"id": "dsa-01", ...}, ...}`
3. The number changes from 6 to 5, and the DSA question appears

## My image + acronym

A restaurant. The card is the **waiter**: it carries your order and shows the plate, but it never cooks. `card.py` is the **window** to the kitchen. `deck.py` is the **cook**.

**WWC** = **W**aiter, **W**indow, **C**ook.

## What breaks / limits

- It works only on a Mac with Übersicht. On Ubuntu use the terminal command.
- After midnight the new day appears within 5 minutes.
- Without the Ubuntu fonts the card uses the normal Mac font.

## What I wrote by hand
<!-- You: see "Your work", point 2. -->

## Prediction vs result
<!-- You: after one week. -->

## Still unclear
<!-- You: write what you could not explain. -->

## Pipeline (whole project, as of commit `<hash>`)
<!-- You: from memory, with the code closed. -->

## Your work

1. **Read** `card.py` (60 lines), then only the part "the whole card" in `index.jsx`.
2. **Write by hand** `what_is_open()` in `card.py`. Run `python3 -m unittest`.
3. **Prepare to answer:**
   - What happens between your click on "Got it" and the next question? Name each file.
   - Why does the card check that the id exists before it saves?
   - Why does the card not write `progress.json` itself?
   - What happens if you double-click "Got it"?
