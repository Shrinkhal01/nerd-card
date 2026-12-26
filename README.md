# NERD

**N**ew · **E**xplain · **R**edo · **D**ate

Here, a nerd is not a type of person. It is four small steps that anyone can do in ten minutes a day.

Ten minutes of interview practice a day, on your Mac desktop or in the terminal. Works offline, without an account and without AI.

![The desktop card: the question, the answer, and the end of the day](assets/card.png)

- **N**ew: solve one new problem of the Blind 75, a well-known interview list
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

Say the answer aloud, click **Show answer**, then **Got it** or **Forgot**. Click the problem to open it. **Idea** shows how to solve it. Drag the top to move the card.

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

**Problems** are in `problems.md`: the Blind 75, each with its key idea. The most useful one of each topic comes first. Tick the box of a problem that you have solved before:

```
- [x] LC 3: Longest Substring Without Repeating Characters (Medium)
  Idea: Grow to the right. When a letter repeats, move the left side past its last place. O(n) time.
```

6 of them cost money on LeetCode. These have a `Link:` line to a free page. More problems are in `more-problems.md`: move a line to `problems.md` to practise it.

**How many a day** is in `settings.json`. `new_per_day` is 0 at the start. Set it to 1 when you have time for new problems. `code_folder` is where your old solutions are, with names like `LC_3_longest.java`.

**Private:** your progress (`progress.json`) and questions about your own work (`questions/my-projects.txt`) stay on your computer. Git ignores both.

## Tests

```bash
python3 -m unittest
```

MIT License
