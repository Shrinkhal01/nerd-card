# Review

## Phase 1, round 1 (25 December 2026)

I tried to break the program and read all 67 answers again. 54 tests pass after the fixes.

| Found | Fixed by | New rule |
|---|---|---|
| With 1 redo a day, repeats took every place. You would see 6 of 63 old problems until 6 Feb | With one place, old and new take turns day by day. Now it is 22 or 23 | Simulate the real settings over the real time, not only one day |
| Two open windows: the second one deleted the answer of the first | Read the file again before saving | A file that two programs can write must be read again just before writing |
| `install.sh` replaced another program with the name `nerd` | It stops and changes nothing | An installer never replaces what it did not create |
| An answer line like `[x] done` could become a question | An error with the line number | A typing mistake must be loud, never silent |
| Error in a very narrow window, wrong link for a title with an apostrophe | A smallest width, and the apostrophe is removed | Test the smallest size and unusual letters |
| The answer about unchecked exceptions forgot `Error` | Added | Read answers again with fresh eyes. You will learn them by heart |

## Phase 1, round 2 (25 December 2026)

55 tests pass.

| Found | Fixed by | New rule |
|---|---|---|
| 8 programs that save in the same moment damaged the whole progress file | A lock: only one may write at a time | Test "at the same moment" with many writers, not only "one after the other" |

Round 3 was not needed: the same attacks found nothing new.

## Phase 2, the desktop card (25 December 2026)

62 tests pass. The card was also clicked by a script in a copy of the desktop (Chrome, not Übersicht): 14 checks pass.

| Found | Fixed by | New rule |
|---|---|---|
| "Got it" appeared exactly where "Show answer" was. A double-click marked a question as known | "Got it" is on the other side | A button that saves never appears under the mouse |
| The problems below left too little room for the answer | They step aside while you read | Look at the longest text, not the shortest |
| At the smallest size the question disappeared | A larger smallest size | Look at the smallest size too |

## Phase 3, one look for all cards (25 December 2026)

Repo Radar, Contest Clock, Phase Board and Usage Pulse: the old and the new card got the same data. Text and clicks are identical, 16 checks pass.

| Found | Fixed by | New rule |
|---|---|---|
| Titles were grey on four cards and white on one | One colour for all titles | Put things that must match side by side in one picture |
| Grey text on a grey badge was too weak (3.94, the limit is 4.5) | A lighter grey | Calculate the contrast, do not trust the eye |

## Known limits

- 1 redo a day shows 22 or 23 of the 63 old problems until 6 Feb. For more, set `redo_per_day` to 2 (about 45).
- If you forget a quarter of the questions, you have seen about 55 of 67 by 6 Feb, not all.
- The card was not tested inside Übersicht itself. That is the first check on the Mac.
