# Quicksort Algorithm: Implementation, Analysis, and Randomization

## Overview
This project implements and analyzes the Quicksort algorithm, including both deterministic and randomized versions. The goal is to evaluate their performance under different input conditions and understand how randomization improves algorithm efficiency.

---

## Features
- Deterministic Quicksort implementation (fixed pivot)
- Randomized Quicksort implementation (random pivot)
- Performance comparison on:
  - Random input
  - Sorted input
  - Reverse-sorted input
- Empirical runtime measurement
- Graphical visualization of results

---

## Files Included
- `quicksort.py` – Python implementation of both algorithms
- `quicksort_runtime_graph.png` – Performance comparison graph
- `report.pdf` – Detailed analysis and findings (APA format)

---

## Requirements
- Python 3.x

No external libraries are required (uses built-in modules only).

---

## How to Run
1. Open a terminal in the project directory  
2. Run the script:

```bash
python3 quicksort.py
```
## Output
The program generates arrays of different sizes (1000, 5000, 10000) and evaluates both deterministic and randomized Quicksort on random, sorted, and reverse-sorted inputs. It prints the execution time for each case directly to the console.

---

## Key Findings
- Deterministic Quicksort performs efficiently on random input data.
- Deterministic Quicksort exhibits significant slowdown on sorted and reverse-sorted inputs due to poor pivot selection.
- Randomized Quicksort maintains consistent performance across all input types.
- Randomization effectively reduces the likelihood of worst-case \(O(n^2)\) behavior.
- The performance gap between deterministic and randomized versions increases with larger input sizes.

---

## Notes
- The recursion limit is increased in the code to handle worst-case recursion depth.
- Execution times may vary slightly depending on system performance and environment.
- The results confirm theoretical expectations of Quicksort’s time complexity.
