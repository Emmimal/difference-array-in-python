"""Run each example script and check the output the article shows."""

import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def run(script: str, *args: str) -> str:
    env = {**os.environ, "PYTHONPATH": str(ROOT / "src")}
    result = subprocess.run(
        [sys.executable, str(ROOT / "examples" / script), *args],
        capture_output=True,
        text=True,
        env=env,
        check=True,
    )
    return result.stdout


def test_worked_example():
    out = run("01_worked_example.py").splitlines()
    assert out[1] == "difference  [4, 2, -3, 2, 2, -5]"
    assert out[-1] == "final       [9, 14, 11, 6, 5, 0]"


def test_hotel_occupancy():
    out = run("02_hotel_occupancy.py")
    assert "Tue: 3" in out
    assert out.strip().endswith("Busiest night: Tue with 3 bookings")


def test_rectangle_updates():
    assert run("03_rectangle_updates.py").splitlines() == [
        "[0, 2, 2, 2, 0]",
        "[1, 3, 3, 2, 0]",
        "[1, 3, 3, 2, 0]",
        "[1, 1, 1, 0, 0]",
    ]


def test_practice_problems():
    assert run("04_practice_problems.py").splitlines() == [
        "[10, 55, 45, 25, 25]",
        "False",
        "True",
        "2",
    ]


def test_benchmark_runs_on_a_small_input():
    out = run("benchmark.py", "2000", "50")
    assert "apply_updates_brute" in out
    assert "faster" in out
