"""The chart at the top of the README, as an SVG for light pages and one for dark ones. Same numbers as the site's home page."""
from __future__ import annotations

import json
from xml.sax.saxutils import escape

from . import config, sitedata
from .results import Results, fmt_usd

LIGHT, DARK = config.ROOT / "docs" / "fares-light.svg", config.ROOT / "docs" / "fares-dark.svg"
COLORS = {LIGHT: {"paper": "#ffffff", "ink": "#101b33", "quiet": "#54617a", "rule": "#d3dbe8", "late": "#0b2c8a", "middle": "#2f62e0", "early": "#8fb3f5", "wash": "#eef3fb", "new": "#ffd23f"},
          DARK: {"paper": "#0d1117", "ink": "#f0f4fc", "quiet": "#a3afc4", "rule": "#2a3446", "late": "#dbe6ff", "middle": "#7da2ff", "early": "#4468d6", "wash": "#161e2e", "new": "#ffd23f"}}
WIDTH, HEIGHT, LEFT, RIGHT, TOP, BOTTOM = 880, 450, 58, 16, 122, 44
FONT = "'Segoe UI', system-ui, -apple-system, Roboto, 'Helvetica Neue', Arial, sans-serif"


def draw(r: Results, c: dict[str, str]) -> str:
    d = json.loads(sitedata.BY_MONTH.read_text(encoding="utf-8"))
    months, target = sorted(int(m) for m in d), sitedata.current()["month"]
    waiting = target not in months
    axis = [*months, target] if waiting else months
    high = 50 * (int(max(v[w] for v in d.values() for w in ("late", "middle", "early")) // 50) + 1)
    step = (WIDTH - LEFT - RIGHT) / len(axis)
    x, y = (lambda i: LEFT + step * (i + 0.5)), (lambda v: HEIGHT - BOTTOM - (HEIGHT - BOTTOM - TOP) * v / high)
    out: list[str] = []

    def text(px, py, words, size=15, fill="quiet", anchor="start", weight=400) -> None:
        out.append(f'<text x="{px:.1f}" y="{py:.1f}" font-size="{size}" fill="{c[fill]}" text-anchor="{anchor}" font-weight="{weight}">{escape(words)}</text>')

    title = "What people paid each way, by how early they bought"
    text(2, 26, title, 21, "ink", weight=600)
    text(2, 50, "Average fare on nonstop flights, taxes included, without bag or seat fees")
    at = 2
    for w, n in sitedata.WINDOWS_IN_WORDS.items():
        out.append(f'<line x1="{at}" x2="{at + 26}" y1="77" y2="77" stroke="{c[w]}" stroke-width="4"/>')
        text(at + 34, 82, n, 15, "ink")
        at += 196
    if waiting:
        out.append(f'<circle cx="{at + 13}" cy="77" r="6" fill="{c["new"]}" stroke="{c["ink"]}" stroke-width="1.5"/>')
        text(at + 28, 82, f"Forecast for {sitedata.month_name(target)}", 15, "ink")
        out.append(f'<rect x="{x(len(months)) - step / 2:.1f}" y="{TOP - 12}" width="{step:.1f}" height="{HEIGHT - BOTTOM - TOP + 12}" fill="{c["wash"]}"/>')
    for v in range(0, high + 1, 100):
        out.append(f'<line x1="{LEFT}" x2="{WIDTH - RIGHT}" y1="{y(v):.1f}" y2="{y(v):.1f}" stroke="{c["quiet"] if v == 0 else c["rule"]}"/>')
        text(LEFT - 10, y(v) + 5, f"${v}", anchor="end")
    for i, m in enumerate(axis):
        if (len(axis) - 1 - i) % 3 == 0:
            text(x(i), HEIGHT - 15, f"{sitedata.month_name(m, False)[:3]} {m // 100}", anchor="middle")
    for w in ("early", "middle", "late"):
        line = [d[str(m)][w] for m in months]
        out.append(f'<polyline fill="none" stroke="{c[w]}" stroke-width="3" stroke-linejoin="round" stroke-linecap="round" points="{" ".join(f"{x(i):.1f},{y(v):.1f}" for i, v in enumerate(line))}"/>')
        if waiting:
            f, i = r.entries[f"current.{w}.fare"]["value"], len(months)
            out.append(f'<line x1="{x(i - 1):.1f}" y1="{y(line[-1]):.1f}" x2="{x(i):.1f}" y2="{y(f):.1f}" stroke="{c[w]}" stroke-width="3" stroke-dasharray="2 6" stroke-linecap="round"/>')
            out.append(f'<circle cx="{x(i):.1f}" cy="{y(f):.1f}" r="6" fill="{c["new"]}" stroke="{c["ink"]}" stroke-width="1.5"/>')
    say = f"{title}. In {sitedata.month_name(months[-1])}: " + ", ".join(f"{fmt_usd(d[str(months[-1])][w])} for {n}" for w, n in sitedata.WINDOWS_IN_WORDS.items()) + "."
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {HEIGHT}" width="{WIDTH}" height="{HEIGHT}" role="img" aria-label="{escape(say)}" font-family="{FONT}">\n'
            f'<rect width="{WIDTH}" height="{HEIGHT}" fill="{c["paper"]}"/>\n' + "\n".join(out) + "\n</svg>\n")


def both(r: Results) -> dict:
    return {path: draw(r, c) for path, c in COLORS.items()}
