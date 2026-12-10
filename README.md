<a name="top"></a>

<div align="center">

<img src=".github/banner.svg" alt="Advent of Code 2026 Banner" width="100%" />

<br />

[![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Advent of Code](https://img.shields.io/badge/Advent%20of%20Code-2026-0f0f23?style=for-the-badge&logo=adventofcode&logoColor=00cc66)](https://adventofcode.com/2026)
[![Stars Earned](https://img.shields.io/badge/Stars-8%20%E2%AD%90-ffd700?style=for-the-badge&labelColor=0f0f23)](#solutions)
[![Last Commit](https://img.shields.io/github/last-commit/rishav-netizen/AdventOfCode2026?style=for-the-badge&color=00cc66&labelColor=0f0f23)](https://github.com/rishav-netizen/AdventOfCode2026/commits/main)
[![Repo Size](https://img.shields.io/github/repo-size/rishav-netizen/AdventOfCode2026?style=for-the-badge&color=4cc9f0&labelColor=0f0f23)](https://github.com/rishav-netizen/AdventOfCode2026)

<br />

**Quick Navigation**

[✨ Solutions](#solutions) • [📝 Puzzle Notes](#notes) • [📁 Structure](#structure) • [🚀 Run Locally](#run)

</div>

---

Welcome to my **Advent of Code 2026** repository! This repo holds my clean, dependency-free Python solutions, complexity breakdowns, and quick-run commands as I work through the puzzles day by day.

| ⭐ Stars Collected | 📅 Days Completed | 🐍 Language | 📦 External Dependencies |
| :---: | :---: | :---: | :---: |
| **8** | **4** (`Day 01` – `Day 04`) | **Python 3.11+** | **None (Stdlib Only)** |

---

<a name="solutions"></a>

## ✨ Solutions Matrix

| Day | Focus | Key Techniques | Time | Space | Stars | Links |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: |
| **Day 01** | Frequency Analysis & Extremum Products | `Hash Map` `Sorting` | `O(N + U log U)` | `O(U)` | ⭐⭐ | [Part 1](./Day1/part1/main.py) · [Part 2](./Day1/part2/main.py) · [Input](./Day1/input.txt) |
| **Day 02** | Cyclic Ring Walk & Greedy Path Score | `Modular Math` `Greedy` | `O(N)` | `O(N)` | ⭐⭐ | [Part 1](./Day2/part1/main.py) · [Part 2](./Day2/part2/main.py) · [Input](./Day2/input.txt) |
| **Day 03** | 2D Grid Square Counting (Axis & Rotated) | `2D Grid` `Geometry` | `O(N^3)` / `O(N^4)` | `O(N^2)` | ⭐⭐ | [Part 1](./Day3/part1/main.py) · [Part 2](./Day3/part2/main.py) · [Map](./Day3/map.txt) |
| **Day 04** | Wildcard Barcode Period Detection | `Strings` `Periodicity` | `O(N^2)` | `O(N)` | ⭐⭐ | [Part 1](./Day4/part1/main.py) · [Part 2](./Day4/part2/main.py) · [Input](./Day4/input.txt) |

> **Legend:** `⭐` Completed &nbsp;|&nbsp; `🚧` In Progress &nbsp;|&nbsp; `⬜` Pending &nbsp;&nbsp;•&nbsp;&nbsp; `N` = input size / grid side, `U` = unique elements

---

<a name="notes"></a>

## 📝 Puzzle Breakdowns

Click any day below to inspect the core algorithm, takeaways, and complexity notes:

<details>
<summary><strong>🎄 Day 01 — Frequency Analysis & Extremum Products</strong> &nbsp;<code>Hash Map</code> <code>Sorting</code> &nbsp;⭐⭐</summary>

<br />

- **Problem Core:** Parse a stream of integers (`2,012` lines in `input.txt`), count how frequently each number occurs, and compute:
  - **Part 1:** Product of the **3 most frequent** numbers.
  - **Part 2:** Product of the **3 least frequent** numbers.
- **Approach:** Build a frequency dictionary `freq[num]`, sort `(num, count)` pairs in descending order by frequency, then slice the first 3 keys and last 3 keys (`[-1:-4:-1]`) to compute each product.
- **Complexity:** `O(N + U log U)` time and `O(U)` space for `N` lines and `U` unique numbers.
- **Solutions:** [Day1/part1/main.py](./Day1/part1/main.py) • [Day1/part2/main.py](./Day1/part2/main.py)

</details>

<details>
<summary><strong>🌈 Day 02 — Cyclic Ring Walk & Greedy Path Maximization</strong> &nbsp;<code>Modular Arithmetic</code> <code>Greedy</code> &nbsp;⭐⭐</summary>

<br />

- **Problem Core:** Traverse a 6-node cyclic color wheel starting at `r` (`0`), where staying on the current color takes a full loop of `6` steps:

  ```text
    r (0) ──▶ o (1) ──▶ y (2)
      ▲                   │
      │                   ▼
    v (5) ◀── b (4) ◀── g (3)
  ```

- **Part 1:** Walk the path character by character, summing forward modular distances `(nxt - cur) % 6` (using `6` whenever `distance == 0`).
- **Part 2:** Count each color's occurrences and construct the highest-scoring permutation using the greedy priority order `"rvbgyo"`, then score the resulting stream with `calculate_score()`.
- **Complexity:** `O(N)` time and `O(N)` space for a path of length `N`.
- **Solutions:** [Day2/part1/main.py](./Day2/part1/main.py) • [Day2/part2/main.py](./Day2/part2/main.py)

</details>

<details>
<summary><strong>🟦 Day 03 — 2D Grid Square Counting (Axis-Aligned & Rotated)</strong> &nbsp;<code>2D Grid</code> <code>Geometry</code> &nbsp;⭐⭐</summary>

<br />

- **Problem Core:** Given a `141 × 141` grid (`map.txt`) containing `#` markers, count all squares formed by 4 `#` vertices:
  - **Part 1:** Count **axis-aligned** squares by storing `#` positions in a transposed `width × height` lookup matrix and checking `(x, y)`, `(x + side, y)`, `(x, y + side)`, and `(x + side, y + side)`.
  - **Part 2:** Count **all squares (axis-aligned and rotated)** inscribed within each `side × side` bounding box by sweeping `rotation` from `0` to `side - 1` along the 4 edges.
- **Complexity:** `O(N^3)` time (Part 1), `O(N^4)` time (Part 2), and `O(N^2)` space for an `N × N` grid.
- **Solutions:** [Day3/part1/main.py](./Day3/part1/main.py) • [Day3/part2/main.py](./Day3/part2/main.py)

</details>

<details>
<summary><strong>🏷️ Day 04 — Wildcard Barcode Period Detection</strong> &nbsp;<code>Strings</code> <code>Periodicity</code> &nbsp;⭐⭐</summary>

<br />

- **Problem Core:** Given barcode strings containing `?` wildcards (`4,015` lines in `input.txt`), find the smallest repeating period `length` such that every residue class `offset mod length` contains at most one distinct non-`?` character:
  - **Part 1:** Evaluate `instructions(line)` independently on each barcode line and sum the shortest valid period lengths.
  - **Part 2:** Concatenate all stripped lines into a single combined `barcode` string and find its shortest repeating period.
- **Complexity:** `O(L^2)` worst-case time per string of length `L` (`O(sum(L_i^2))` for Part 1, `O(M^2)` worst-case for Part 2 across total length `M`) and `O(N)` space.
- **Solutions:** [Day4/part1/main.py](./Day4/part1/main.py) • [Day4/part2/main.py](./Day4/part2/main.py)

</details>

---

<a name="structure"></a>

## 📁 Repository Structure

Every day follows a clean, self-contained layout with shared input and isolated `part1` / `part2` entry points:

```text
AdventOfCode2026/
├── .github/
│   └── banner.svg          # Custom AoC hero banner
├── Day1/
│   ├── input.txt           # Puzzle input for Day 1
│   ├── part1/
│   │   └── main.py         # Part 1 solution
│   └── part2/
│       └── main.py         # Part 2 solution
├── Day2/
│   ├── input.txt           # Puzzle input for Day 2
│   ├── part1/
│   │   └── main.py         # Part 1 solution
│   └── part2/
│       └── main.py         # Part 2 solution
├── Day3/
│   ├── map.txt             # Puzzle grid map for Day 3
│   ├── part1/
│   │   └── main.py         # Part 1 solution
│   └── part2/
│       └── main.py         # Part 2 solution
├── Day4/
│   ├── input.txt           # Puzzle input for Day 4
│   ├── test1.txt           # Sample input (Part 1)
│   ├── test2.txt           # Sample input (Part 2)
│   ├── part1/
│   │   └── main.py         # Part 1 solution
│   └── part2/
│       └── main.py         # Part 2 solution
└── README.md
```

```mermaid
flowchart LR
    I["DayN/input.txt"] --> P1["part1/main.py"]
    I --> P2["part2/main.py"]
    P1 --> O1["Part 1 Output"]
    P2 --> O2["Part 2 Output"]

    style I fill:#131633,stroke:#4cc9f0,stroke-width:2px,color:#ffffff
    style P1 fill:#132234,stroke:#00cc66,stroke-width:2px,color:#2ee57d
    style P2 fill:#132234,stroke:#00cc66,stroke-width:2px,color:#2ee57d
    style O1 fill:#191b34,stroke:#ffd700,stroke-width:2px,color:#ffd700
    style O2 fill:#191b34,stroke:#ffd700,stroke-width:2px,color:#ffd700
```

---

<a name="run"></a>

## 🚀 Running Solutions

> [!NOTE]
> Each `main.py` reads its puzzle file (`../input.txt`, or `../map.txt` for Day 3) relative to its own `part1/` or `part2/` directory, so execute scripts from inside their part folder (or in a subshell).

### Clone & Run a Single Solution

```bash
git clone https://github.com/rishav-netizen/AdventOfCode2026.git
cd AdventOfCode2026

# Standard execution
cd Day2/part1 && python3 main.py

# Or run in a subshell without changing your working directory
(cd Day2/part1 && python3 main.py)
```

### Batch-Run & Benchmark

```bash
# Run every solved part across all days
for script in Day*/part*/main.py; do
  echo "=== $script ==="
  (cd "$(dirname "$script")" && python3 main.py)
done

# Time a single part
(cd Day1/part1 && time python3 main.py)
```

---

## 🎯 Philosophy

- **Pure Standard Library:** Solutions rely strictly on Python's standard library (`collections`, built-in data structures) with zero external packages.
- **Clarity First:** Readable, self-contained scripts organized consistently so every day can be revisited and understood at a glance.
- **Complexity Aware:** Keep track of time and space trade-offs alongside each puzzle writeup.

---

<div align="center">

*Happy coding & may all your solutions run in* `O(n)`! ✨

**[⬆ Back to Top](#top)**

</div>
