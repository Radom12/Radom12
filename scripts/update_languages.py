#!/usr/bin/env python3
"""Fetch real language percentages across Radom12 repositories and render dark/light studio SVGs."""

import json
import os
import urllib.request
import xml.etree.ElementTree as ET

USERNAME = "Radom12"
OUT_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets")

LANG_COLORS = {
    "Python": "#38bdf8",
    "Jupyter Notebook": "#f59e0b",
    "TypeScript": "#3b82f6",
    "JavaScript": "#eab308",
    "HTML": "#f97316",
    "PHP": "#8b5cf6",
    "CSS": "#ec4899",
    "SQL": "#10b981",
    "Shell": "#14b8a6",
    "Other": "#71717a",
}

THEMES = {
    "dark": {
        "card": "#111114",
        "elevated": "#18181d",
        "ink": "#f5f5f7",
        "sub": "#a1a1aa",
        "muted": "#71717a",
        "border_hex": "#ffffff",
        "border_op": "0.11",
        "accent": "#38bdf8",
    },
    "light": {
        "card": "#ffffff",
        "elevated": "#f1f1ef",
        "ink": "#0b0b0e",
        "sub": "#45454d",
        "muted": "#71717a",
        "border_hex": "#0b0b0e",
        "border_op": "0.10",
        "accent": "#0284c7",
    },
}

SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, monospace"


def gh_get(url: str):
    headers = {"User-Agent": f"{USERNAME}-profile-stats"}
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fetch_language_stats():
    repos = gh_get(f"https://api.github.com/users/{USERNAME}/repos?per_page=100&type=owner")
    totals = {}
    repo_count = 0
    for r in repos:
        if r.get("fork"):
            continue
        repo_count += 1
        langs = gh_get(r["languages_url"])
        for lang, nbytes in langs.items():
            totals[lang] = totals.get(lang, 0) + nbytes

    grand = sum(totals.values()) or 1
    ranked = sorted(totals.items(), key=lambda x: -x[1])
    top = ranked[:6]
    other_bytes = sum(v for _, v in ranked[6:])
    if other_bytes > 0:
        top.append(("Other", other_bytes))

    items = [(lang, nbytes, (nbytes / grand) * 100.0) for lang, nbytes in top]
    return items, repo_count, grand


def render_svg(mode: str, items, repo_count: int, grand_bytes: int) -> str:
    t = THEMES[mode]
    bar_x, bar_y, bar_w, bar_h = 28, 72, 1144, 14

    # Segmented stacked progress bar with clean clip path
    segments = []
    cx = float(bar_x)
    for lang, _, pct in items:
        w = max(3.0, (pct / 100.0) * bar_w)
        color = LANG_COLORS.get(lang, "#71717a")
        segments.append(
            f'<rect x="{cx:.2f}" y="{bar_y}" width="{w:.2f}" height="{bar_h}" fill="{color}"/>'
        )
        cx += w

    # Clean 2-row legend grid (up to 4 columns per row)
    legend = []
    col_w = 286
    for idx, (lang, _, pct) in enumerate(items):
        row = idx // 4
        col = idx % 4
        lx = 28 + col * col_w
        ly = 114 + row * 34
        color = LANG_COLORS.get(lang, "#71717a")
        legend.append(
            f'<rect x="{lx}" y="{ly}" width="272" height="26" rx="7" fill="{t["elevated"]}" stroke="{t["border_hex"]}" stroke-opacity="{t["border_op"]}"/>'
            f'<circle cx="{lx+14}" cy="{ly+13}" r="4" fill="{color}"/>'
            f'<text x="{lx+26}" y="{ly+16.5}" fill="{t["ink"]}" font-family="{SANS}" font-size="11.5" font-weight="600">{lang}</text>'
            f'<text x="{lx+260}" y="{ly+16.5}" text-anchor="end" fill="{t["sub"]}" font-family="{MONO}" font-size="11">{pct:.2f}%</text>'
        )

    mb_total = grand_bytes / (1024 * 1024)
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="196" viewBox="0 0 1200 196" fill="none">
  <defs>
    <clipPath id="barClip-{mode}">
      <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="7"/>
    </clipPath>
  </defs>
  <rect width="1200" height="196" rx="14" fill="{t["card"]}" stroke="{t["border_hex"]}" stroke-opacity="{t["border_op"]}"/>
  <text x="28" y="34" fill="{t["accent"]}" font-family="{MONO}" font-size="10.5" font-weight="600" letter-spacing="1.0">REPOSITORY LANGUAGE DISTRIBUTION · LIVE GITHUB API</text>
  <text x="28" y="55" fill="{t["ink"]}" font-family="{SANS}" font-size="16" font-weight="700" letter-spacing="-0.3">Languages Used Across All Public Repositories</text>
  <text x="1172" y="54" text-anchor="end" fill="{t["muted"]}" font-family="{MONO}" font-size="11">{repo_count} owned repos · {mb_total:.2f} MB analyzed</text>

  <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="7" fill="{t["elevated"]}"/>
  <g clip-path="url(#barClip-{mode})">
    {''.join(segments)}
  </g>

  {''.join(legend)}
</svg>
"""
    ET.fromstring(svg)
    return svg


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    items, repo_count, grand_bytes = fetch_language_stats()
    for mode in ("dark", "light"):
        out_path = os.path.join(OUT_DIR, f"languages-{mode}.svg")
        svg = render_svg(mode, items, repo_count, grand_bytes)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(svg)
        print(f"Wrote {out_path}")


if __name__ == "__main__":
    main()
