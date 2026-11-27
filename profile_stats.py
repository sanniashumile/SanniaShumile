#!/usr/bin/env python3
"""Draws assets/github-stats.svg from the GitHub GraphQL API (standard library only).

In GitHub Actions:  GITHUB_TOKEN=... GH_LOGIN=<username> python3 scripts/profile_stats.py
Empty first card:   python3 scripts/profile_stats.py --placeholder
If the API call fails the script exits with an error and keeps the previous card.
"""
import datetime as dt
import json
import os
import sys
import urllib.request
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "assets" / "github-stats.svg"
INK, MUTED, PINK, BLUE = "#1C1A4A", "#50547F", "#D6246E", "#1F5BD8"
LEVELS = {
    "NONE": "#D9DCF0",
    "FIRST_QUARTILE": "#FFC2DC",
    "SECOND_QUARTILE": "#FF6FAE",
    "THIRD_QUARTILE": "#9B6BE8",
    "FOURTH_QUARTILE": "#1F5BD8",
}
LANG_COLORS = ["#D6246E", "#1F5BD8", "#FF7AB6", "#7DB4FF", "#8657E0"]
FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"

QUERY = """
query ($login: String!) {
  user(login: $login) {
    followers { totalCount }
    contributionsCollection {
      totalCommitContributions
      totalPullRequestContributions
      totalIssueContributions
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount contributionLevel } }
      }
    }
    repositories(first: 100, ownerAffiliations: OWNER, privacy: PUBLIC, isFork: false) {
      totalCount
      nodes {
        stargazerCount
        languages(first: 10, orderBy: {field: SIZE, direction: DESC}) { edges { size node { name } } }
      }
    }
  }
}
"""


def fetch(login, token):
    request = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": login}}).encode(),
        headers={"Authorization": f"bearer {token}", "User-Agent": "profile-stats"},
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        payload = json.load(response)
    if payload.get("errors") or not (payload.get("data") or {}).get("user"):
        sys.exit(f"GitHub API error: {payload.get('errors') or 'user not found'}")
    return payload["data"]["user"]


def streaks(counts):
    """Returns (current, longest). A day that is still empty today does not break a streak."""
    longest = run = 0
    for count in counts:
        run = run + 1 if count else 0
        longest = max(longest, run)
    tail = counts[:-1] if counts and not counts[-1] else counts
    current = 0
    for count in reversed(tail):
        if not count:
            break
        current += 1
    return current, longest


def text(x, y, value, size=22, fill=INK, weight=500, anchor="start"):
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{weight}" '
            f'text-anchor="{anchor}">{escape(str(value))}</text>')


def render(user):
    """user is None for the placeholder card shown before the first sync."""
    if user:
        activity = user["contributionsCollection"]
        calendar = activity["contributionCalendar"]
        weeks = [week["contributionDays"] for week in calendar["weeks"]]
        current, longest = streaks([day["contributionCount"] for week in weeks for day in week])
        repos = user["repositories"]
        headline = [
            (calendar["totalContributions"], "contributions"),
            (current, "current streak (days)"),
            (longest, "longest streak (days)"),
            (repos["totalCount"], "public repositories"),
        ]
        detail = [
            (activity["totalCommitContributions"], "commits"),
            (activity["totalPullRequestContributions"], "pull requests"),
            (activity["totalIssueContributions"], "issues"),
            (sum(repo["stargazerCount"] for repo in repos["nodes"]), "stars"),
            (user["followers"]["totalCount"], "followers"),
        ]
        sizes = {}
        for repo in repos["nodes"]:
            for edge in repo["languages"]["edges"]:
                name = edge["node"]["name"]
                sizes[name] = sizes.get(name, 0) + edge["size"]
    else:
        weeks = [[{"contributionLevel": "NONE"}] * 7 for _ in range(53)]
        headline = [("–", "contributions"), ("–", "current streak (days)"),
                    ("–", "longest streak (days)"), ("–", "public repositories")]
        detail = [("–", label) for label in ("commits", "pull requests", "issues", "stars", "followers")]
        sizes = {}

    out = ['<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFE6F1"/>'
           '<stop offset="1" stop-color="#E3EEFF"/></linearGradient><clipPath id="bar">'
           '<rect x="40" y="474" width="1120" height="18" rx="9"/></clipPath></defs>'
           '<rect width="1200" height="580" rx="24" fill="url(#bg)"/>',
           text(40, 56, "GitHub activity, past 12 months", 32, INK, 800)]
    if user:
        out.append(text(1160, 56, f"Updated {dt.date.today():%d %b %Y}", 20, MUTED, 500, "end"))
    else:
        out.append(text(1160, 56, "Run the “Update profile stats” action to load", 20, PINK, 700, "end"))

    for i, (value, label) in enumerate(headline):
        x = 40 + i * 285
        out.append(text(x, 132, value, 62, PINK if i % 2 == 0 else BLUE, 800))
        out.append(text(x, 166, label, 21, MUTED, 600))

    for w, week in enumerate(weeks[-53:]):
        for d, day in enumerate(week):
            # The first week can be partial, so place days by weekday when a date is present.
            row = (dt.date.fromisoformat(day["date"]).weekday() + 1) % 7 if "date" in day else d
            out.append(f'<rect class="d" style="animation-delay:{w * 0.025:.3f}s" x="{44 + w * 21}" '
                       f'y="{196 + row * 21}" width="17" height="17" rx="4" fill="{LEVELS[day["contributionLevel"]]}"/>')

    for i, (value, label) in enumerate(detail):
        x = 40 + i * 228
        out.append(f'<text x="{x}" y="396" font-size="22" fill="{MUTED}"><tspan font-size="30" font-weight="800" '
                   f'fill="{INK}">{escape(str(value))}</tspan><tspan dx="9">{label}</tspan></text>')

    out.append(text(40, 450, "Languages in public repositories", 23, INK, 700))
    out.append('<rect x="40" y="474" width="1120" height="18" rx="9" fill="#FFFFFF"/>')
    total = sum(sizes.values())
    if total:
        ranked = sorted(sizes.items(), key=lambda item: -item[1])
        top = ranked[:4]
        if len(ranked) > 4:
            top.append(("Other", sum(size for _, size in ranked[4:])))
        x, lx = 40.0, 40
        for i, (name, size) in enumerate(top):
            width = 1120 * size / total
            out.append(f'<rect clip-path="url(#bar)" x="{x:.1f}" y="474" width="{width:.1f}" height="18" fill="{LANG_COLORS[i]}"/>')
            x += width
            label = f"{name[:16]} {100 * size / total:.1f}%"
            out.append(f'<circle cx="{lx + 8}" cy="529" r="8" fill="{LANG_COLORS[i]}"/>')
            out.append(text(lx + 24, 536, label, 20, MUTED, 600))
            lx += 62 + len(label) * 11  # legend spacing follows the label length
    else:
        out.append(text(40, 536, "No language data yet", 20, MUTED))

    summary = ", ".join(f"{value} {label}" for value, label in headline + detail)
    style = ("<style>.d{animation:in .5s ease-out both}@keyframes in{from{opacity:.3}to{opacity:1}}"
             "@media (prefers-reduced-motion: reduce){.d{animation:none}}</style>")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="580" viewBox="0 0 1200 580" '
            f'role="img" font-family="{FONT}"><title>{escape("GitHub activity: " + summary)}</title>'
            f'{style}{"".join(out)}</svg>\n')


def main():
    if "--placeholder" in sys.argv:
        user = None
    else:
        user = fetch(os.environ["GH_LOGIN"], os.environ["GITHUB_TOKEN"])
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(render(user), encoding="utf-8")
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
