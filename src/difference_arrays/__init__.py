"""Difference arrays in Python: efficient range updates.

Companion code for the EmiTechLogic article
"Difference Arrays in Python: Efficient Range Updates Explained".
"""

from difference_arrays.core import (
    DifferenceArray,
    Update,
    apply_updates,
    apply_updates_brute,
    build_difference,
    rebuild,
)
from difference_arrays.grid import (
    RectUpdate,
    apply_rectangle_updates,
    apply_rectangle_updates_brute,
)
from difference_arrays.problems import car_pooling, corp_flight_bookings, max_overlap

__all__ = [
    "DifferenceArray",
    "RectUpdate",
    "Update",
    "apply_rectangle_updates",
    "apply_rectangle_updates_brute",
    "apply_updates",
    "apply_updates_brute",
    "build_difference",
    "car_pooling",
    "corp_flight_bookings",
    "max_overlap",
    "rebuild",
]
__version__ = "1.0.0"
