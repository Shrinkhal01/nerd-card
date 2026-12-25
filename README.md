# NERD

Ten minutes of interview practice a day, on your Mac desktop or in the terminal. Works offline, without an account and without AI.

![The desktop card: the question, the answer, and the end of the day](assets/card.png)

- **N**ew: solve one new LeetCode problem
- **E**xplain: say the answer to a question aloud, then compare
- **R**edo: solve an old problem again from a blank page
- **D**ate: what you know comes back after 3, 7, 21 and 60 days. What you forgot comes back tomorrow

## Install

You need Python 3.9 or newer, on macOS or Linux.

```bash
git clone https://github.com/Shrinkhal01/nerd-card.git
cd nerd-card
bash install.sh
```

**The desktop card** (macOS) also needs [Übersicht](https://tracesof.net/uebersicht/):

```bash
brew install --cask ubersicht font-ubuntu font-ubuntu-mono
bash install-card.sh
```

Say the answer aloud, click **Show answer**, then **Got it** or **Forgot**. Click the problem to open it on LeetCode. Drag the top to move the card.

## Use the terminal

![One question in the terminal](assets/nerd.png)

| Command | What it does |
|---|---|
| `nerd` | practise what is planned for today |
| `nerd today` | show the plan and change nothing |
| `nerd more` | extra questions when today is done |
| `nerd stats` | how much you know in each topic |

## Make it yours

**Questions** are text files in `questions/`, one file for each topic:

```
# Java

[java-01] What is the difference between == and equals()?
== asks: is it the same object? equals() asks: is the content the same?
```

**Problems** are lines in `problems.md`. A ticked box means "solved before":

```
- [x] LC 3: Longest Substring Without Repeating Characters (Medium)
```

**How many a day** is in `settings.json`. `new_per_day` is 0 at the start. Set it to 1 when you have time for new problems. `code_folder` is where your old solutions are, with names like `LC_3_longest.java`.

**Private:** your progress (`progress.json`) and questions about your own work (`questions/my-projects.txt`) stay on your computer. Git ignores both.

## Tests

```bash
python3 -m unittest
```

MIT License
