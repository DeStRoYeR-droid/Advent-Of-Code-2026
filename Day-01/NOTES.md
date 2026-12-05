# Day 01 — Dusty Shed

**Link:** https://adventofcode.com/2026/day/1
**Tags:** hashmap, heap

---

## Problem in My Own Words
From the list of integers, we need the product of the `k` most frequent and least frequent numbers.

- **Input:** List of numbers
- **Part 1:** Product of 3 most frequent numbers
- **Part 2:** Product of 3 least frequent numbers

---

## Approach
Throw the elements in a hashmap in the form of (key, frequency). Then throw these in the heap in the for (frequency, key). 

### Part 1
Retreive the top 3 from the the heap, multiply the keys and return the value.

### Part 2
Retrieve the bottom 3 (using min-heap), multiply the keys and return the value

### Complexity
| | Time | Space |
|:--|:--:|:--:|
| Part 1 | O($$n \times log(n) $$) | O(n) |
| Part 2 | O($$n \times log(n) $$) | O(n) |

