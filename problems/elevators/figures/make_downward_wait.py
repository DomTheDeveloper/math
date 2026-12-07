#!/usr/bin/env python3
"""Rebuild the precise downward-call storyboard (SVG, vector PDF, PNG).

Public byline: Dom the Developer.
Python's standard library writes the editable SVG. Inkscape exports PDF and PNG.
Run: python3 figures/make_downward_wait.py

The timing model stops at every visited floor except the upward pass at floor 0.
Both clocks start at a door closure/departure. Acceleration is included in tau.
"""

from __future__ import annotations

import html
from pathlib import Path
import shutil
import subprocess


ROOT = Path(__file__).resolve().parent
WIDTH, HEIGHT = 1500, 1120
INK = "#20242b"
MUTED = "#505966"
RULE = "#c8cbd0"
BLUE = "#173f72"
TEAL = "#20736b"
WINE = "#73374b"
PARTS: list[str] = []


def add(svg: str) -> None:
    PARTS.append(svg)


def text(x: float, y: float, value: str, size: float = 23,
         color: str = INK, anchor: str = "start", weight: str = "normal") -> None:
    add(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" '
        f'text-anchor="{anchor}" font-weight="{weight}">{html.escape(value)}</text>')


def line(x1: float, y1: float, x2: float, y2: float, color: str = RULE,
         width: float = 1.5, marker: str | None = None) -> None:
    ending = f' marker-end="url(#{marker})"' if marker else ""
    add(f'<path d="M {x1} {y1} L {x2} {y2}" fill="none" stroke="{color}" '
        f'stroke-width="{width}" stroke-linecap="round"{ending}/>')


def person(x: float, floor_y: float, small: bool = False) -> None:
    scale = .72 if small else 1
    add(f'<g transform="translate({x} {floor_y}) scale({scale})" '
        f'stroke="{WINE}" stroke-width="3" stroke-linecap="round" fill="none">')
    add('<circle cx="0" cy="-31" r="5.7" fill="#73374b" stroke="none"/>')
    add('<path d="M 0 -23 V -11 M -12 -15 L 0 -21 L 12 -15 '
        'M 0 -11 L -9 0 M 0 -11 L 9 0"/>')
    add('</g>')


def panel(x: float, top: float, width: float, number: int, title: str,
          time: int, car_floor: int, direction: str, detail: str,
          boarded: bool = False, just_left: bool = False) -> None:
    height = 354
    cx = x + width * .45
    floor_top = top + 87
    floor_y = lambda f: floor_top + (3 - f) * 36
    obs_y = floor_y(0)
    add(f'<rect x="{x}" y="{top}" width="{width}" height="{height}" '
        'rx="10" fill="#fbfcfd" stroke="#d9dde2" stroke-width="1.5"/>')
    text(x + width / 2, top + 29, f"{number}. {title}",
         22 if width >= 300 else 18.5, INK, "middle", "bold")
    add(f'<rect x="{cx - 74}" y="{obs_y - 17}" width="{width * .78}" '
        'height="33" rx="3" fill="#f4eaf0"/>')
    add(f'<rect x="{cx - 34}" y="{floor_top - 25}" width="68" height="214" '
        'rx="3" fill="#edf1f5" stroke="#c8cbd0" stroke-width="1.5"/>')
    for f in range(-2, 4):
        fy = floor_y(f)
        color = WINE if f == 0 else RULE
        line(cx - 60, fy, cx + 112, fy, color, 2 if f == 0 else 1)
        text(cx - 70, fy + 7, f"+{f}" if f > 0 else str(f).replace("-", "−"),
             21, WINE if f == 0 else MUTED, "end", "bold" if f == 0 else "normal")
        if f != 0:
            add(f'<circle cx="{cx + 39}" cy="{fy}" r="4" fill="#85909a"/>')
        else:
            add(f'<circle cx="{cx + 39}" cy="{fy}" r="4.5" fill="white" '
                f'stroke="{WINE}" stroke-width="2"/>')
    if not boarded:
        person(cx + 85, obs_y)
        text(cx + 85, obs_y + 29, "wait ↓", 18, WINE, "middle")
    fy = floor_y(car_floor) + (13 if just_left else 0)
    car_color = TEAL if direction == "down" else BLUE
    add(f'<rect x="{cx - 29}" y="{fy - 34}" width="58" height="34" rx="3" '
        f'fill="#e4f0ee" stroke="{car_color}" stroke-width="2.7"/>')
    line(cx, fy - 31, cx, fy - 3, "#9ab4ba", 1)
    if boarded:
        person(cx, fy - 2, small=True)
        text(cx + 85, obs_y - 8, "board", 20, TEAL, "middle", "bold")
        line(cx + 72, obs_y - 1, cx + 40, obs_y - 1, TEAL, 2.5, "arrow-teal")
    if direction == "up":
        line(cx - 48, fy - 2, cx - 48, fy - 44, BLUE, 3, "arrow-blue")
    elif direction == "down":
        line(cx - 48, fy - 44, cx - 48, fy - 2, TEAL, 3, "arrow-teal")
    else:
        add(f'<path d="M {cx-48} {fy-12} V {fy-34} '
            f'Q {cx-48} {fy-49} {cx-31} {fy-49} H {cx+31} '
            f'Q {cx+48} {fy-49} {cx+48} {fy-34} V {fy-12}" '
            f'fill="none" stroke="{BLUE}" stroke-width="3" '
            'marker-end="url(#arrow-blue)"/>')
    text(x + width / 2, top + 312, f"t = {time} s", 29, car_color, "middle", "bold")
    text(x + width / 2, top + 340, detail, 20, MUTED, "middle")


def check_times() -> None:
    """Independently accumulate the floor sequence and dwell durations."""
    tau, delta = 3, 5
    conditional = [(-1, True), (0, False), (1, True), (2, True),
                   (3, True), (2, True), (1, True), (0, False)]
    elapsed, arrivals = 0, []
    for floor, stop in conditional:
        elapsed += tau
        arrivals.append((floor, elapsed))
        if stop:
            elapsed += delta
    assert arrivals[1] == (0, 11)
    assert arrivals[4] == (3, 30)
    assert arrivals[-1] == (0, 54)
    assert sum(stop for _, stop in conditional) == 6
    bottom_arrival = tau + delta + tau
    bottom_departure = bottom_arrival + delta
    assert bottom_arrival == 11 and bottom_departure == 16
    assert [bottom_departure + t for t in (11, 30, 54)] == [27, 46, 70]
    assert 8 * tau + 6 * delta == 54
    assert 10 * tau + 8 * delta == 70


def build() -> None:
    check_times()
    add('<?xml version="1.0" encoding="UTF-8"?>')
    add(f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" '
        f'viewBox="0 0 {WIDTH} {HEIGHT}" role="img" aria-labelledby="title desc">')
    add('<title id="title">Waiting for a downward elevator: two left-to-right journeys</title>')
    add('<desc id="desc">Every stage shows an elevator cabin and a person on floor zero. '
        'The first row begins as the car departs floor minus two going up: it passes the person '
        'without stopping at eleven seconds, reaches the top at thirty, and returns downward '
        'to board the person at fifty-four. The second row starts just after the person misses '
        'the downward doors at zero seconds: the car departs the bottom at sixteen, passes '
        'upward at twenty-seven, reaches the top at forty-six, and returns to board at seventy. '
        'Travel is three seconds per floor and dwell is five seconds per stop. The upward pass '
        'at floor zero is skipped; all other visited floors stop. Dom the Developer.</desc>')
    add('<defs>')
    for name, color in [("blue", BLUE), ("teal", TEAL), ("muted", MUTED)]:
        add(f'<marker id="arrow-{name}" viewBox="0 0 10 10" refX="8" refY="5" '
            'markerWidth="6" markerHeight="6" orient="auto-start-reverse">'
            f'<path d="M 0 0 L 10 5 L 0 10 z" fill="{color}"/></marker>')
    add('</defs>')
    add(f'<rect width="{WIDTH}" height="{HEIGHT}" fill="white"/>')
    add('<g font-family="DejaVu Sans, Arial, sans-serif">')
    text(30, 43, "Waiting for the elevator going DOWN", 34, INK, weight="bold")
    text(30, 80, "N = 2 below · M = 3 above · travel τ = 3 s per floor · dwell δ = 5 s per stop", 24, MUTED)
    text(30, 115, "Stop at all visited floors except the upward pass at 0. Space is available when the car returns.", 22, MUTED)
    line(30, 132, 1470, 132, RULE, 1.5)
    text(30, 171, "A. Car has just left the bottom going up", 28, BLUE, weight="bold")
    first = [(25, "Bottom departure", 0, -2, "up", "doors have closed"),
             (395, "Passes you upward", 11, 0, "up", "your down call waits"),
             (765, "Top: turn around", 30, 3, "turn", "5 s dwell, then down"),
             (1135, "Returns downward", 54, 0, "down", "doors open: board")]
    for i, (x, title, t, floor, direction, detail) in enumerate(first, start=1):
        panel(x, 193, 330, i, title, t, floor, direction, detail, boarded=(i == 4))
        if i < 4:
            line(x + 340, 389, x + 360, 389, MUTED, 2.5, "arrow-muted")
    text(30, 587, "8 floor moves + 6 intervening stops = 8(3) + 6(5) = 54 s", 26, BLUE, weight="bold")
    text(30, 618, "Route: −N ↑ 0 ↑ M ↓ 0.  Conditional wait W = (N + 2M)τ + (N + 2M − 2)δ", 23, MUTED)
    line(30, 634, 1470, 634, RULE, 1.5)
    text(30, 674, "B. Longest wait: you just missed the downward doors", 28, WINE, weight="bold")
    second = [(25, "Just missed it", 0, 0, "down", "car leaves you behind"),
              (323, "Bottom departure", 16, -2, "up", "arrive 11 s; leave 16 s"),
              (621, "Passes you upward", 27, 0, "up", "your down call waits"),
              (919, "Top: turn around", 46, 3, "turn", "5 s dwell, then down"),
              (1217, "Boards you", 70, 0, "down", "doors open: board")]
    for i, (x, title, t, floor, direction, detail) in enumerate(second, start=1):
        panel(x, 690, 258, i, title, t, floor, direction, detail,
              boarded=(i == 5), just_left=(i == 1))
        if i < 5:
            line(x + 270, 886, x + 285, 886, MUTED, 2.5, "arrow-muted")
    text(30, 1080, "10 floor moves + 8 intervening stops = 10(3) + 8(5) = 70 s", 26, WINE, weight="bold")
    text(30, 1110, "Global closed-door supremum: 2(N + M)τ + [2(N + M) − 2]δ.  N, M ≥ 1.", 21, MUTED)
    text(1470, 1110, "Dom the Developer", 18, MUTED, "end")
    add('</g></svg>')
    svg_path = ROOT / "downward-wait.svg"
    svg_path.write_text("\n".join(PARTS) + "\n", encoding="utf-8")
    inkscape = shutil.which("inkscape")
    if not inkscape:
        raise SystemExit(f"Wrote {svg_path}; install Inkscape to export PDF and PNG.")
    subprocess.run([inkscape, str(svg_path), "--export-type=pdf", "--export-text-to-path",
                    f"--export-filename={ROOT / 'downward-wait.pdf'}"], check=True)
    subprocess.run([inkscape, str(svg_path), "--export-type=png", "--export-width=3000",
                    f"--export-filename={ROOT / 'downward-wait.png'}"], check=True)
    print(f"Created SVG {WIDTH}×{HEIGHT}, vector PDF, and PNG 3000×2240 in {ROOT}")


if __name__ == "__main__":
    build()
