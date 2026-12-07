"""2D difference array: update rectangles of a grid with four cells each."""

from difference_arrays import apply_rectangle_updates

updates = [(0, 1, 2, 3, 2), (1, 0, 3, 2, 1)]  # (r1, c1, r2, c2, amount)
for row in apply_rectangle_updates(4, 5, updates):
    print(row)
