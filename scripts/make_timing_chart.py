"""Draw the brute force vs difference array timing chart as an SVG.

Usage:
    python scripts/make_timing_chart.py BRUTE_SECONDS DIFF_SECONDS "Python 3.14.6" N Q

Run ``python examples/benchmark.py`` first and pass in your own timings.
The chart is written to docs/images/brute-vs-difference-array-timing.svg.
Convert it to PNG for WordPress, which blocks SVG uploads by default.
"""

import math
import sys
from pathlib import Path

W, H = 2200, 1250
NAVY, SLATE = "#14263D", "#4A5B73"
BLUE, GREEN, RED, GREEN_T = "#2878C8", "#16845A", "#C93A32", "#D5F1E3"
FONT = "'Segoe UI', Arial, Helvetica, sans-serif"
BX0, BW = 700, 1360  # where the bars start and how wide a full-scale bar is
ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "docs" / "images" / "brute-vs-difference-array-timing.svg"


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def text(x, y, s, size, fill=NAVY, anchor="start") -> str:
    return (
        f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" '
        f'text-anchor="{anchor}" font-weight="700">{esc(s)}</text>'
    )


def build_svg(brute: float, diff: float, pyver: str, n: int, q: int) -> str:
    step = next(s for s in (0.05, 0.1, 0.25, 0.5, 1, 2, 5, 10, 20, 50, 100) if brute / s <= 4.2)
    ticks = [round(step * k, 4) for k in range(math.ceil(brute / step) + 1)]
    axis_max = ticks[-1]
    ratio = round(brute / diff)
    top, bottom, bar_h = 210, 640, 130

    def xval(v: float) -> float:
        return BX0 + BW * v / axis_max

    a = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
        f'font-family="{FONT}" role="img" aria-labelledby="t d">',
        '<title id="t">Brute force vs difference array: measured time</title>',
        f'<desc id="d">Bar chart. Applying {q:,} random range updates to an array of {n:,} '
        f"elements takes {brute:.2f} seconds with brute force and {diff:.4f} seconds with a "
        f"difference array, about {ratio} times faster.</desc>",
        f'<rect x="4" y="4" width="{W - 8}" height="{H - 8}" rx="28" fill="#FFFFFF" '
        'stroke="#D5DEE9" stroke-width="4"/>',
        text(60, 84, "Brute Force vs Difference Array: Measured Time", 58),
        text(60, 146, f"Same job: apply {q:,} random range updates to an array of {n:,} elements",
             38, BLUE),
    ]
    for t in ticks:
        x = xval(t)
        a.append(
            f'<line x1="{x}" y1="{top}" x2="{x}" y2="{bottom}" stroke="#D5DEE9" '
            'stroke-width="4" stroke-dasharray="12 10"/>'
        )
        label = f"{t:g}" + (" s" if t == axis_max else "")
        a.append(text(x, bottom + 52, label, 34, SLATE, "middle"))
    a.append(text(BX0 + BW // 2, bottom + 118, "Time in seconds (lower is better)", 38, SLATE,
                  "middle"))

    w1 = BW * brute / axis_max
    a += [
        f'<rect x="{BX0}" y="260" width="{w1:.1f}" height="{bar_h}" rx="22" fill="{RED}"/>',
        text(60, 322, "Brute force", 42),
        text(60, 366, "update every element", 32, SLATE),
        text(BX0 + w1 - 28, 260 + bar_h // 2 + 17, f"{brute:.2f} s", 52, "#FFFFFF", "end"),
    ]
    w2 = max(BW * diff / axis_max, 16)
    a += [
        f'<rect x="{BX0}" y="440" width="{w2:.1f}" height="{bar_h}" rx="8" fill="{GREEN}"/>',
        text(60, 502, "Difference array", 42),
        text(60, 546, "two cells per update", 32, SLATE),
        text(BX0 + w2 + 28, 440 + bar_h // 2 + 17, f"{diff:.4f} s", 52, GREEN),
    ]
    a += [
        f'<rect x="60" y="800" width="{W - 120}" height="250" rx="26" fill="{GREEN_T}" '
        f'stroke="{GREEN}" stroke-width="5"/>',
        text(110, 940, f"\u2248 {ratio}\u00d7 faster", 104, GREEN),
        text(1100, 868, "Brute force: O(q \u00b7 n)", 44),
        text(1100, 932, "Difference array: O(n + q)", 44),
        text(1100, 998, "Each update touches two cells, not a whole range.", 34, SLATE),
        text(60, 1130, f"Measured with {pyver}, median of 7 runs, on one machine.", 34, SLATE),
        text(60, 1186, "Exact times depend on your computer. The gap grows as n and q grow.", 34,
             SLATE),
        "</svg>",
    ]
    return "\n".join(a)


def main(argv: list[str]) -> None:
    brute = float(argv[1]) if len(argv) > 1 else 0.96746
    diff = float(argv[2]) if len(argv) > 2 else 0.0038678
    pyver = argv[3] if len(argv) > 3 else "Python 3.14.6"
    n = int(argv[4]) if len(argv) > 4 else 100_000
    q = int(argv[5]) if len(argv) > 5 else 2_000
    OUTPUT.write_text(build_svg(brute, diff, pyver, n, q), encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main(sys.argv)
