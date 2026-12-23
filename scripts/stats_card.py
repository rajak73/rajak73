#!/usr/bin/env python3
"""Build the profile stats card (light and dark SVG) from live GitHub data.

Every number comes from the GitHub GraphQL API at build time, so the card
never shows anything that isn't true. Needs GITHUB_TOKEN and USERNAME.
Usage: stats_card.py OUTPUT_DIR
"""
import json
import os
import sys
import urllib.request
from html import escape

API = "https://api.github.com/graphql"

QUERY = """
query($login: String!, $merged: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar { totalContributions }
      totalCommitContributions
      totalPullRequestContributions
      totalPullRequestReviewContributions
    }
    repositories(ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC, first: 100) {
      totalCount
      nodes {
        stargazerCount
        languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
          edges { size node { name color } }
        }
      }
    }
  }
  upstream: search(query: $merged, type: ISSUE) { issueCount }
}
"""


def fetch(token: str, login: str) -> dict:
    body = json.dumps({
        "query": QUERY,
        "variables": {"login": login, "merged": f"author:{login} is:pr is:merged -user:{login}"},
    }).encode()
    req = urllib.request.Request(API, data=body, headers={
        "Authorization": f"bearer {token}",
        "Content-Type": "application/json",
        "User-Agent": "profile-stats-card",
    })
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.load(resp)
    if data.get("errors"):
        raise RuntimeError(data["errors"])
    return data["data"]


def summarize(data: dict) -> dict:
    user = data["user"]
    cc = user["contributionsCollection"]
    repos = user["repositories"]
    sizes: dict[str, list] = {}
    for repo in repos["nodes"]:
        for edge in repo["languages"]["edges"]:
            name = edge["node"]["name"]
            color = edge["node"]["color"] or "#8b949e"
            entry = sizes.setdefault(name, [0, color])
            entry[0] += edge["size"]
    total = sum(v[0] for v in sizes.values()) or 1
    top = sorted(sizes.items(), key=lambda kv: kv[1][0], reverse=True)[:6]
    short = {"Jupyter Notebook": "Jupyter", "Dockerfile": "Docker"}
    langs = [(short.get(name, name), val[1], val[0] / total * 100) for name, val in top]
    return {
        "contributions": cc["contributionCalendar"]["totalContributions"],
        "commits": cc["totalCommitContributions"],
        "prs": cc["totalPullRequestContributions"],
        "repos": repos["totalCount"],
        "upstream": data["upstream"]["issueCount"],
        "langs": langs,
    }


THEMES = {
    "light": {"bg": "#ffffff", "border": "#d0d7de", "title": "#1f2328", "text": "#59636e",
              "value": "#1f2328", "accent": "#8b5cf6", "track": "#eaeef2"},
    "dark": {"bg": "#0d1117", "border": "#30363d", "title": "#e6edf3", "text": "#8b949e",
             "value": "#e6edf3", "accent": "#a78bfa", "track": "#21262d"},
}


def render(s: dict, theme: str) -> str:
    t = THEMES[theme]
    font = "Segoe UI, Helvetica, Arial, sans-serif"
    tiles = [
        (f"{s['contributions']:,}", "contributions in the last year"),
        (f"{s['commits']:,}", "commits in the last year"),
        (f"{s['prs']:,}", "pull requests in the last year"),
        (f"{s['repos']:,}", "public repositories"),
        (f"{s['upstream']:,}", "PRs merged into other projects"),
    ]
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="250" viewBox="0 0 1000 250" '
        f'role="img" aria-label="GitHub stats">',
        "<style>.fade{opacity:0;animation:f .8s ease forwards}"
        "@keyframes f{to{opacity:1}}"
        ".grow{transform:scaleX(0);transform-origin:left;animation:g 1.2s ease forwards}"
        "@keyframes g{to{transform:scaleX(1)}}</style>",
        f'<rect x="0.5" y="0.5" width="999" height="249" rx="14" fill="{t["bg"]}" stroke="{t["border"]}"/>',
        f'<text x="32" y="44" font-family="{font}" font-size="20" font-weight="700" fill="{t["title"]}">'
        f"GitHub at a glance</text>",
        f'<text x="32" y="66" font-family="{font}" font-size="12" fill="{t["text"]}">'
        f"Live numbers from the GitHub API, refreshed every day</text>",
    ]
    # Stat tiles: two columns on the left.
    for i, (value, label) in enumerate(tiles):
        col, row = divmod(i, 3)
        x, y = 32 + col * 250, 112 + row * 50
        delay = 0.1 * i
        out.append(
            f'<g class="fade" style="animation-delay:{delay:.1f}s">'
            f'<text x="{x}" y="{y}" font-family="{font}" font-size="26" font-weight="700" fill="{t["value"]}">{escape(value)}</text>'
            f'<text x="{x}" y="{y + 18}" font-family="{font}" font-size="12" fill="{t["text"]}">{escape(label)}</text></g>'
        )
    # Language bar on the right.
    lx, lw = 560, 408
    out.append(f'<text x="{lx}" y="44" font-family="{font}" font-size="16" font-weight="700" fill="{t["title"]}">'
               f"Languages across public repos</text>")
    out.append(f'<rect x="{lx}" y="62" width="{lw}" height="10" rx="5" fill="{t["track"]}"/>')
    out.append(f'<clipPath id="bar"><rect x="{lx}" y="62" width="{lw}" height="10" rx="5"/></clipPath>')
    out.append('<g clip-path="url(#bar)" class="grow">')
    x = lx
    for name, color, pct in s["langs"]:
        w = lw * pct / 100
        out.append(f'<rect x="{x:.1f}" y="62" width="{w:.1f}" height="10" fill="{color}"/>')
        x += w
    out.append("</g>")
    for i, (name, color, pct) in enumerate(s["langs"]):
        col, row = divmod(i, 3)
        x, y = lx + col * 205, 104 + row * 34
        out.append(
            f'<g class="fade" style="animation-delay:{0.4 + 0.1 * i:.1f}s">'
            f'<circle cx="{x + 6}" cy="{y - 5}" r="6" fill="{color}"/>'
            f'<text x="{x + 20}" y="{y}" font-family="{font}" font-size="14" fill="{t["value"]}">{escape(name)}</text>'
            f'<text x="{x + 195}" y="{y}" text-anchor="end" font-family="{font}" font-size="13" fill="{t["text"]}">{pct:.1f}%</text></g>'
        )
    out.append("</svg>")
    return "\n".join(out)


def main() -> None:
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "dist"
    os.makedirs(out_dir, exist_ok=True)
    if os.environ.get("STATS_FIXTURE"):
        with open(os.environ["STATS_FIXTURE"]) as fh:
            stats = json.load(fh)
    else:
        stats = summarize(fetch(os.environ["GITHUB_TOKEN"], os.environ["USERNAME"]))
    for theme, name in (("light", "stats.svg"), ("dark", "stats-dark.svg")):
        with open(os.path.join(out_dir, name), "w") as fh:
            fh.write(render(stats, theme))
    print(json.dumps({k: v for k, v in stats.items() if k != "langs"}))


if __name__ == "__main__":
    main()
