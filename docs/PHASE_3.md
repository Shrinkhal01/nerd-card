# Phase 3: one look for all desktop cards

Prediction (written at start):
<!-- You: which card will you look at most? Write one line. -->

What it does: gives Repo Radar, Contest Clock, Phase Board and Usage Pulse the same Ubuntu look as the NERD card.

Flow: only the style text at the top of each `index.jsx` changes -> what the cards do stays the same (because the program code below it is untouched)

## Decisions
| Used | Why | Rejected alternative | Number that justified it |
|---|---|---|---|
| Each card keeps its own copy of the style | Each card is its own repository and must work alone | One shared style file | 5 repositories |
| Orange only for "do something" | The eye finds the important thing first | Orange everywhere | 1 main colour |
| Compare old and new with the same data | Proves that only the look changed | Looking at it once | 4 cards, 0 differences in the text |
| Calculate the contrast | Small grey text must stay readable | Judge by eye | At least 4.5 to 1 |

## Worked example (real numbers from my own data)

Contrast = (lighter + 0.05) / (darker + 0.05), with the brightness of each colour from 0 to 1.

1. Grey text `#888888` has brightness 0.246, the card `#1E1E1E` has 0.013
2. (0.246 + 0.05) / (0.013 + 0.05) = 4.7, so it is readable (limit 4.5)
3. The same grey on the badge `#2C2C2C` gives only 3.9, so the badge got the lighter grey `#C5C5C5`

## My image + acronym

Four houses in one street. Each family keeps its own rooms (the code), but all houses get the same paint, door and number plate.

**CCF** = **C**olours, **C**orners, **F**ont.

## What breaks / limits

- If you change a colour, you must change it in 5 files.
- NERD and Usage Pulse have the same place on the desktop. Show one, or move one.
- Without the Ubuntu fonts the cards use the normal Mac font.

## What I wrote by hand
<!-- You: see "Your work", point 2. -->

## Prediction vs result
<!-- You: after one week. -->

## Still unclear
<!-- You: write what you could not explain. -->

## Pipeline (whole project, as of commit `<hash>`)
<!-- You: from memory, with the code closed. -->

## Your work

1. **Read** the `className` text at the top of `index.jsx` in `nerd-card`.
2. **Change by hand** one colour, for example the orange `#E95420`, save, and watch the card change on the desktop. Then take it back with `git restore .`
3. **Prepare to answer:**
   - How do you prove that a new design did not break anything?
   - Why is there no shared style file?
   - What does a contrast of 4.5 to 1 mean?
