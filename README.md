# Advent of Code 2026

Python solutions, test assertions, and algorithmic complexity notes for [Advent of Code 2026](https://adventofcode.com/2026).

**Progress:** ⭐ 4/24 stars

## Solutions & Complexity

| Day | Part 1 | Part 2 | Time Complexity | Approach |
| :--- | :---: | :---: | :---: | :--- |
| [Day 01](./day01) | ⭐ | ⭐ | $O(n \log n)$ | Frequency map + sorting |
| [Day 02](./day02) | ⭐ | ⭐ | $O(n)$ | Circular scan + counting sort |
| [Day 03](./day03) | ⭐ | ⭐ | $O(n^2)$ | Pairwise corner vectors + set deduplication |
| Day 04 | — | — | — | — |
| Day 05 | — | — | — | — |
| Day 06 | — | — | — | — |
| Day 07 | — | — | — | — |
| Day 08 | — | — | — | — |
| Day 09 | — | — | — | — |
| Day 10 | — | — | — | — |
| Day 11 | — | — | — | — |
| Day 12 | — | — | — | — |

## Notes

* **Day 01:** Builds a frequency dictionary in a single pass over the input and sorts entries by count to compute the product of the top and bottom three values.
* **Day 02:** Computes forward circular step distances with explicit wrap-around handling in linear time for Part 1, and orders character frequencies into `"rvbgyo"` before re-evaluating distance for Part 2, verified against unit assertions.
* **Day 03:** Counts axis-aligned squares in Part 1 and all squares (including rotated orientations) in Part 2 by deriving 90° rotated corner offsets from pairwise `#` point deltas and deduplicating sorted 4-corner tuples in a set ($O(n^2)$ over $n$ `#` positions), verified against unit test grids.

---