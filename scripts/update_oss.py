"""Fetch public merged external PRs for p1tap and regenerate OSS SVGs + README PR ledger."""

from __future__ import annotations

import html
import json
import os
import pathlib
import re
import urllib.parse
import urllib.request

USERNAME = "p1tap"
EXCLUDED_OWNERS = {"p1tap", "nu8b"}
MIN_STARS = 50
MAX_REPOS_IN_CARD = 5
MAX_RECENT_PRS = 3

ROOT = pathlib.Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
README_PATH = ROOT / "README.md"

START_MARKER = "<!-- OSS_PRS:START -->"
END_MARKER = "<!-- OSS_PRS:END -->"


def gh_get(path: str) -> dict:
    url = f"https://api.github.com{path}"
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": f"{USERNAME}-profile-sync",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fmt_stars(n: int) -> str:
    if n >= 100_000:
        return f"{round(n / 1000)}k"
    if n >= 1_000:
        return f"{n / 1000:.1f}k".replace(".0k", "k")
    return str(n)


def slugify_repo(full_name: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", full_name.lower()).strip("-")


def fetch_oss_data() -> dict:
    q_merged = urllib.parse.quote(
        f"type:pr author:{USERNAME} is:merged -user:{USERNAME} is:public"
    )
    merged_res = gh_get(f"/search/issues?q={q_merged}&sort=updated&order=desc&per_page=100")

    repos: dict[str, dict] = {}
    for item in merged_res.get("items", []):
        repo_url = item.get("repository_url", "")
        if "/repos/" not in repo_url:
            continue
        full_name = repo_url.split("/repos/", 1)[1]
        owner = full_name.split("/", 1)[0].lower()
        if owner in EXCLUDED_OWNERS:
            continue
        entry = repos.setdefault(
            full_name,
            {"full_name": full_name, "stars": 0, "prs": []},
        )
        entry["prs"].append(
            {
                "number": item["number"],
                "title": item["title"].strip(),
                "url": item["html_url"],
                "updated_at": item.get("updated_at", ""),
                "repo": full_name,
            }
        )

    for full_name, entry in repos.items():
        meta = gh_get(f"/repos/{full_name}")
        entry["stars"] = int(meta.get("stargazers_count", 0))
        entry["prs"].sort(key=lambda pr: pr["number"], reverse=True)

    ordered_repos = sorted(
        (r for r in repos.values() if r["stars"] >= MIN_STARS),
        key=lambda r: (r["stars"], len(r["prs"]), r["full_name"]),
        reverse=True,
    )
    total_merged = sum(len(r["prs"]) for r in ordered_repos)
    total_stars = sum(r["stars"] for r in ordered_repos)
    all_recent = sorted(
        (pr for r in ordered_repos for pr in r["prs"]),
        key=lambda pr: (pr["updated_at"], pr["number"]),
        reverse=True,
    )

    return {
        "repos": ordered_repos,
        "recent_prs": all_recent[:MAX_RECENT_PRS],
        "total_merged": total_merged,
        "total_stars": total_stars,
        "repo_count": len(ordered_repos),
    }


def render_star_pill_svg(stars: int) -> str:
    s_str = html.escape(fmt_stars(stars))
    w = max(58, 30 + len(s_str) * 7.2)
    return f"""<svg width="{w:.0f}" height="20" viewBox="0 0 {w:.0f} 20" fill="none" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <filter id="pill-glow" x="-60%" y="-60%" width="220%" height="220%">
      <feGaussianBlur stdDeviation="1.4" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
  </defs>
  <rect x="0.5" y="0.5" width="{w - 1:.0f}" height="19" rx="9.5" fill="#161b22" stroke="#e3b341" stroke-opacity="0.45"/>
  <text x="11" y="14" fill="#ffd866" filter="url(#pill-glow)" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="11">★</text>
  <text x="24" y="13.5" fill="#ffd866" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="10.5" font-weight="700">{s_str}</text>
</svg>
"""


def render_header_svg(theme: str, top_repo: dict | None) -> str:
    dark = theme == "dark"
    bg = "#0d1117" if dark else "#ffffff"
    border = "#21262d" if dark else "#d0d7de"
    divider = "#30363d" if dark else "#d0d7de"
    title_c = "#ffffff" if dark else "#1f2328"
    sub_c = "#d0d7de" if dark else "#24292f"
    muted_c = "#b1bac4" if dark else "#57606a"
    repo_c = "#f0f6fc" if dark else "#1f2328"
    star_c = "#ffd866" if dark else "#bf8700"
    star_num_c = "#ffd866" if dark else "#9a6700"
    grad_gold = "#f2cc60" if dark else "#d4a72c"
    grad_blue = "#58a6ff" if dark else "#0969da"
    grad_end = "#30363d" if dark else "#d0d7de"

    glow_def = (
        """    <filter id="glow-gold-hdr" x="-80%" y="-80%" width="260%" height="260%">
      <feGaussianBlur stdDeviation="2.6" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>"""
        if dark
        else ""
    )
    star_filter = ' filter="url(#glow-gold-hdr)"' if dark else ""

    repo_name = html.escape(top_repo["full_name"]) if top_repo else "stablyai/orca"
    star_str = html.escape(fmt_stars(top_repo["stars"])) if top_repo else "157k"
    repo_x = 68
    star_x = repo_x + len(repo_name) * 7.6 + 10
    num_x = star_x + 15
    tail_x = num_x + len(star_str) * 7.6 + 12

    return f"""<svg width="880" height="152" viewBox="0 0 880 152" fill="none" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="accent-line-{theme}" x1="0" y1="0" x2="880" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{grad_gold}" stop-opacity="0.95"/>
      <stop offset="38%" stop-color="{grad_blue}" stop-opacity="0.65"/>
      <stop offset="100%" stop-color="{grad_end}" stop-opacity="0"/>
    </linearGradient>
{glow_def}
  </defs>

  <rect x="0.5" y="0.5" width="879" height="151" rx="10" fill="{bg}" stroke="{border}"/>
  <rect x="1" y="1" width="878" height="2.5" rx="1.25" fill="url(#accent-line-{theme})"/>

  <text x="30" y="56" fill="{title_c}" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif" font-size="34" font-weight="700" letter-spacing="-0.9">Peerapat T.</text>
  <text x="232" y="56" fill="{muted_c}" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="14.5">/  AI Engineer</text>

  <text x="30" y="88" fill="{sub_c}" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif" font-size="15.5">Multi-agent orchestration, eval-gated LLM infrastructure, and production agent fleets.</text>

  <line x1="30" y1="108" x2="850" y2="108" stroke="{divider}" stroke-width="1"/>
  <text x="30" y="131" fill="{muted_c}" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="12">OSS:</text>
  <text x="{repo_x}" y="131" fill="{repo_c}" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="12" font-weight="600">{repo_name}</text>
  <text x="{star_x:.1f}" y="131" fill="{star_c}"{star_filter} font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="13.5">★</text>
  <text x="{num_x:.1f}" y="131" fill="{star_num_c}" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="12" font-weight="700">{star_str}</text>
  <text x="{tail_x:.1f}" y="131" fill="{muted_c}" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="12">·   TypeScript  /  Python  /  Kubernetes  /  SQLite  /  AWS &amp; Alibaba Cloud</text>
</svg>
"""


def render_oss_svg(theme: str, data: dict) -> str:
    dark = theme == "dark"
    bg = "#0d1117" if dark else "#ffffff"
    tile_bg = "#161b22" if dark else "#f6f8fa"
    border = "#21262d" if dark else "#d0d7de"
    gold_border = "#e3b341" if dark else "#d4a72c"
    text_hi = "#ffffff" if dark else "#1f2328"
    text_md = "#f0f6fc" if dark else "#24292f"
    muted = "#b1bac4" if dark else "#57606a"
    dim = "#8b949e" if dark else "#656d76"
    gold = "#ffd866" if dark else "#9a6700"
    gold_star = "#ffd866" if dark else "#bf8700"
    purple_text = "#d2a8ff" if dark else "#8250df"
    bar_start = "#8957e5" if dark else "#8250df"
    bar_end = "#f2cc60" if dark else "#d4a72c"

    glow_def = (
        """    <filter id="dash-gold-glow" x="-60%" y="-60%" width="220%" height="220%">
      <feGaussianBlur stdDeviation="2.0" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>"""
        if dark
        else ""
    )
    star_filter = ' filter="url(#dash-gold-glow)"' if dark else ""

    repos = data["repos"][:MAX_REPOS_IN_CARD]
    max_prs = max((len(r["prs"]) for r in repos), default=1)
    row_h = 34
    base_y = 152
    height = max(196, base_y + len(repos) * row_h + 16)

    total_merged = data["total_merged"]
    total_stars_str = fmt_stars(data["total_stars"])
    repo_count = data["repo_count"]
    repo_label = "repository" if repo_count == 1 else "repositories"
    pr_word = "PR" if total_merged == 1 else "PRs"

    merged_num_w = len(str(total_merged)) * 16
    merged_label_x = 42 + merged_num_w + 10
    stars_num_w = len(total_stars_str) * 15.5
    stars_label_x = 350 + stars_num_w + 10
    repo_num_w = len(str(repo_count)) * 16
    repo_label_x = 606 + repo_num_w + 10

    bar_x = 280
    bar_max_w = 486

    rows_svg: list[str] = []
    for idx, repo in enumerate(repos):
        y = base_y + idx * row_h
        name = html.escape(repo["full_name"])
        if len(name) > 22:
            name = name[:21] + "…"
        s_str = html.escape(fmt_stars(repo["stars"]))
        pill_w = max(56, 30 + len(s_str) * 7.2)
        pill_x = 196
        pr_count = len(repo["prs"])
        fill_w = max(24, round((pr_count / max_prs) * bar_max_w))
        pr_text = f"{pr_count} merged"

        rows_svg.append(
            f"""  <text x="26" y="{y + 15}" fill="{text_md}" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="12.5" font-weight="600">{name}</text>
  <rect x="{pill_x}" y="{y}" width="{pill_w:.0f}" height="21" rx="10.5" fill="{tile_bg}" stroke="{gold_border}" stroke-opacity="0.5"/>
  <text x="{pill_x + 11}" y="{y + 14.5}" fill="{gold_star}"{star_filter} font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="11.5">★</text>
  <text x="{pill_x + 25}" y="{y + 14}" fill="{gold}" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="11" font-weight="700">{s_str}</text>
  <rect x="{bar_x}" y="{y + 6}" width="{bar_max_w}" height="10" rx="5" fill="{tile_bg}" stroke="{border}"/>
  <rect x="{bar_x}" y="{y + 6}" width="{fill_w}" height="10" rx="5" fill="url(#bar-{theme})"/>
  <text x="854" y="{y + 15}" text-anchor="end" fill="{purple_text}" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="11.5" font-weight="600">{pr_text}</text>"""
        )

    rows_block = "\n".join(rows_svg)

    return f"""<svg width="880" height="{height}" viewBox="0 0 880 {height}" fill="none" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="bar-{theme}" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{bar_start}"/>
      <stop offset="100%" stop-color="{bar_end}"/>
    </linearGradient>
{glow_def}
  </defs>

  <rect x="0.5" y="0.5" width="879" height="{height - 1}" rx="10" fill="{bg}" stroke="{border}"/>

  <text x="26" y="30" fill="{muted}" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="11" letter-spacing="1.2">OPEN SOURCE</text>
  <text x="854" y="30" text-anchor="end" fill="{dim}" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="10.5">UPDATED DAILY</text>

  <rect x="26" y="44" width="264" height="64" rx="8" fill="{tile_bg}" stroke="{border}"/>
  <text x="42" y="65" fill="{dim}" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="10.5">MERGED PRS</text>
  <text x="42" y="95" fill="{text_hi}" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif" font-size="26" font-weight="700">{total_merged}</text>
  <text x="{merged_label_x}" y="94" fill="{dim}" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="11">upstream {pr_word}</text>

  <rect x="308" y="44" width="264" height="64" rx="8" fill="{tile_bg}" stroke="{gold_border}" stroke-opacity="0.4"/>
  <text x="324" y="65" fill="{dim}" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="10.5">REPO STARS</text>
  <text x="324" y="95" fill="{gold_star}"{star_filter} font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="22">★</text>
  <text x="350" y="95" fill="{gold}" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif" font-size="26" font-weight="700">{html.escape(total_stars_str)}</text>
  <text x="{stars_label_x:.0f}" y="94" fill="{dim}" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="11">combined</text>

  <rect x="590" y="44" width="264" height="64" rx="8" fill="{tile_bg}" stroke="{border}"/>
  <text x="606" y="65" fill="{dim}" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="10.5">REPOSITORIES</text>
  <text x="606" y="95" fill="{text_hi}" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif" font-size="26" font-weight="700">{repo_count}</text>
  <text x="{repo_label_x}" y="94" fill="{dim}" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="11">{repo_label}</text>

  <line x1="26" y1="124" x2="854" y2="124" stroke="{border}" stroke-width="1"/>
  <text x="26" y="143" fill="{dim}" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="10.5">BY REPOSITORY</text>

{rows_block}
</svg>
"""


def render_pr_markdown(data: dict) -> str:
    # Group only the top N recent PRs so the README stays compact even at 100+ merged PRs.
    by_repo: dict[str, list[dict]] = {}
    repo_meta = {r["full_name"]: r for r in data["repos"]}
    for pr in data["recent_prs"]:
        by_repo.setdefault(pr["repo"], []).append(pr)

    lines: list[str] = ["**Recent merged PRs**", ""]
    for repo_name, prs in by_repo.items():
        pill_file = f"assets/stars-{slugify_repo(repo_name)}.svg"
        lines.append(
            f'- [**`{repo_name}`**](https://github.com/{repo_name}) '
            f'<img src="{pill_file}" height="18" align="absmiddle" alt="stars" />'
        )
        for pr in prs:
            lines.append(f"  - [`#{pr['number']}`]({pr['url']}) {pr['title']}")

    if data["total_merged"] > len(data["recent_prs"]):
        all_url = f"https://github.com/pulls?q=is%3Apr+author%3A{USERNAME}+is%3Amerged+-user%3A{USERNAME}"
        lines.append("")
        lines.append(f"[View all {data['total_merged']} merged PRs ->]({all_url})")

    return "\n".join(lines)


def main() -> None:
    data = fetch_oss_data()
    top_repo = data["repos"][0] if data["repos"] else None

    ASSETS.mkdir(parents=True, exist_ok=True)
    (ASSETS / "header-dark.svg").write_text(render_header_svg("dark", top_repo), encoding="utf-8")
    (ASSETS / "header-light.svg").write_text(render_header_svg("light", top_repo), encoding="utf-8")
    (ASSETS / "oss-dark.svg").write_text(render_oss_svg("dark", data), encoding="utf-8")
    (ASSETS / "oss-light.svg").write_text(render_oss_svg("light", data), encoding="utf-8")

    for repo in data["repos"][:MAX_REPOS_IN_CARD]:
        pill_path = ASSETS / f"stars-{slugify_repo(repo['full_name'])}.svg"
        pill_path.write_text(render_star_pill_svg(repo["stars"]), encoding="utf-8")

    readme = README_PATH.read_text(encoding="utf-8")
    block = f"{START_MARKER}\n{render_pr_markdown(data)}\n{END_MARKER}"
    pattern = re.compile(rf"{re.escape(START_MARKER)}.*?{re.escape(END_MARKER)}", re.DOTALL)
    if not pattern.search(readme):
        raise RuntimeError("Missing OSS_PRS markers in README.md")
    updated = pattern.sub(block, readme, count=1)
    README_PATH.write_text(updated, encoding="utf-8")
    print(
        f"Updated OSS telemetry: {data['total_merged']} merged PRs across "
        f"{data['repo_count']} repos ({fmt_stars(data['total_stars'])} stars)."
    )


if __name__ == "__main__":
    main()
