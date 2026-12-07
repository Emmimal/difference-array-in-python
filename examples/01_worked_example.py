"""The worked example from the article: three updates on [4, 6, 3, 5, 7, 2]."""

from difference_arrays import apply_updates, build_difference, rebuild

a = [4, 6, 3, 5, 7, 2]
updates = [(1, 3, 3), (3, 5, -2), (0, 2, 5)]

diff = build_difference(a)
print("original   ", a)
print("difference ", diff)
for left, right, amount in updates:
    diff[left] += amount
    if right + 1 < len(a):
        diff[right + 1] -= amount
    print(f"add {amount:+d} to [{left}, {right}]", diff, "->", rebuild(diff))

print("final      ", apply_updates(a, updates))
