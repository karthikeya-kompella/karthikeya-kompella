"""Draws the contribution graph as a race: an F1 car laps every week and picks up each active day.

usage: python grandprix.py <github-user> <output.svg>
Standard library only. Reads the public contributions page, no token needed.
"""
import datetime
import re
import sys
import urllib.request
from pathlib import Path

PITCH, CELL, LEFT, TOP, OVER, SPEED = 15, 12, 30, 62, 11, 210
COLOURS = ["#232327", "#6e0f0c", "#a8120d", "#e10600", "#ffffff"]
TAKEN = "#34343a"


def fetch(user):
    request = urllib.request.Request(f"https://github.com/users/{user}/contributions",
                                     headers={"User-Agent": "profile-readme"})
    with urllib.request.urlopen(request, timeout=30) as response:
        return response.read().decode("utf-8")


def parse(html):
    days = {}
    for tag in re.findall(r"<td[^>]*data-date=[^>]*>", html):
        date = re.search(r'data-date="([\d-]+)"', tag).group(1)
        days[datetime.date.fromisoformat(date)] = int(re.search(r'data-level="(\d)"', tag).group(1))
    if not days:
        raise SystemExit("no contribution data found: GitHub may have changed the page")
    total = re.search(r"([\d,]+)\s+contributions?\s+in\s+the\s+last\s+year", html)
    return days, total.group(1) if total else ""


def car():
    """Top view, facing right, centred on 0,0."""
    wheels = "".join(f'<rect x="{x}" y="{y}" width="7" height="4" rx="1" fill="#0b0b0b" stroke="#bbb" stroke-width=".7"/>'
                     for x in (-10, 5) for y in (-9, 5))
    return (f'{wheels}<rect x="-14" y="-7" width="4" height="14" fill="#fff"/>'
            '<path d="M-11 -4H0L5 -2L14 -1V1L5 2L0 4H-11Z" fill="#e10600" stroke="#fff" stroke-width=".8"/>'
            '<rect x="12" y="-7" width="3" height="14" fill="#fff"/><circle cx="-2" r="2.6" fill="#ffd400"/>')


def build(days, total):
    first = min(days)
    first -= datetime.timedelta(days=(first.weekday() + 1) % 7)  # back to Sunday
    cells = {}
    for date, level in days.items():
        offset = (date - first).days
        cells[(offset // 7, offset % 7)] = level
    weeks = max(week for week, _ in cells) + 1
    width = LEFT * 2 + weeks * PITCH
    height = TOP + 7 * PITCH + 56

    top, bottom = TOP - OVER, TOP + 7 * PITCH - 3 + OVER
    points, along, reached = [], 0.0, {}
    for week in range(weeks):
        x = LEFT + week * PITCH + CELL / 2
        down = week % 2 == 0
        start, end = (top, bottom) if down else (bottom, top)
        if points:
            along += PITCH
        points += [(x, start), (x, end)]
        for day in range(7):
            reached[(week, day)] = along + abs(TOP + day * PITCH + CELL / 2 - start)
        along += bottom - top
    duration = along / SPEED
    path = "M" + "L".join(f"{x:g} {y:g}" for x, y in points)
    timing = f'dur="{duration:.2f}s" repeatCount="indefinite"'

    grid, pickups = [], []
    for (week, day), level in sorted(cells.items()):
        x, y = LEFT + week * PITCH, TOP + day * PITCH
        rect = f'<rect x="{x}" y="{y}" width="{CELL}" height="{CELL}" rx="2" fill="{COLOURS[level]}"'
        if level:
            at = reached[(week, day)] / along
            pickups.append(at)
            grid.append(f'{rect}><animate attributeName="fill" calcMode="discrete" values="{COLOURS[level]};{TAKEN}" '
                        f'keyTimes="0;{at:.4f}" {timing}/></rect>')
        else:
            grid.append(rect + "/>")

    # fuel bar fills one step per pickup
    bar_y, bar_w = TOP + 7 * PITCH + 24, weeks * PITCH - 3
    fuel = f'<rect x="{LEFT}" y="{bar_y}" width="{bar_w}" height="8" rx="4" fill="#232327"/>'
    if pickups:
        pickups.sort()
        widths = ";".join(["0"] + [f"{bar_w * (i + 1) / len(pickups):.1f}" for i in range(len(pickups))])
        times = ";".join(["0"] + [f"{t:.4f}" for t in pickups])
        fuel += (f'<rect x="{LEFT}" y="{bar_y}" width="0" height="8" rx="4" fill="#e10600">'
                 f'<animate attributeName="width" calcMode="discrete" values="{widths}" keyTimes="{times}" {timing}/></rect>')

    def follow(shape, lag):
        return (f'<g>{shape}<animateMotion path="{path}" rotate="auto" begin="-{(duration - lag) % duration:.3f}s" '
                f'{timing}/></g>')

    trail = "".join(follow(f'<circle r="{4 - i * .5}" fill="#e10600" opacity="{.5 - i * .08:.2f}"/>', .08 + i * .05)
                    for i in range(5))
    kerbs = "".join(f'<rect x="{x}" y="{y}" width="20" height="7" fill="{"#e10600" if (x // 20) % 2 == 0 else "#fff"}"/>'
                    for x in range(0, width, 20) for y in (0, height - 7))
    label = f"{total} contributions in the last year" if total else "contributions, last year"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">
<defs><clipPath id="card"><rect width="{width}" height="{height}" rx="10"/></clipPath></defs>
<g clip-path="url(#card)">
<rect width="{width}" height="{height}" fill="#111114"/>
{kerbs}
<g font-family="ui-monospace,Consolas,Menlo,monospace" font-size="13" font-weight="bold">
<text x="{LEFT}" y="32" fill="#fff" font-style="italic">THE CONTRIBUTION GRAND PRIX</text>
<text x="{width - LEFT}" y="32" fill="#e10600" text-anchor="end">{label}</text>
</g>
{"".join(grid)}
{fuel}
{trail}
{follow(car(), 0)}
</g>
</svg>
"""


if __name__ == "__main__":
    user, target = sys.argv[1], Path(sys.argv[2])
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(build(*parse(fetch(user))), encoding="utf-8")
    print(target, target.stat().st_size, "bytes")
