"""Show the latest public releases and authored, merged pull requests."""

import json
import os
import re
from datetime import datetime, timedelta, timezone
from html import escape
from pathlib import Path
from urllib.parse import urlencode, urlsplit
from urllib.request import Request, urlopen

LOGIN = "iamsamrz"
README = Path(__file__).resolve().parents[1] / "README.md"
START = "<!-- recent-public-activity:start -->"
END = "<!-- recent-public-activity:end -->"


def api(path, **params):
    headers = {"Accept": "application/vnd.github+json"}
    token = os.environ.get("PROFILE_ACTIVITY_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    url = f"https://api.github.com/{path}?{urlencode(params)}"
    with urlopen(Request(url, headers=headers), timeout=30) as response:
        return json.load(response)


def merged_pull_requests(today):
    for days in (7, 30, 365, 3650):
        since = today - timedelta(days=days)
        query = f"author:{LOGIN} is:pr is:merged is:public merged:>={since}"
        result = api("search/issues", q=query, per_page=100)
        if result["incomplete_results"] or result["total_count"] > 1000:
            raise ValueError("GitHub returned incomplete merged pull request results")
        items = result["items"]
        for page in range(2, (result["total_count"] + 99) // 100 + 1):
            items.extend(api("search/issues", q=query, per_page=100, page=page)["items"])
        if len(items) >= 3 or days == 3650:
            return [
                (item["pull_request"]["merged_at"], "Merged PR", item["title"], item["html_url"])
                for item in items
            ]


def recent_releases():
    releases = {}
    for page in (1, 2, 3):
        events = api(f"users/{LOGIN}/events/public", per_page=100, page=page)
        for event in events:
            if event["type"] != "ReleaseEvent" or event["payload"]["action"] != "published":
                continue
            release = event["payload"]["release"]
            url = release["html_url"]
            releases[url] = (
                release["published_at"],
                "Release",
                release.get("name") or release["tag_name"],
                url,
            )
        if len(events) < 100:
            break
    return list(releases.values())


def render(entries):
    lines = ["<ul>"]
    for timestamp, kind, title, url in entries:
        if urlsplit(url).scheme != "https" or urlsplit(url).netloc != "github.com":
            raise ValueError(f"Unexpected activity link: {url}")
        day = datetime.fromisoformat(timestamp.replace("Z", "+00:00")).strftime("%b %d, %Y")
        title = escape(" ".join(title.split()))
        lines.append(f'<li>{kind} · <a href="{escape(url)}">{title}</a> · {day}</li>')
    lines.append("</ul>")
    return "\n".join(lines)


def main():
    today = datetime.now(timezone.utc).date()
    entries = merged_pull_requests(today) + recent_releases()
    newest = sorted(entries, reverse=True)[:3]
    if len(newest) != 3:
        raise ValueError("Expected at least three public activity entries")
    original = README.read_text(encoding="utf-8")
    pattern = f"({re.escape(START)}).*?({re.escape(END)})"
    updated, count = re.subn(
        pattern, lambda match: f"{match[1]}\n{render(newest)}\n{match[2]}",
        original, flags=re.DOTALL,
    )
    if count != 1:
        raise ValueError("Expected one generated activity block in README.md")
    README.write_text(updated, encoding="utf-8")


if __name__ == "__main__":
    main()
