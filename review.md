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

## Blind 75 (26 December 2026)

68 tests pass. The card was clicked by a script again: 17 checks pass. All 6 free links were opened.

53 of the 75 ideas were programmed exactly as written and compared with a slow, certain solution: 69,200 random cases, 0 differences. 14 ideas were broken on purpose, and the test noticed all 14. The other 22 are simple standard ideas and were only read again.

| Found | Fixed by | New rule |
|---|---|---|
| 3 pushes were rejected, because GitHub had commits that the Mac did not have | `git pull --rebase` first | Compare with GitHub before changing files, not only with the Mac |
| The check of the ideas was so fast that it looked wrong | Broken ideas on purpose | A test must be able to fail. Prove it once |
| "Starts before the last one ends" was wrong for intervals that only touch | "Before or at the last end" | Look at the border: equal, empty, one element |
| An open idea cut off the question, and nothing showed it | The fade appears | Open everything at the same time and look |

## Known limits

- 1 redo a day shows 22 or 23 of the 26 solved Blind 75 problems until 6 Feb. With `redo_per_day` 2 you see all 26 by about 19 Jan.
- If you forget a quarter of the questions, you have seen about 55 of 67 by 6 Feb, not all.
- The card was not tested inside Übersicht itself. That is the first check on the Mac.
