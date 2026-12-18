"""Render the last six months of public GitHub contribution activity."""

from calendar import monthrange
from datetime import date, datetime, timedelta, timezone
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen

COLORS = ("#212d3d", "#174a53", "#1c7479", "#279e9c", "#68d8c7")
OUTPUT = Path(__file__).resolve().parents[1] / "assets/github-contributions.svg"


class ContributionDays(HTMLParser):
    def __init__(self):
        super().__init__()
        self.levels = {}

    def handle_starttag(self, tag, attrs):
        cell = dict(attrs)
        if tag == "td" and "data-date" in cell and "data-level" in cell:
            level = int(cell["data-level"])
            if not 0 <= level < len(COLORS):
                raise ValueError(f"Unexpected contribution level: {level}")
            self.levels[date.fromisoformat(cell["data-date"])] = level


def public_levels(start, end):
    parser = ContributionDays()
    for year in range(start.year, end.year + 1):
        query = urlencode({
            "from": max(start, date(year, 1, 1)).isoformat(),
            "to": min(end, date(year, 12, 31)).isoformat(),
        })
        with urlopen(f"https://github.com/users/iamsamrz/contributions?{query}", timeout=30) as response:
            parser.feed(response.read().decode("utf-8"))
    parser.close()
    return parser.levels


def render(start, end, levels):
    first_sunday = start - timedelta(days=(start.weekday() + 1) % 7)
    weeks = (end - first_sunday).days // 7 + 1
    width = 36 + weeks * 17
    period = f"{start:%b %d, %Y} – {end:%b %d, %Y}"
    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} 170" width="{width}" height="170" role="img" aria-labelledby="title description">',
        '<title id="title">Six months of GitHub contributions</title>',
        f'<desc id="description">{period}. Brighter squares indicate more activity.</desc>',
        f'<rect width="{width}" height="170" rx="12" fill="#111b29"/>',
        '<g fill="#dce9f5" font-family="system-ui,sans-serif" font-size="13">',
    ]
    for year in range(start.year, end.year + 1):
        for month in range(1, 13):
            day = date(year, month, 1)
            if start <= day <= end:
                x = 18 + ((day - first_sunday).days // 7) * 17
                lines.append(f'<text x="{x}" y="25">{day:%b}</text>')
    lines.append("</g>")
    for offset in range((end - start).days + 1):
        day = start + timedelta(days=offset)
        week, weekday = divmod((day - first_sunday).days, 7)
        x, y = 18 + week * 17, 36 + weekday * 15
        lines.append(f'<rect x="{x}" y="{y}" width="13" height="12" rx="2" fill="{COLORS[levels[day]]}"/>')
    legend = width - 153
    lines.extend([
        '<g fill="#dce9f5" font-family="system-ui,sans-serif" font-size="12">',
        f'<text x="18" y="155">{period}</text>',
        f'<text x="{legend}" y="155">Less</text><text x="{legend + 108}" y="155">More</text>',
        '</g>',
    ])
    for index, color in enumerate(COLORS):
        lines.append(f'<rect x="{legend + 29 + index * 15}" y="144" width="12" height="12" rx="2" fill="{color}"/>')
    lines.append("</svg>")
    return "\n".join(lines) + "\n"


def main():
    # End at the last complete UTC day so same-day data does not fluctuate.
    end = datetime.now(timezone.utc).date() - timedelta(days=1)
    year, month_index = divmod(end.year * 12 + end.month - 7, 12)
    month = month_index + 1
    start = date(year, month, min(end.day, monthrange(year, month)[1])) + timedelta(days=1)
    svg = render(start, end, public_levels(start, end))
    OUTPUT.write_text(svg, encoding="utf-8")
    print(f"Rendered public contribution activity for {start} through {end}.")


if __name__ == "__main__":
    main()
