#!/usr/bin/env python3
"""Render an exact, illustrative optional-hold envelope and its elevator route.

Public byline: Dom the Developer.
The SVG is generated with Python's standard library; Inkscape exports a 2x PNG
and a vector PDF. Run this file from any working directory.

This is a fixed-route research example of classical forward-time-slack
accounting, not a new dispatch algorithm or a comparative performance result.
All opening times use the stated normal leg budgets exactly. If those budgets
are upper bounds, the corresponding times are upper bounds instead.
"""

from __future__ import annotations

from fractions import Fraction
import html
from itertools import accumulate
from pathlib import Path
import shutil
import subprocess


ROOT = Path(__file__).resolve().parent
WIDTH, HEIGHT = 1500, 1300
INK, MUTED, RULE = "#202936", "#4e5a68", "#d4dce4"
BLUE, TEAL, WINE, AMBER = "#204d80", "#176d65", "#783b53", "#8b5a0d"
FLOORS = (-1, -2, -1, 0, 1, 2, 3, 2, 1, 0)
NORMAL_LEGS = (10,) + (13,) * 9
BASE_OPEN = tuple(accumulate(NORMAL_LEGS))
DEADLINES = (33, 157)
BOARD_EVENTS = (2, 10)
HOLD_EVENTS = (1, 7)
EXAMPLE = (10, 20)
PARTS: list[str] = []


def opening_times(x: Fraction | int, y: Fraction | int) -> tuple:
    """A hold after opening event k affects only later opening events."""
    if x < 0 or y < 0:
        raise ValueError("Optional holding must be nonnegative.")
    return tuple(base + (x if event > 1 else 0) + (y if event > 7 else 0)
                 for event, base in enumerate(BASE_OPEN, 1))


def within_deadlines(x: Fraction | int, y: Fraction | int) -> bool:
    if min(x, y) < 0:
        return False
    times = opening_times(x, y)
    return all(times[event - 1] <= deadline
               for event, deadline in zip(BOARD_EVENTS, DEADLINES))


def clip(poly: list[tuple[Fraction, Fraction]], a: int, b: int,
         c: int) -> list[tuple[Fraction, Fraction]]:
    """Intersect a convex polygon with a*x+b*y <= c, exactly."""
    result = []
    for start, end in zip(poly, poly[1:] + poly[:1]):
        fs = a * start[0] + b * start[1] - c
        fe = a * end[0] + b * end[1] - c
        inside_s, inside_e = fs <= 0, fe <= 0
        if inside_s:
            result.append(start)
        if inside_s != inside_e:
            t = fs / (fs - fe)
            result.append((start[0] + t * (end[0] - start[0]),
                           start[1] + t * (end[1] - start[1])))
    return result


def polygon_area(poly: list[tuple[Fraction, Fraction]]) -> Fraction:
    return abs(sum(a[0] * b[1] - a[1] * b[0]
                   for a, b in zip(poly, poly[1:] + poly[:1]))) / 2


def assert_math() -> None:
    assert len(FLOORS) == len(NORMAL_LEGS) == 10
    assert all(abs(b - a) == 1 for a, b in zip((0,) + FLOORS, FLOORS))
    assert BASE_OPEN == (10, 23, 36, 49, 62, 75, 88, 101, 114, 127)
    assert tuple(BASE_OPEN[i - 1] for i in BOARD_EVENTS) == (23, 127)
    assert tuple(d - BASE_OPEN[i - 1]
                 for d, i in zip(DEADLINES, BOARD_EVENTS)) == (10, 30)
    # Bottom arrival reverses upward; event 10 returns downward to floor zero.
    assert FLOORS[1] == -2 and FLOORS[2] > FLOORS[1]
    assert FLOORS[9] == 0 and FLOORS[8] > FLOORS[9]
    assert FLOORS[6] == 3
    assert opening_times(*EXAMPLE) == (10, 33, 46, 59, 72, 85, 98, 131, 144, 157)
    assert within_deadlines(*EXAMPLE)
    # Verify the exact half-plane envelope independently against event timing.
    for ix in range(71):
        for iy in range(71):
            x, y = Fraction(ix, 2), Fraction(iy, 2)
            assert within_deadlines(x, y) == (x <= 10 and x + y <= 30)
            if x + y <= 10:
                assert within_deadlines(x, y)
    square = [(Fraction(0), Fraction(0)), (Fraction(35), Fraction(0)),
              (Fraction(35), Fraction(35)), (Fraction(0), Fraction(35))]
    exact = clip(clip(square, 1, 0, 10), 1, 1, 30)
    conservative = clip(square, 1, 1, 10)
    assert set(exact) == {(0, 0), (10, 0), (10, 20), (0, 30)}
    assert set(conservative) == {(0, 0), (10, 0), (0, 10)}
    assert polygon_area(exact) == 250
    assert polygon_area(conservative) == 50
    assert max(x + y for x, y in exact) == 30
    assert max(x + y for x, y in conservative) == 10
    assert EXAMPLE[0] + EXAMPLE[1] == 30


def add(markup: str) -> None:
    PARTS.append(markup)


def text(x: float, y: float, value: str, size: float = 22,
         color: str = INK, anchor: str = "start", weight: str = "normal") -> None:
    add(f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" '
        f'text-anchor="{anchor}" font-weight="{weight}">{html.escape(value)}</text>')


def rect(x: float, y: float, width: float, height: float, fill: str,
         stroke: str = "none", radius: float = 0, stroke_width: float = 1.5) -> None:
    add(f'<rect x="{x}" y="{y}" width="{width}" height="{height}" '
        f'fill="{fill}" stroke="{stroke}" rx="{radius}" stroke-width="{stroke_width}"/>')


def line(x1: float, y1: float, x2: float, y2: float,
         color: str = RULE, width: float = 1.5, dash: bool = False,
         arrow: bool = False) -> None:
    dashed = ' stroke-dasharray="7 6"' if dash else ""
    marker = ' marker-end="url(#arrow)"' if arrow else ""
    add(f'<path d="M{x1},{y1} L{x2},{y2}" fill="none" stroke="{color}" '
        f'stroke-width="{width}"{dashed}{marker}/>')


def circle(x: float, y: float, radius: float, fill: str,
           stroke: str = "none", width: float = 1) -> None:
    add(f'<circle cx="{x}" cy="{y}" r="{radius}" fill="{fill}" '
        f'stroke="{stroke}" stroke-width="{width}"/>')


def person(x: float, floor_y: float, color: str, label: str,
           inside: bool = False) -> None:
    circle(x, floor_y - 27, 5.2, color)
    line(x, floor_y - 21, x, floor_y - 10, color, 2.8)
    line(x, floor_y - 17, x - 8, floor_y - 11, color, 2.8)
    line(x, floor_y - 17, x + 8, floor_y - 11, color, 2.8)
    line(x, floor_y - 10, x - 6, floor_y - 1, color, 2.8)
    line(x, floor_y - 10, x + 6, floor_y - 1, color, 2.8)
    text(x + (16 if inside else 19), floor_y - 13, label, 19, color, weight="bold")


def floor_y(floor: int) -> float:
    return 510 - (floor + 2) * 38


def cabin(x: float, floor: int, occupant: str | None = None) -> None:
    y = floor_y(floor)
    rect(x, y - 37, 80, 37, "#e7eef7", BLUE, 3, 2.8)
    # The car outline remains explicit even when a passenger is inside.
    line(x + 40, y - 35, x + 40, y - 2, "#b4c4d6", 1.5)
    if occupant:
        person(x + 28, y - 2, TEAL if occupant == "A" else WINE, occupant, True)
    else:
        text(x + 40, y - 13, "CAR", 14, BLUE, "middle", "bold")


def scene(x: float, number: int, title: str, event: int,
          car_floor: int, direction: int, caption: str, caption_color: str) -> None:
    rect(x, 170, 320, 400, "#fbfcfe", RULE, 9)
    circle(x + 29, 201, 16, BLUE)
    text(x + 29, 207, str(number), 20, "white", "middle", "bold")
    text(x + 55, 208, title, 23, INK, weight="bold")
    time = opening_times(*EXAMPLE)[event - 1]
    text(x + 160, 244, f"t = {time} s", 30, BLUE, "middle", "bold")
    text(x + 160, 269, f"Opening event {event}", 17, MUTED, "middle")

    # Every panel uses the same floor scale. Floor zero is visually emphasized.
    rect(x + 120, 283, 88, 235, "#f0f4f8", radius=3)
    for f in range(-2, 4):
        yy = floor_y(f)
        line(x + 52, yy, x + 294, yy,
             "#b8a1ab" if f == 0 else "#d9dfe5", 2 if f == 0 else 1)
        label = f"+{f}" if f > 0 else str(f).replace("-", "−")
        text(x + 37, yy + 6, label, 18, WINE if f == 0 else MUTED, "end",
             "bold" if f == 0 else "normal")
    line(x + 120, 283, x + 120, 518, "#bdc9d7", 1.5)
    line(x + 208, 283, x + 208, 518, "#bdc9d7", 1.5)

    # A waits at the bottom, rides after stage 2, and alights at the top before y.
    if number == 1:
        person(x + 260, floor_y(-2), TEAL, "A")
    elif number in (3, 4):
        person(x + 260, floor_y(3), TEAL, "A")
    if number < 4:
        person(x + 260, floor_y(0), WINE, "B")
    cabin(x + 124, car_floor, "A" if number == 2 else "B" if number == 4 else None)

    yy = floor_y(car_floor)
    if direction < 0:
        line(x + 99, yy - 35, x + 99, yy - 3, BLUE, 3, arrow=True)
    else:
        line(x + 99, yy - 3, x + 99, yy - 35, BLUE, 3, arrow=True)
    if number in (1, 3):
        # Pause badge is separate from the travel arrow and cabin outline.
        circle(x + 233, yy - 19, 12, "#e3edf8", BLUE, 1.5)
        line(x + 230, yy - 24, x + 230, yy - 14, BLUE, 2.5)
        line(x + 236, yy - 24, x + 236, yy - 14, BLUE, 2.5)
    text(x + 160, 541, caption, 21, caption_color, "middle", "bold")
    if number == 1:
        text(x + 160, 561, "A and B still waiting", 17, MUTED, "middle")
    elif number == 2:
        text(x + 160, 561, "A's boarding deadline met", 17, MUTED, "middle")
    elif number == 3:
        text(x + 160, 561, "A alights before this hold", 17, MUTED, "middle")
    else:
        text(x + 160, 561, "B's boarding deadline met", 17, MUTED, "middle")


def create_svg() -> Path:
    assert_math()
    PARTS.clear()
    add('<?xml version="1.0" encoding="UTF-8"?>')
    add(f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" '
        f'viewBox="0 0 {WIDTH} {HEIGHT}" role="img" aria-labelledby="title description">')
    add('<title id="title">Hold certificates for an elevator</title>')
    add('<desc id="description">An illustrative fixed-route optional-hold envelope. '
        'One car starts at floor zero just after a missed downward departure. '
        'The six floors range from minus two to plus three. Passenger A waits at minus two '
        'for upward service, with baseline boarding time twenty-three seconds and deadline '
        'thirty-three. Passenger B waits at zero for downward service, with baseline boarding '
        'time one hundred twenty-seven seconds and deadline one hundred fifty-seven. '
        'The early hold x follows the first opening at minus one and delays both passengers. '
        'The later hold y follows the seventh opening at plus three, after A alights, and '
        'delays only B. The exact feasible region is x and y nonnegative, x at most ten, '
        'and x plus y at most thirty. Four left-to-right scenes show a ten-second early hold, '
        'A boarding at thirty-three, a twenty-second late hold at ninety-eight, and B boarding '
        'at one hundred fifty-seven. The feasible polygon has vertices zero zero, ten zero, '
        'ten twenty, and zero thirty. A conservative total-hold cap of ten is a smaller triangle. '
        'This synthetic comparison illustrates classical forward-time slack, not a claim of '
        'novelty or dispatch superiority. Dom the Developer.</desc>')
    add('<defs><marker id="arrow" markerWidth="7" markerHeight="7" refX="6" refY="3.5" '
        'orient="auto" markerUnits="strokeWidth"><path d="M0,0 L7,3.5 L0,7 Z" '
        'fill="#204d80"/></marker></defs>')
    rect(0, 0, WIDTH, HEIGHT, "white")
    add('<g font-family="DejaVu Sans, Arial, sans-serif">')

    text(50, 62, "Hold certificates for an elevator", 42, INK, weight="bold")
    text(50, 103, "Two passengers, one fixed route, and an exact optional-hold envelope", 25, MUTED)
    text(1450, 61, "RESEARCH PROTOTYPE", 18, WINE, "end", "bold")
    text(50, 145, "Example: x = 10 s early, y = 20 s late", 26, BLUE, weight="bold")
    circle(878, 137, 7, TEAL)
    text(895, 145, "A: bottom → top", 22, TEAL, weight="bold")
    circle(1161, 137, 7, WINE)
    text(1178, 145, "B: floor 0 → down", 22, WINE, weight="bold")

    scene(50, 1, "Early hold", 1, -1, -1, "Extra hold x = 10 s", BLUE)
    scene(410, 2, "A boards upward", 2, -2, 1, "A boards at 33 s", TEAL)
    scene(770, 3, "Late hold", 7, 3, -1, "Extra hold y = 20 s", BLUE)
    scene(1130, 4, "B boards down", 10, 0, -1, "B boards at 157 s", WINE)
    for xx in (381, 741, 1101):
        line(xx, 373, xx + 25, 373, BLUE, 2.8, arrow=True)

    text(50, 602, "Fixed visit sequence: −1 → −2 → −1 → 0 → +1 → +2 → +3 → +2 → +1 → 0", 22, INK)
    text(50, 633, "Start at floor 0 just after a missed down departure. Normal legs: 10 s, then nine legs of 13 s.", 22, MUTED)
    line(50, 654, 1450, 654)

    # Feasibility geometry; both axes have the requested numeric range 0..35.
    text(50, 697, "Exactly which holds are safe?", 30, INK, weight="bold")
    left, right, top, bottom = 132, 727, 749, 1109
    def px(x: float) -> float:
        return left + float(x) / 35 * (right - left)
    def py(y: float) -> float:
        return bottom - float(y) / 35 * (bottom - top)
    text(left, 732, "Late hold y (s)", 22, INK)
    for tick in range(0, 36, 5):
        line(px(tick), top, px(tick), bottom, "#e2e7ed", 1)
        line(left, py(tick), right, py(tick), "#e2e7ed", 1)
        text(px(tick), bottom + 29, str(tick), 20, MUTED, "middle")
        text(left - 17, py(tick) + 7, str(tick), 20, MUTED, "end")
    exact_vertices = ((0, 0), (10, 0), (10, 20), (0, 30))
    baseline_vertices = ((0, 0), (10, 0), (0, 10))
    for vertices, fill, stroke, dashed in (
            (exact_vertices, "#d9eaf7", BLUE, False),
            (baseline_vertices, "#fae8bd", AMBER, True)):
        points = " ".join(f"{px(x)},{py(y)}" for x, y in vertices)
        dash = ' stroke-dasharray="7 5"' if dashed else ""
        add(f'<polygon points="{points}" fill="{fill}" stroke="{stroke}" '
            f'stroke-width="3"{dash}/>')
    # Show the remaining portion of B's constraint without implying feasibility.
    line(px(10), py(20), px(30), py(0), "#9aafc3", 2, dash=True)
    line(left, top, left, bottom, INK, 1.6)
    line(left, bottom, right, bottom, INK, 1.6)
    text((left + right) / 2, 1171, "Early hold x (s)", 23, INK, "middle")
    text(px(19), py(11) - 8, "x + y = 30", 22, MUTED)
    text(px(10) + 13, py(31), "x = 10", 20, BLUE)
    line(px(10), py(30), px(10), py(20), BLUE, 1.6, dash=True)
    circle(px(10), py(20), 8.5, BLUE, "white", 2.5)
    line(px(10) + 12, py(20), px(10) + 38, py(20), BLUE, 2)
    text(px(10) + 47, py(20) + 8, "(10, 20)", 25, BLUE, weight="bold")
    text(px(2.1), py(19), "Exact", 22, BLUE, weight="bold")
    text(px(2.1), py(16), "envelope", 22, BLUE, weight="bold")
    text(px(.8), py(1.5), "10 s cap", 18, AMBER, weight="bold")

    # Independent passenger constraints explain the geometry and service times.
    rx, rw = 805, 645
    rect(rx, 678, rw, 194, "#f5f8fb", RULE, 7)
    text(rx + 22, 714, "Boarding-deadline ledger", 28, INK, weight="bold")
    columns = (rx + 22, rx + 290, rx + 417, rx + 555)
    for xx, label in zip(columns, ("Passenger", "Base", "Deadline", "Slack")):
        text(xx, 751, label, 20, MUTED, "start" if xx == columns[0] else "middle")
    for yy, label, values, color in (
            (792, "A: bottom, up", (23, 33, 10), TEAL),
            (838, "B: floor 0, down", (127, 157, 30), WINE)):
        text(columns[0], yy, label, 23, color, weight="bold")
        for xx, value in zip(columns[1:], values):
            text(xx, yy, f"{value} s", 23, color, "middle", "bold")

    rect(rx, 889, rw, 167, "#edf4fb", "#b9ccdf", 7)
    text(rx + 22, 923, "A pays x. B pays x + y.", 25, INK, weight="bold")
    text(rx + 22, 958, "23 + x ≤ 33;   127 + x + y ≤ 157", 25, INK)
    text(rx + 22, 1000, "x ≤ 10,   x + y ≤ 30", 30, BLUE, weight="bold")
    text(rx + 22, 1034, "with x ≥ 0 and y ≥ 0", 23, BLUE)

    rect(rx, 1073, rw, 112, "#fffaf0", "#ded0b3", 7)
    text(rx + 22, 1107, "Uniform total cap: x + y ≤ 10 s", 25, AMBER, weight="bold")
    text(rx + 22, 1140, "Exact plan: 10 + 20 = 30 s of holding", 25, BLUE, weight="bold")
    text(rx + 22, 1171, "A's completed boarding no longer limits the later hold.", 20, INK)

    line(50, 1205, 1450, 1205)
    text(50, 1235, "Assumptions: fixed route, reserved seats, bounded normal leg costs, and holds only at the two marked events.", 20, MUTED)
    text(50, 1262, "Shown times use the stated budgets exactly; smaller normal costs give earlier service. Inputs are illustrative.", 20, MUTED)
    text(50, 1289, "Classical forward-time slack, illustrated. Synthetic baseline comparison; no dispatch-superiority claim.", 19, MUTED)
    text(1450, 1289, "Dom the Developer", 19, MUTED, "end")

    add('</g></svg>')
    target = ROOT / "hold-certificate.svg"
    target.write_text("\n".join(PARTS) + "\n", encoding="utf-8")
    return target


def main() -> None:
    svg = create_svg()
    inkscape = shutil.which("inkscape")
    if not inkscape:
        raise SystemExit(f"Wrote {svg}. Install Inkscape to export PNG and PDF.")
    subprocess.run([inkscape, str(svg), "--export-type=pdf", "--export-text-to-path",
                    f"--export-filename={ROOT / 'hold-certificate.pdf'}"], check=True)
    subprocess.run([inkscape, str(svg), "--export-type=png", "--export-width=3000",
                    f"--export-filename={ROOT / 'hold-certificate.png'}"], check=True)
    print(f"Created {WIDTH}×{HEIGHT} SVG, 3000×2600 PNG, and vector PDF in {ROOT}")


if __name__ == "__main__":
    main()
