#!/usr/bin/env python3
"""Generate the pass/stop/hold infographic as editable SVG, PNG, and vector PDF.

Public byline: Dom the Developer.
The SVG uses only Python's standard library. Inkscape exports PDF and PNG.
The numbers are rounded illustrative model budgets, not measured guarantees.
Run from any directory: python3 figures/make_pass_stop_hold.py
"""

from __future__ import annotations

from fractions import Fraction
import html
from pathlib import Path
import shutil
import subprocess


ROOT = Path(__file__).resolve().parent
WIDTH, HEIGHT = 1500, 1200
INK, MUTED, RULE = "#20242b", "#505966", "#c8cbd0"
BLUE, TEAL, WINE = "#173f72", "#20736b", "#73374b"
PASS, LOSS, BOUNDARY = 3, 10, 7
STOP = PASS + LOSS
FLOORS = (2, 3, 6, 10, 20, 30)
EXPECTED = (23, 49, 127, 231, 491, 751)
PARTS: list[str] = []


def bound(floors: int, holding: int = 0) -> int:
    if floors < 2 or holding < 0:
        raise ValueError("The figure requires at least two floors and nonnegative holding.")
    return PASS + (2 * floors - 3) * STOP + BOUNDARY + holding


def add(markup: str) -> None:
    PARTS.append(markup)


def text(x: float, y: float, value: str, size: float = 23,
         color: str = INK, anchor: str = "start", weight: str = "normal") -> None:
    add(f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" '
        f'text-anchor="{anchor}" font-weight="{weight}">{html.escape(value)}</text>')


def line(x1: float, y1: float, x2: float, y2: float,
         color: str = RULE, width: float = 1.5, dashed: bool = False) -> None:
    dash = ' stroke-dasharray="10 7"' if dashed else ""
    add(f'<path d="M {x1} {y1} L {x2} {y2}" stroke="{color}" stroke-width="{width}" '
        f'fill="none"{dash}/>')


def rect(x: float, y: float, width: float, height: float, fill: str,
         stroke: str = "none", radius: float = 0) -> None:
    add(f'<rect x="{x}" y="{y}" width="{width}" height="{height}" '
        f'fill="{fill}" stroke="{stroke}" rx="{radius}"/>')


def assert_math() -> None:
    assert STOP == 13
    assert tuple(bound(f) for f in FLOORS) == EXPECTED
    for f in range(2, 1001):
        assert bound(f) == 26 * f - 29
        assert bound(f) == 2 * (f - 1) * PASS + (2 * f - 3) * LOSS + BOUNDARY
        assert bound(f, 60) == bound(f) + 60
    assert bound(6) - LOSS == 117
    # The floor-growth slope is 26 s, and total holding has coefficient one.
    assert bound(30) - bound(20) == 10 * 26
    assert Fraction(bound(20), 60) == Fraction(491, 60)
    # Illustrative boundary components, not a measured or certified upper bound:
    # initial closing + noncruise motion overhead + final opening = 6.7 s.
    boundary_components = Fraction(21, 10) + (Fraction(61, 10) - PASS) + Fraction(15, 10)
    assert boundary_components == Fraction(67, 10)
    assert BOUNDARY >= boundary_components


def create_svg() -> Path:
    assert_math()
    PARTS.clear()
    add('<?xml version="1.0" encoding="UTF-8"?>')
    add(f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" '
        f'viewBox="0 0 {WIDTH} {HEIGHT}" role="img" aria-labelledby="title description">')
    add('<title id="title">Passing, stopping, and holding</title>')
    add('<desc id="description">A mathematical elevator timing infographic. Passing a floor '
        'is assigned three seconds; stopping adds ten seconds, making thirteen seconds. '
        'A seven-second boundary allowance is counted once for initial closing, start, and end effects. '
        'The full-sweep waiting bound for F total floors is twenty-six F minus twenty-nine seconds, '
        'plus total extra holding H. Examples for two, three, six, ten, twenty, and thirty floors '
        'are twenty-three, forty-nine, one hundred twenty-seven, two hundred thirty-one, '
        'four hundred ninety-one, and seven hundred fifty-one seconds. '
        'A second line adds sixty seconds of total holding. A bounded hold yields '
        'a finite bound; arbitrary finite holds give no uniform finite maximum; permanent nonservice '
        'gives infinite waiting. All parameters are illustrative rounded budgets. Dom the Developer.</desc>')
    rect(0, 0, WIDTH, HEIGHT, "white")
    add('<g font-family="DejaVu Sans, Arial, sans-serif">')

    text(32, 49, "Passing, stopping, and holding", 38, INK, weight="bold")
    text(32, 88, "Three different contributions to an elevator wait", 25, MUTED)
    text(1468, 86, "ILLUSTRATIVE MODEL", 20, WINE, "end", "bold")

    # Equal horizontal scale in the two bars: 70 pixels per second.
    x0, unit, bar_h = 320, 70, 46
    text(32, 151, "Pass one floor", 27, INK, weight="bold")
    rect(x0, 120, PASS * unit, bar_h, BLUE, radius=4)
    text(x0 + PASS * unit / 2, 151, "3 s", 28, "white", "middle", "bold")
    text(x0 + PASS * unit + 22, 150, "p = cruise/pass budget", 24, MUTED)

    text(32, 228, "Floor + stop", 27, INK, weight="bold")
    rect(x0, 197, PASS * unit, bar_h, BLUE, radius=4)
    rect(x0 + PASS * unit, 197, LOSS * unit, bar_h, TEAL, radius=4)
    text(x0 + PASS * unit / 2, 228, "3 s", 28, "white", "middle", "bold")
    text(x0 + (PASS + LOSS / 2) * unit, 228, "+ 10 s stop loss", 28, "white", "middle", "bold")
    text(x0 + STOP * unit + 20, 228, "s = 13 s", 28, INK, weight="bold")
    text(x0 + PASS * unit, 277, "σ includes braking/restart loss, doors, and normal passenger service.", 22, MUTED)

    rect(32, 301, 1436, 56, "#f5f2e9", radius=6)
    text(50, 338, "b = 7 s ONCE covers initial closing/start/end. Add extra TOTAL holding H separately.",
         25, INK, weight="bold")
    line(32, 376, 1468, 376)

    text(32, 419, "How the full-sweep waiting bound grows", 30, INK, weight="bold")
    text(32, 461, "W ≤ p + (2F − 3)s + b + H = 26F − 29 + H seconds", 29, BLUE, weight="bold")
    text(32, 496, "F counts all floors, including yours. F ≥ 2. One sweeping car; boarding space available.", 22, MUTED)

    # Plot the model bound, not an average or an empirical time series.
    left, right, top, bottom = 142, 1348, 554, 821
    def px(f: float) -> float:
        return left + (f - 2) / 28 * (right - left)
    def py(wait: float) -> float:
        return bottom - wait / 850 * (bottom - top)

    text(32, 534, "Waiting bound (s)", 22, INK)
    line(710, 529, 762, 529, BLUE, 4)
    text(776, 537, "No extra hold", 22, BLUE)
    line(1058, 529, 1110, 529, WINE, 4, dashed=True)
    text(1124, 537, "+ 60 s total hold", 22, WINE)
    for ticks in (0, 200, 400, 600, 800):
        y = py(ticks)
        line(left, y, right, y, "#dfe3e7", 1)
        text(left - 18, y + 7, str(ticks), 21, MUTED, "end")
    for floors in (2, 6, 10, 20, 30):
        x = px(floors)
        line(x, top, x, bottom, "#e8ebee", 1)
        text(x, bottom + 30, str(floors), 22, MUTED, "middle")
    line(left, top, left, bottom, INK, 1.6)
    line(left, bottom, right, bottom, INK, 1.6)
    for extra, color, dash in ((0, BLUE, False), (60, WINE, True)):
        line(px(2), py(bound(2, extra)), px(30), py(bound(30, extra)), color, 4, dashed=dash)
        for floors in FLOORS:
            add(f'<circle cx="{px(floors)}" cy="{py(bound(floors, extra))}" r="4.8" '
                f'fill="white" stroke="{color}" stroke-width="2.6"/>')
    text(right + 62, bottom + 30, "F", 22, INK, weight="bold")

    # Exact values keep the chart readable without crowding the plotted points.
    table_left, table_width, label_w = 32, 1436, 250
    cell = (table_width - label_w) / len(FLOORS)
    rect(table_left, 875, table_width, 83, "#f5f7fa", radius=5)
    text(table_left + 15, 906, "Total floors F", 22, INK, weight="bold")
    text(table_left + 15, 942, "Bound when H = 0", 22, BLUE, weight="bold")
    for i, (floors, wait) in enumerate(zip(FLOORS, EXPECTED)):
        x = table_left + label_w + (i + .5) * cell
        text(x, 906, str(floors), 24, INK, "middle", "bold")
        text(x, 942, f"{wait} s", 24, BLUE, "middle", "bold")
    text(32, 989, "Skip the upward stop at your interior floor (F ≥ 3): subtract 10 s. For F = 6, the bound is 117 s.", 23, MUTED)

    # Three different logical statements about holding and eventual service.
    card_y, card_h, card_w = 1012, 105, 466
    cases = [(32, BLUE, "Bounded total holding", "H ≤ Hmax: a finite bound", "W ≤ 26F − 29 + Hmax"),
             (517, WINE, "Arbitrary finite holding", "Each hold may end, but there is", "no uniform finite maximum."),
             (1002, TEAL, "Permanent nonservice", "If the passenger is never served,", "W = ∞.")]
    for x, color, title, first, second in cases:
        rect(x, card_y, card_w, card_h, "#fbfcfd", "#d6dce1", 6)
        rect(x, card_y, 5, card_h, color, radius=2)
        text(x + 18, card_y + 29, title, 23, color, weight="bold")
        text(x + 18, card_y + 61, first, 21, INK)
        text(x + 18, card_y + 89, second, 21, INK, weight="bold")

    line(32, 1136, 1468, 1136)
    text(32, 1164, "Illustrative rounded inputs; not measured performance or guaranteed limits.", 20, MUTED)
    text(32, 1190, "Normal stop excludes extra holding. The plotted values are model bounds, not average waits.", 20, MUTED)
    text(1468, 1190, "Dom the Developer", 19, MUTED, "end")
    add('</g></svg>')
    target = ROOT / "pass-stop-hold.svg"
    target.write_text("\n".join(PARTS) + "\n", encoding="utf-8")
    return target


def main() -> None:
    svg = create_svg()
    inkscape = shutil.which("inkscape")
    if not inkscape:
        raise SystemExit(f"Wrote {svg}. Install Inkscape for the PNG/PDF exports.")
    subprocess.run([inkscape, str(svg), "--export-type=pdf", "--export-text-to-path",
                    f"--export-filename={ROOT / 'pass-stop-hold.pdf'}"], check=True)
    subprocess.run([inkscape, str(svg), "--export-type=png", "--export-width=3000",
                    f"--export-filename={ROOT / 'pass-stop-hold.png'}"], check=True)
    print(f"Created {WIDTH}×{HEIGHT} SVG, 3000×2400 PNG, and vector PDF in {ROOT}")


if __name__ == "__main__":
    main()
