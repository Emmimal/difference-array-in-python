# Difference Arrays in Python

[![tests](https://github.com/Emmimal/difference-array-in-python/actions/workflows/tests.yml/badge.svg)](https://github.com/Emmimal/difference-array-in-python/actions/workflows/tests.yml)
![Python 3.12+](https://img.shields.io/badge/python-3.12%2B-blue)
![License: MIT](https://img.shields.io/badge/license-MIT-green)

Working code for the EmiTechLogic article
[Difference Arrays in Python: Efficient Range Updates Explained](https://emitechlogic.com/difference-array-in-python/).

A difference array lets you add a value to a whole range of an array by changing only two
cells. You record every update first, then rebuild the final array once with a prefix sum.
Each update costs O(1) and the rebuild costs O(n), so `q` updates on `n` elements cost
O(n + q) instead of O(q · n).

![How a difference array records a range update](docs/images/difference-array-range-update.png)

This is part of the **Data Structures & Algorithms with Python** series. It continues from
[String Algorithms in Python](https://emitechlogic.com/string-algorithms-in-python/) and
[Prefix Sum in Python](https://emitechlogic.com/prefix-sum-in-python/).

## Quick start

You need Python 3.12 or newer. The code uses the `type` statement (3.12),
`typing.Self` (3.11) and `itertools.pairwise` (3.10). There are no runtime dependencies.

```bash
git clone https://github.com/Emmimal/difference-array-in-python.git
cd difference-array-in-python
python -m venv .venv
source .venv/bin/activate        # on Windows: .venv\Scripts\activate
python -m pip install -e ".[dev]"
pytest
```

Then try the idea in a Python shell:

```python
>>> from difference_arrays import apply_updates
>>> a = [4, 6, 3, 5, 7, 2]
>>> apply_updates(a, [(1, 3, 3), (3, 5, -2), (0, 2, 5)])   # (left, right, amount), inclusive
[9, 14, 11, 6, 5, 0]
```

## What is in the repository

| Article section | Code |
|---|---|
| How to build a difference array in Python | `build_difference`, `rebuild` in [`core.py`](src/difference_arrays/core.py) |
| Apply multiple range updates efficiently | `apply_updates` in [`core.py`](src/difference_arrays/core.py) |
| The brute-force version | `apply_updates_brute` in [`core.py`](src/difference_arrays/core.py) |
| Difference array example: hotel occupancy | `DifferenceArray` in [`core.py`](src/difference_arrays/core.py) |
| 2D difference array | [`grid.py`](src/difference_arrays/grid.py) |
| Practice problems | [`problems.py`](src/difference_arrays/problems.py) |
| Test your difference array code | [`tests/`](tests) |
| Brute force vs difference array timing | [`examples/benchmark.py`](examples/benchmark.py) |

```text
difference-array-in-python/
├── src/difference_arrays/
│   ├── core.py          # 1D: build_difference, rebuild, apply_updates, DifferenceArray
│   ├── grid.py          # 2D: apply_rectangle_updates
│   ├── problems.py      # Flight Bookings, Car Pooling, peak overlap
│   └── __init__.py
├── examples/            # runnable scripts that print the article's outputs
├── tests/               # pytest, including random checks against brute force
├── scripts/             # draws the timing chart from your own benchmark numbers
├── docs/images/         # the diagrams used in the article
└── .github/workflows/   # runs the tests on Python 3.12, 3.13 and 3.14
```

## Examples

Run any of these from the repository root after installing:

```bash
python examples/01_worked_example.py
python examples/02_hotel_occupancy.py
python examples/03_rectangle_updates.py
python examples/04_practice_problems.py
python examples/benchmark.py
```

### Worked example

`python examples/01_worked_example.py`

```text
original    [4, 6, 3, 5, 7, 2]
difference  [4, 2, -3, 2, 2, -5]
add +3 to [1, 3] [4, 5, -3, 2, -1, -5] -> [4, 9, 6, 8, 7, 2]
add -2 to [3, 5] [4, 5, -3, 0, -1, -5] -> [4, 9, 6, 6, 5, 0]
add +5 to [0, 2] [9, 5, -3, -5, -1, -5] -> [9, 14, 11, 6, 5, 0]
final       [9, 14, 11, 6, 5, 0]
```

### Hotel occupancy

Four bookings over seven nights need only eight markers. `python examples/02_hotel_occupancy.py`

```text
Mon: 1
Tue: 3
Wed: 2
Thu: 2
Fri: 2
Sat: 1
Sun: 1
Busiest night: Tue with 3 bookings
```

![Hotel bookings as arrival and departure markers](docs/images/hotel-bookings-markers.png)

### Rectangles in a grid

A 2D difference array changes four cells per rectangle. `python examples/03_rectangle_updates.py`

```text
[0, 2, 2, 2, 0]
[1, 3, 3, 2, 0]
[1, 3, 3, 2, 0]
[1, 1, 1, 0, 0]
```

## Benchmark

```bash
python examples/benchmark.py            # n = 100,000 and q = 2,000
python examples/benchmark.py 200000 5000
```

The script checks that both methods give the same answer, then prints the median of seven
runs for each. On my machine (Python 3.14.6, n = 100,000, q = 2,000) brute force took about
0.97 s and the difference array about 0.0039 s, roughly 250 times faster. Your numbers will
differ.

![Brute force vs difference array timing](docs/images/brute-vs-difference-array-timing.png)

To redraw the chart with your own numbers:

```bash
python scripts/make_timing_chart.py 1.20 0.005 "Python 3.13.1" 100000 2000
```

## Things to watch

- **Ranges are inclusive.** `(left, right, amount)` changes `left` through `right`. The
  marker that cancels the update goes at `right + 1`. The class keeps one spare slot at the
  end so that `right == n - 1` needs no special case.
- **Half-open ranges** (`[start, end)`) put the cancelling marker at `end`. See
  `car_pooling` and `max_overlap` in `problems.py`.
- **Offline only.** Reading a value after every update forces a rebuild each time. For
  interleaved updates and reads, use a Fenwick tree or a segment tree.
- **Addition only.** The trick relies on subtraction undoing addition, so it cannot do
  "set a range to x" or "range maximum".

![Which range technique do you need?](docs/images/range-technique-decision-tree.png)

## Tests

```bash
pytest
ruff check .
```

The tests compare the fast code with the slow, obvious version on thousands of random inputs
(1D and 2D), check the boundaries (first index, last index, single element, whole array),
reject invalid ranges, and run each example script to confirm it prints what the article
shows.

## License

MIT. See [LICENSE](LICENSE).
