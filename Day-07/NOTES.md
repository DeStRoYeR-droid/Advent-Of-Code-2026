# Day 07 — Lava Flows

**Link:** https://adventofcode.com/2026/day/7
**Tags:** linear-quation

---

## Problem in My Own Words
Given in each line is one of three types of descriptions -
- {Point A} is at {x_cor},{y_cor}
- {Point A} is {x_cor},{y_cor} from {Point B}
- {Point A} is between {Point B} and {Point C}

Given a point name, where does it lie on the x-y axis.

- **Input:** The descriptive lines
- **Part 1 asks:** Where one variable is
- **Part 2 asks:** Where another variable is

---

## Approach

- {Point A} is at {x_cor},{y_cor} $\rightarrow$ A = (x, y)
- {Point A} is {x_cor},{y_cor} from {Point B} $\rightarrow$ A = ($B_x$ - x, $B_y$ - y)
- {Point A} is between {Point B} and {Point C} $\rightarrow$ A = ($\frac{B_x + C_x}{2}$, $\frac{B_y + C_y}{2}$)

Thus reducing the problem to a set of linear equations.

### Complexity
| | Time | Space |
|:--|:--:|:--:|
| Part 1 | $O(n + k)$  | $O(n + k)$ |
| Part 2 | $O(n \times k \times min(n, k))$ | $O(n \times k)$ |

If part 1 is done via dfs, then it takes `n + k` time and space else solving via linear equations takes the same time as part 2.

---

## Python Notes
- Numpy is a god-sent.

## Rust Notes
