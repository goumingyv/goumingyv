"""Render the public GitHub calendar with GitHub CLI and the public contribution grid."""
from datetime import date, timedelta
from html.parser import HTMLParser
import subprocess
from pathlib import Path
import re
import sys
from urllib.request import Request, urlopen

OWNER = "goumingyv"


def read(url):
    req = Request(url, headers={"User-Agent": "goumingyv-profile-calendar"})
    with urlopen(req, timeout=25) as response:
        return response.read().decode()


class Calendar(HTMLParser):
    def __init__(self):
        super().__init__()
        self.days = {}

    def handle_starttag(self, tag, attrs):
        props = dict(attrs)
        if tag == "td" and "data-date" in props and "data-level" in props:
            self.days[date.fromisoformat(props["data-date"])] = int(props["data-level"])


def render(days, repos, count):
    label = "contribution" if count == "1" else "contributions"
    last = max(days)
    first = min(days)
    start = first - timedelta(days=(first.weekday() + 1) % 7)
    colors = ["#20364b", "#166f71", "#1d998c", "#35c3aa", "#67f2cc"]
    width = ((last - start).days // 7 + 1) * 16 + 64
    parts = [f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="220" viewBox="0 0 {width} 220" role="img">
<title>{repos} public repositories and {count} {label} in the last year</title>
<rect width="100%" height="100%" rx="14" fill="#0d1e30"/>
<g font-family="DejaVu Sans Mono,monospace" font-size="17" fill="#caddf1">
<text x="32" y="39"><tspan fill="#51efcd" font-weight="bold">{repos}</tspan> public repos</text>
<text x="245" y="39"><tspan fill="#51efcd" font-weight="bold">{count}</tspan> {label} · past year</text>
<text x="{width-32}" y="39" text-anchor="end" fill="#98b3cf">{last.isoformat()}</text>''']
    for day, level in sorted(days.items()):
        x, y = divmod((day - start).days, 7)
        parts.append(f'<rect x="{34+16*x}" y="{64+16*y}" width="12" height="12" rx="3" fill="{colors[level]}"/>')
    # Trace the actual active dates. The snake is an overlay, never a calendar cell.
    route = [(40, 194)]
    for day, level in sorted(days.items()):
        if level:
            x, y = divmod((day - start).days, 7)
            x, y = 40 + 16*x, 70 + 16*y
            route.extend([(x, route[-1][1]), (x, y)])
    route.extend([(width-24, route[-1][1]), (width-24, 194), (40, 194)])
    path = "M" + "L".join(f"{x} {y}" for x,y in route)
    for i in reversed(range(9)):
        color = "#ffbc70" if i else "#ffe1a8"
        parts.append(f'<g opacity="{1-i*.08:.2f}"><animateMotion dur="18s" begin="{-1+i*.13:.2f}s" repeatCount="indefinite" rotate="auto" path="{path}"/><rect x="-6" y="-6" width="12" height="12" rx="4" fill="{color}"/>')
        if i == 0:
            parts.append('<path d="M2-3v1m0 4v1" stroke="#102035" stroke-width="2" stroke-linecap="round"/>')
        parts.append('</g>')
    return '\n'.join(parts) + '</g></svg>\n'


if __name__ == "__main__":
    html = read(f"https://github.com/users/{OWNER}/contributions")
    cal = Calendar()
    cal.feed(html)
    result = re.search(r'([0-9,]+)\s+contributions?\s+in the last year', html)
    if len(cal.days) < 350 or not result:
        raise ValueError("Incomplete calendar, preserving last published image")
    repos = subprocess.check_output(["gh", "api", f"users/{OWNER}", "--jq", ".public_repos"], text=True)
    Path(sys.argv[1]).write_text(render(cal.days, int(repos), result.group(1)))
