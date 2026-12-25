# Phase 1: the `nerd` command

Prediction (written at start):
<!-- You: before the first week, write how many of the 5 questions a day you will know. Example: 3 of 5 -->

What it does: asks 5 interview questions and 1 old LeetCode problem a day, and remembers when each one must come back.

Flow: question files -> `deck.py` picks today's items (because old dates come first) -> `nerd.py` shows them (because the screen and the thinking are separate) -> your y or n -> `progress.json` (because tomorrow's plan needs it)

## Decisions
| Used | Why | Rejected alternative | Number that justified it |
|---|---|---|---|
| 5 questions a day | Most of the 67 are seen before 6 Feb | 1 or 3 a day | Simulated: if you forget nothing you see all 67 in 38 days, if you forget a quarter about 55 |
| Steps 1, 3, 7, 21, 60 days | Each success makes the gap 2 to 3 times longer | The same gap for everything | 5 fixed numbers, no formula to explain |
| Text files | You can edit them in any editor, and they work without AI | A database | 67 questions are only a few pages of text |
| Only the Python standard library | Nothing to install, nothing that breaks later | A terminal library | 0 packages |
| Progress saved after every answer | Closing the window loses nothing | Saving at the end | At most 1 answer can be lost |
| New problems off | GATE comes first | 1 new a day from now | CS papers are on 6 and 7 Feb |

## Worked example (real numbers from my own data)

Question `db-01` (ACID), started on 25 Dec:

| Day | Answer | Step | Comes back |
|---|---|---|---|
| 25 Dec | got it | 0 -> 1 | in 3 days, 28 Dec |
| 28 Dec | got it | 1 -> 2 | in 7 days, 4 Jan |
| 4 Jan | forgot | 2 -> 0 | tomorrow, 5 Jan |
| 5 Jan | got it | 0 -> 1 | in 3 days, 8 Jan |

## My image + acronym

A post box with five slots: 1, 3, 7, 21 and 60 days. "Got it" moves the letter one slot to the right. "Forgot" throws it back into the first slot.

**NERD** = **N**ew, **E**xplain, **R**edo, **D**ate.

## What breaks / limits

- The program believes you. If you press `y` too early, the question goes away for too long.
- The answers are short. They are good for remembering, not for learning a topic for the first time.
- "Show my old code" finds files by their number. LC 26, 81 and 232 (in `more-problems.md`) have no number in the file name.
- LeetCode links are made from the title. If LeetCode renames a problem, the link breaks.
- `progress.json` and `questions/my-projects.txt` are private, so GitHub has no copy of them.

## What I wrote by hand
<!-- You: see "Your work", points 2 and 3. -->

## Prediction vs result
<!-- You: after one week, compare your prediction with `nerd stats`. -->

## Still unclear
<!-- You: write what you could not explain. -->

## Pipeline (whole project, as of commit `<hash>`)
<!-- You: from memory, with the code closed. One line for each stage, with the file and function. -->

## Your work

1. **Read** `deck.py` from the top. It is the whole brain. Then read `practise()` in `nerd.py`.
2. **Write by hand** `mark()`: it gets `got_it` and gives back the next date. Run `python3 -m unittest`.
3. **Write by hand** `choose()`: it picks today's items and lets the topics take turns. Run the tests again.
4. **Prepare to answer:**
   - Why does "forgot" go back to the start, and not only one step?
   - Why is the file first written as `progress.new` and then renamed?
   - Why are `deck.py` and `nerd.py` two files?
   - What is the complexity of choosing today's items?
