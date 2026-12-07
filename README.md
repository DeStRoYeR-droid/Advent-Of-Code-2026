# Advent of Code 2026 — Solutions

My solutions to [Advent of Code](https://adventofcode.com/), the yearly set of programming puzzles that run through December.

Using advent of code to actually learn rust alongside improving my python abilities as well.

<span>
<center>

![Language](https://img.shields.io/badge/language-Python-yellow)
![Language](https://img.shields.io/badge/language-Rust-orange)
![Stars](https://img.shields.io/badge/stars-0%2F24-gold)
![Last Commit](https://img.shields.io/github/last-commit/DeStRoYeR-droid/advent-of-code-2026)

</center>
</span>

---

## Repository Structure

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

## Setup
 
**Python:** Python 3.8 or newer (the solutions use the `:=` walrus operator).
 
**Rust:** install the toolchain with [rustup](https://rustup.rs/):
 
```bash
curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh
rustup default stable
rustc --version
```
 
Then clone the repo:
 
```bash
git clone https://github.com/DeStRoYeR-droid/advent-of-code.git
cd advent-of-code
```

---

## Running a Solution

```bash
# Clone the repo
git clone https://github.com/DeStRoYeR-droid/advent-of-code.git
cd advent-of-code

# Put your puzzle input in the day's folder as input.txt, then run
python 2026/day01/solution.py
cd 2026/day01
rustc -O solution.rs -o solution && ./solution

```


---

## Progress

| Day | Puzzle | Part 1 | Part 2 | Python Solution | Rust Solution | Key Idea |
|:---:|:-------|:------:|:------:|:--------:|:---------|:------:|
| 01 | [Dusty Shed](https://adventofcode.com/2026/day/1) | ✅ | ✅ | ✅ [Solution file - Python - Day 1](Day-01/solution.py) | ✅ [Solution file - Rust - Day 1](Day-01/solution.rs) | Hashmap + Heap |
| 02 | [Fulminating Farmland](https://adventofcode.com/2026/day/2) | | | | |Adjacency graph for distance|
| 03 | [Foggy Forest](https://adventofcode.com/2026/day/3)| | | | | Finding corresponding points for a given pair of points|
| 04 | [Perilious Pier](https://adventofcode.com/2026/day/4)| | | | |Shortest subsequence length that satisfies the pattern|
| 05 | [Rhythmic Factory](https://adventofcode.com/2026/day/5)| | | | | Memoisation DP |
| 06 | [Obscured Airfield](https://adventofcode.com/2026/day/6) | ✅ | ✅| [Solution file - Python - Day 6](Day-06/solution.py)| ❌| BFS from the points |
| 07 | [Lava Flows](https://adventofcode.com/2026/day/7) | ✅ | ✅| [Solution file - Python - Day 7](Day-07/solution.py)|❌ | Solution to linear equations|



**Legend:** ✅ solved · 🔄 in progress · ❌ not attempted


---

## 🔒 A Note on Inputs

The AoC creator asks that puzzle inputs and puzzle text not be shared publicly, so **`input.txt` files are not committed**. They're excluded via `.gitignore`:

```gitignore
**/input.txt
```

To run these solutions, use your own input from [adventofcode.com](https://adventofcode.com/).

---

## 🙏 Acknowledgements

All puzzles are created by [Eric Wastl](https://was.tl/). If you enjoy Advent of Code, consider [supporting it](https://adventofcode.com/support).

---

<p align="center">
  Made by <a href="https://github.com/DeStRoYeR-droid">Immanuel Vivek Tirkey</a> · Just Another Human
</p>