"""Two-dimensional difference arrays: update a whole rectangle with four cells."""

from collections.abc import Iterable
from itertools import accumulate

# (r1, c1, r2, c2, amount). The rectangle's corners are inclusive.
type RectUpdate = tuple[int, int, int, int, int]


def apply_rectangle_updates(
    rows: int, cols: int, updates: Iterable[RectUpdate]
) -> list[list[int]]:
    """Start from a ``rows`` x ``cols`` grid of zeros and apply rectangle updates.

    Each update costs O(1). The rebuild costs O(rows * cols).
    """
    if rows < 1 or cols < 1:
        raise ValueError("rows and cols must be at least 1")
    diff = [[0] * (cols + 1) for _ in range(rows + 1)]  # spare row and column
    for r1, c1, r2, c2, amount in updates:
        if not (0 <= r1 <= r2 < rows and 0 <= c1 <= c2 < cols):
            raise IndexError(f"invalid rectangle ({r1}, {c1}) to ({r2}, {c2})")
        diff[r1][c1] += amount
        diff[r1][c2 + 1] -= amount
        diff[r2 + 1][c1] -= amount
        diff[r2 + 1][c2 + 1] += amount
    by_row = [list(accumulate(row[:cols])) for row in diff[:rows]]  # along each row
    by_col = [list(accumulate(col)) for col in zip(*by_row, strict=True)]  # down each column
    return [list(row) for row in zip(*by_col, strict=True)]  # transpose back


def apply_rectangle_updates_brute(
    rows: int, cols: int, updates: Iterable[RectUpdate]
) -> list[list[int]]:
    """Reference solution: touch every cell of every rectangle. O(q * rows * cols)."""
    grid = [[0] * cols for _ in range(rows)]
    for r1, c1, r2, c2, amount in updates:
        for r in range(r1, r2 + 1):
            for c in range(c1, c2 + 1):
                grid[r][c] += amount
    return grid
