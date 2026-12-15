#!/usr/bin/env python3
"""WCAG 2.x contrast audit for PHYCUS HTML design templates (stdlib only).

Usage:
    python contrast_audit.py template.html [--pairs pairs.json] [--title NAME] [--fail-only]

Reads the :root CSS custom properties (hex colors; gradient backgrounds are
expanded to one background per stop) and reports contrast ratios for the
default text/background pairs below. A JSON pair list overrides the defaults:
    [{"name": "body", "fg": "--ink", "bg": "--bg"}, {"name": "x", "fg": "#222", "bg": "#fff"}]
"fg"/"bg" may be a variable name (with or without leading --) or a hex color.
Thresholds: AA normal 4.5, AA large 3.0, AAA 7.0.
"""
from __future__ import annotations

import argparse
import colorsys
import json
import re
import sys

HEX_RE = re.compile(r"#(?:[0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b")
AA_NORMAL, AA_LARGE, AAA = 4.5, 3.0, 7.0

DEFAULT_PAIRS = [
    ("ink/bg", "ink", "bg"), ("ink/card", "ink", "card"),
    ("muted/bg", "muted", "bg"), ("muted/card", "muted", "card"),
    ("link/bg", "link", "bg"), ("link/card", "link", "card"),
    ("h2/bg", "h2", "bg"),
    ("hdr-ink/hdr-bg", "hdr-ink", "hdr-bg"),
    ("hdr-link/hdr-bg", "hdr-link", "hdr-bg"),
    ("hdr-stat/hdr-bg", "hdr-stat", "hdr-bg"),
    ("notice-ink/notice-bg", "notice-ink", "notice-bg"),
    ("badge-ink/badge-bg", "badge-ink", "badge-bg"),
    ("lic-ink/lic-bg", "lic-ink", "lic-bg"),
    ("none-ink/none-bg", "none-ink", "none-bg"),
    ("th-ink/th-bg", "th-ink", "th-bg"),
    ("on-accent/accent", "on-accent", "accent"),
    ("btn-ink/card", "btn-ink", "card"),
]


def parse_hex(s: str) -> tuple[int, int, int]:
    s = s.strip().lstrip("#")
    if len(s) in (3, 4):
        s = "".join(c * 2 for c in s[:3])
    return int(s[0:2], 16), int(s[2:4], 16), int(s[4:6], 16)


def to_hex(rgb) -> str:
    r, g, b = (round(v) for v in rgb)
    return f"#{r:02x}{g:02x}{b:02x}"


def _lin(c: float) -> float:
    c /= 255.0
    return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4


def luminance(color: str) -> float:
    r, g, b = parse_hex(color)
    return 0.2126 * _lin(r) + 0.7152 * _lin(g) + 0.0722 * _lin(b)


def contrast_ratio(fg: str, bg: str) -> float:
    a, b = luminance(fg), luminance(bg)
    hi, lo = max(a, b), min(a, b)
    return (hi + 0.05) / (lo + 0.05)


def extract_root_vars(html: str) -> dict[str, str]:
    """Return {name: raw value} from every :root { ... } block (last wins)."""
    out: dict[str, str] = {}
    for m in re.finditer(r":root\s*\{(.*?)\}", html, re.S):
        for name, val in re.findall(r"--([\w-]+)\s*:\s*([^;]+);?", m.group(1)):
            out[name] = val.strip()
    return out


def hex_stops(value: str) -> list[str]:
    """All opaque hex colors in a value (each gradient stop). rgba() is ignored."""
    return [("#" + h[1:7]) if len(h) == 9 else h for h in HEX_RE.findall(value)]


def resolve(ref: str, variables: dict[str, str], depth: int = 0) -> list[str]:
    ref = ref.strip()
    if HEX_RE.fullmatch(ref):
        return hex_stops(ref)
    name = ref[2:] if ref.startswith("--") else ref
    if name not in variables or depth > 5:
        return []
    val = variables[name]
    vm = re.fullmatch(r"var\(\s*--([\w-]+)\s*\)", val)
    if vm:
        return resolve(vm.group(1), variables, depth + 1)
    return hex_stops(val)


def suggest(fg: str, bg: str, target: float = AA_NORMAL) -> str | None:
    """Same-hue/saturation fg with HSL lightness shifted until ratio >= target."""
    if contrast_ratio(fg, bg) >= target:
        return fg
    r, g, b = (v / 255 for v in parse_hex(fg))
    h, light, s = colorsys.rgb_to_hls(r, g, b)
    best = None
    for direction in (1, -1):
        for step in range(1, 101):
            nl = light + direction * step / 100
            if not 0 <= nl <= 1:
                break
            cand = to_hex([v * 255 for v in colorsys.hls_to_rgb(h, nl, s)])
            if contrast_ratio(cand, bg) >= target:
                if best is None or step < best[0]:
                    best = (step, cand)
                break
    return best[1] if best else None


def audit(variables: dict[str, str], pairs=None) -> list[dict]:
    pairs = pairs or [{"name": n, "fg": f, "bg": b} for n, f, b in DEFAULT_PAIRS]
    rows = []
    for p in pairs:
        fgs, bgs = resolve(p["fg"], variables), resolve(p["bg"], variables)
        if not fgs or not bgs:
            rows.append({"name": p["name"], "missing": True})
            continue
        for fg in fgs[:1]:
            for i, bg in enumerate(bgs):
                ratio = contrast_ratio(fg, bg)
                label = p["name"] + (f" (stop {i + 1})" if len(bgs) > 1 else "")
                rows.append({
                    "name": label, "fg": fg, "bg": bg, "ratio": ratio,
                    "aa": ratio >= AA_NORMAL, "aa_large": ratio >= AA_LARGE, "aaa": ratio >= AAA,
                    "suggest": None if ratio >= AA_NORMAL else suggest(fg, bg),
                })
    return rows


def _pf(ok: bool) -> str:
    return "PASS" if ok else "FAIL"


def render_markdown(rows: list[dict], title: str | None = None) -> str:
    lines = []
    if title:
        lines.append(f"### {title}\n")
    lines.append("| Pair | fg | bg | Ratio | AA normal (4.5) | AA large (3) | AAA (7) |")
    lines.append("|---|---|---|---:|:--:|:--:|:--:|")
    for r in rows:
        if r.get("missing"):
            lines.append(f"| {r['name']} | n/a | n/a | n/a | n/a | n/a | n/a |")
            continue
        lines.append(f"| {r['name']} | `{r['fg']}` | `{r['bg']}` | {r['ratio']:.2f} | "
                     f"{_pf(r['aa'])} | {_pf(r['aa_large'])} | {_pf(r['aaa'])} |")
    return "\n".join(lines) + "\n"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("template")
    ap.add_argument("--pairs", help="JSON file with a list of {name, fg, bg}")
    ap.add_argument("--title")
    args = ap.parse_args(argv)
    with open(args.template, encoding="utf-8") as fh:
        html = fh.read()
    pairs = None
    if args.pairs:
        with open(args.pairs, encoding="utf-8") as fh:
            pairs = json.load(fh)
    rows = audit(extract_root_vars(html), pairs)
    sys.stdout.write(render_markdown(rows, args.title))
    return 1 if any(not r.get("missing") and not r["aa"] for r in rows) else 0


if __name__ == "__main__":
    raise SystemExit(main())
