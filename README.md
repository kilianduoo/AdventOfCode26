<div align="center">
  <img src="assets/christmas-banner.gif" alt="Advent of Code 2026 — animated winter banner" width="880">

  <br>

  ![Python](https://img.shields.io/badge/Python-3.10%2B-326d9a?style=flat-square&logo=python&logoColor=white)
  ![Year](https://img.shields.io/badge/Advent_of_Code-2026-214e42?style=flat-square)
  ![Stars](https://img.shields.io/badge/Stars-3-efc477?style=flat-square&logo=adventofcode&logoColor=white)

  *A collection of my daily Advent of Code solutions in Python.*

  [Event website](https://adventofcode.com/2026) · [Solutions](solutions/) · [How to run](#getting-started)
</div>

## 🎄 Winter progress

| Day | Part 1 | Part 2 | Solution |
|:---:|:---:|:---:|:---:|
| 01 | ⭐ | ⭐ | [day01.py](solutions/day01.py) |
| 02 | ⭐ | ◇ | [day02.py](solutions/day02.py) |

⭐ Completed on Advent of Code · ◇ Not yet confirmed

Update the star count in the badge and the table as you earn stars.

## ❄️ Repository structure

```text
advent-of-code-2026/
├── assets/           # Animated Christmas banner
├── inputs/           # Local puzzle inputs (not tracked by Git)
├── solutions/        # Daily Python solutions
├── utils/            # Shared input reader
├── tests/            # Example-based tests
├── tools/            # Banner generator and day template generator
└── README.md
```

## 🧣 Getting started

Requires Python 3.10 or later. No third-party dependencies are required for the solutions.

1. Save your personal puzzle input in `inputs/day01.txt`, `inputs/day02.txt`, etc.
2. From the repository root, run:

```bash
python3 -m solutions.day01
python3 -m solutions.day02
```

Create a new day without overwriting existing files:

```bash
python3 tools/new_day.py 3
```

Run the tests:

```bash
python3 -m unittest discover -s tests -v
```

The included example-based tests check the algorithms, not your personal puzzle answers.

## 🎁 About

This repository is a small learning project for practicing Python, algorithms and problem solving. Each daily solution follows the same structure: input, part one, part two and main.

Puzzle inputs and puzzle descriptions are not included. Get your personal input from the [official Advent of Code website](https://adventofcode.com/2026).

<sub>Optional: regenerate the animated banner with <code>python3 tools/make_banner.py</code> (requires Pillow 10.1+).</sub>

---

<div align="center">
  <strong>✦ Happy coding & happy holidays! ✦</strong>
</div>
