"""The registry of every number the README and the site cite.

Analysis code registers a number with a key, its exact value, the text shown to readers and the function that
made it. RESULTS.md is written from the registry, and a page can only print a number by naming its key.
"""
from __future__ import annotations

import json
import math
import re
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

from . import config


def _round(value: float, decimals: int) -> float:
    """Round halves away from zero, as a browser does, and never print -0."""
    return float(Decimal(float(value)).quantize(Decimal(1).scaleb(-decimals), rounding=ROUND_HALF_UP)) + 0.0


def fmt_int(v) -> str:
    return f"{int(_round(v, 0)):,}"


def fmt_pct(v: float, decimals: int = 1) -> str:
    return f"{_round(v * 100, decimals):.{decimals}f}%"


def fmt_signed(v: float, decimals: int = 1) -> str:
    return f"{_round(v * 100, decimals):+.{decimals}f}%"


def fmt_points(v: float, decimals: int = 2) -> str:
    return f"{_round(v * 100, decimals):.{decimals}f} points"


def fmt_usd(v: float, decimals: int = 0) -> str:
    v = _round(v, decimals)
    return f"{'-' if v < 0 else ''}${abs(v):,.{decimals}f}"


class Results:
    def __init__(self, path: Path | None = None):
        self.path = Path(path or config.RESULTS_JSON)
        self.entries: dict[str, dict] = {}

    def add(self, key: str, value, text: str, source: str, note: str = "") -> str:
        if isinstance(value, float) and not math.isfinite(value):
            raise ValueError(f"{key}: refusing to register a missing value")
        entry = {"value": value, "text": text, "source": source, "note": note}
        old = self.entries.get(key)
        if old is not None and (old["value"], old["text"]) != (value, text):
            raise ValueError(f"{key} registered twice with different values: {old['text']} and {text}")
        self.entries[key] = entry
        return text

    def text(self, key: str) -> str:
        if key not in self.entries:
            raise KeyError(f"{key} is not in RESULTS")
        return self.entries[key]["text"]

    def drop(self, *starts: str) -> None:
        self.entries = {k: v for k, v in self.entries.items() if not k.startswith(starts)}

    def save(self) -> None:
        config.save_text(self.path, json.dumps(self.entries, indent=1, sort_keys=True) + "\n")

    @classmethod
    def load(cls, path: Path | None = None) -> "Results":
        r = cls(path)
        if r.path.exists():
            r.entries = json.loads(r.path.read_text(encoding="utf-8"))
        return r

    def markdown(self) -> str:
        lines = ["# Results", "", "Every number cited in the README, with the function that made it. This file is written by `python -m fares results`. Do not edit it by hand.",
                 "The exact values are in [results/results.json](results/results.json) under the same keys."]
        for top in sorted({k.split(".")[0] for k in self.entries}):
            lines += ["", f"## {top}", "", "| Key | Shown as | Made by | Note |", "|---|---|---|---|"]
            lines += [f"| `{k}` | {e['text']} | `{e['source']}` | {e['note']} |" for k, e in sorted(self.entries.items()) if k.split(".")[0] == top]
        return "\n".join(lines) + "\n"


SLOT = re.compile(r"\{\{\s*(?:(up|down)\s+)?([\w.\-]+)\s*\}\}")


def fill(template: str, results: Results) -> str:
    """A page from its template. A key that is not registered stops the build.

    {{ up key }} and {{ down key }} print a change without its sign, for a sentence that already says which way it went.
    If the number went the other way, the build stops.
    """
    def one(m: re.Match) -> str:
        way, key = m.groups()
        text = results.text(key)
        if way:
            if not (results.entries[key]["value"] > 0) == (way == "up") or not re.search(r"[1-9]", text):
                raise ValueError(f"the page says {key} went {way}, and it is {text}")
            text = text.lstrip("+-")
        return text
    return SLOT.sub(one, template)
