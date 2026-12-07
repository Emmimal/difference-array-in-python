"""Brute force vs difference array. Usage: python examples/benchmark.py [N] [Q]"""

import random
import statistics
import sys
import time

from difference_arrays import apply_updates, apply_updates_brute

n = int(sys.argv[1]) if len(sys.argv) > 1 else 100_000
q = int(sys.argv[2]) if len(sys.argv) > 2 else 2_000

rng = random.Random(1)
values = [0] * n
updates = []
for _ in range(q):
    left = rng.randrange(n)
    right = rng.randrange(left, n)
    updates.append((left, right, 1))

assert apply_updates_brute(values, updates) == apply_updates(values, updates)

medians = {}
for fn in (apply_updates_brute, apply_updates):
    runs = []
    for _ in range(7):
        start = time.perf_counter()
        fn(values, updates)
        runs.append(time.perf_counter() - start)
    medians[fn.__name__] = statistics.median(runs)
    print(f"{fn.__name__}: {medians[fn.__name__]:.4f}s (median of 7 runs)")

ratio = medians["apply_updates_brute"] / medians["apply_updates"]
print(f"difference array is about {ratio:.0f}x faster for n={n:,}, q={q:,}")
print(f"Python {sys.version.split()[0]}")
