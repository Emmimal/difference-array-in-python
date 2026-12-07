"""Hotel occupancy: four bookings, seven nights, one pass."""

from difference_arrays import DifferenceArray

nights = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
bookings = [(0, 2), (1, 4), (3, 6), (1, 1)]  # (first night, last night), both inclusive

occupancy = DifferenceArray.zeros(len(nights))
for first, last in bookings:
    occupancy.add(first, last, 1)

result = occupancy.to_list()
for night, active in zip(nights, result, strict=True):
    print(f"{night}: {active}")

busiest = max(result)
print("Busiest night:", nights[result.index(busiest)], "with", busiest, "bookings")
