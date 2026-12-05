# 🎄 Advent of Code — Solutions

My solutions to [Advent of Code](https://adventofcode.com/), the yearly set of programming puzzles that run through December.

Using advent of code to actually learn rust alongside improving my python abilities as well.

<span>

![Language](https://img.shields.io/badge/language-Python-blue)
![Stars](https://img.shields.io/badge/stars-0%2F24-yellow)
![Last Commit](https://img.shields.io/github/last-commit/DeStRoYeR-droid/advent-of-code-2026)

</span>

---

## 📁 Repository Structure

```
advent-of-code/
├── 2026/
│   ├── day01/
│   │   ├── solution.py      # Part 1 + Part 2
|   |   ├── solution.rs      # Part 1 + Part 2
│   │   ├── input.txt        # Example input from the puzzle text (not in the repo as it is ignored)
│   │   └── NOTES.md         # Approach, complexity, gotchas (optional)
│   ├── day02/
│   └── ...
├── utils/                   # Shared helpers (parsing, grids, graphs)
├── .gitignore
└── README.md
```

---

## 🚀 Running a Solution

```bash
# Clone the repo
git clone https://github.com/DeStRoYeR-droid/advent-of-code.git
cd advent-of-code

# Put your puzzle input in the day's folder as input.txt, then run
python 2026/day01/solution.py
```

Each solution reads `input.txt` from its own folder by default. Pass a path to run it on another file:

```bash
python 2026/day01/solution.py 2026/day01/sample.txt
```

---

## 📊 Progress — 2026

| Day | Puzzle | Part 1 | Part 2 | Python Solution | Rust Solution | Key Idea |
|:---:|:-------|:------:|:------:|:--------:|:---------|:------:|
| 01 | [Dusty Shed](https://adventofcode.com/2026/day/1) | ⭐ | ⭐ | ✅ [Python](2026/Day-01/solution.py) |  |  |


**Legend:** ⭐ solved · 🔄 in progress · ❌ not attempted

---

## 🧠 Approach

For each puzzle I try to:

1. **Read the input format carefully.** Most bugs come from parsing.
2. **Solve Part 1 directly**, then refactor when Part 2 changes the problem.
3. **Note the complexity.** Part 2 often breaks brute force, so I write down the time and space cost of the final approach.
4. **Record the core technique** (BFS/Dijkstra, DP, interval merging, cycle detection, simulation, number theory, etc.) in the Key Idea column so the repo doubles as a pattern reference.

---

## 🔒 A Note on Inputs

The AoC creator asks that puzzle inputs and puzzle text not be shared publicly, so **`input.txt` files are not committed**. They're excluded via `.gitignore`:

```gitignore
**/input.txt
```

To run these solutions, use your own input from [adventofcode.com](https://adventofcode.com/).

---

## 📅 Other Years

| Year | Stars | Folder |
|:----:|:-----:|:------:|
| 2026 | 0 | [2026/](2026/) |

---

## 🙏 Acknowledgements

All puzzles are created by [Eric Wastl](https://was.tl/). If you enjoy Advent of Code, consider [supporting it](https://adventofcode.com/support).

---

<p align="center">
  Made by <a href="https://github.com/DeStRoYeR-droid">Immanuel Vivek Tirkey</a> · Just Another Human
</p>