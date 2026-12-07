import random

import pytest

from difference_arrays import apply_rectangle_updates, apply_rectangle_updates_brute


def test_example_from_the_article():
    updates = [(0, 1, 2, 3, 2), (1, 0, 3, 2, 1)]
    assert apply_rectangle_updates(4, 5, updates) == [
        [0, 2, 2, 2, 0],
        [1, 3, 3, 2, 0],
        [1, 3, 3, 2, 0],
        [1, 1, 1, 0, 0],
    ]


def test_matches_brute_force():
    rng = random.Random(7)
    for _ in range(500):
        rows, cols = rng.randint(1, 6), rng.randint(1, 6)
        updates = []
        for _ in range(rng.randint(0, 6)):
            r1 = rng.randint(0, rows - 1)
            r2 = rng.randint(r1, rows - 1)
            c1 = rng.randint(0, cols - 1)
            c2 = rng.randint(c1, cols - 1)
            updates.append((r1, c1, r2, c2, rng.randint(-5, 5)))
        expected = apply_rectangle_updates_brute(rows, cols, updates)
        assert apply_rectangle_updates(rows, cols, updates) == expected


def test_single_cell_and_whole_grid():
    assert apply_rectangle_updates(2, 2, [(1, 1, 1, 1, 5)]) == [[0, 0], [0, 5]]
    assert apply_rectangle_updates(2, 3, [(0, 0, 1, 2, 4)]) == [[4, 4, 4], [4, 4, 4]]


def test_rows_are_independent_lists():
    grid = apply_rectangle_updates(2, 2, [(0, 0, 0, 1, 1)])
    grid[0][0] = 99
    assert grid[1] == [0, 0]


@pytest.mark.parametrize(
    "bad", [(0, 0, 2, 1, 1), (1, 0, 0, 0, 1), (0, 1, 0, 0, 1), (-1, 0, 0, 0, 1)]
)
def test_invalid_rectangles_are_rejected(bad):
    with pytest.raises(IndexError):
        apply_rectangle_updates(2, 2, [bad])


@pytest.mark.parametrize(("rows", "cols"), [(0, 2), (2, 0), (-1, 3)])
def test_invalid_sizes_are_rejected(rows, cols):
    with pytest.raises(ValueError, match="at least 1"):
        apply_rectangle_updates(rows, cols, [])
