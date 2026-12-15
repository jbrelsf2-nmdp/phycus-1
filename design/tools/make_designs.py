"""Generate ficus-themed variants of the PHYCUS catalog template.

Each design replaces only the <style> block, the <title>, and the <header> of the original
template (phycus/templates/index.html at upstream main). The data, markup of the catalog, and the
JavaScript are untouched, so the designs differ only in look.

    python make_designs.py <original index.html> <design-name> <output index.html>
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

# --- emblems (inline SVG, currentColor-aware) ------------------------------------------------

LEAF = """<svg class="emblem" viewBox="0 0 64 64" aria-hidden="true">
  <path d="M32 4C17 14 10 28 12 42c2 10 10 17 20 18 10-1 18-8 20-18 2-14-5-28-20-38z" fill="var(--leaf)"/>
  <path d="M32 8v52" stroke="var(--vein)" stroke-width="2" fill="none"/>
  <path d="M32 20l-10 6M32 20l10 6M32 30l-13 7M32 30l13 7M32 40l-12 7M32 40l12 7" stroke="var(--vein)" stroke-width="1.4" fill="none" stroke-linecap="round"/>
</svg>"""

BANYAN = """<svg class="emblem" viewBox="0 0 64 64" aria-hidden="true">
  <ellipse cx="32" cy="20" rx="27" ry="15" fill="var(--leaf)"/>
  <ellipse cx="18" cy="17" rx="10" ry="8" fill="var(--leaf2)"/><ellipse cx="44" cy="15" rx="11" ry="8" fill="var(--leaf2)"/>
  <path d="M29 30h6v28h-6z" fill="var(--bark)"/>
  <path d="M14 28c0 10 2 20 1 30M22 31c1 9 0 18 1 27M42 31c-1 9 0 18-1 27M50 28c0 10-2 20-1 30" stroke="var(--bark)" stroke-width="1.6" fill="none" stroke-linecap="round"/>
</svg>"""

FIG = """<svg class="emblem" viewBox="0 0 64 64" aria-hidden="true">
  <path d="M34 10c8-6 18-4 22 2-6 0-14 2-18 8z" fill="var(--leaf)"/>
  <path d="M32 14c-3 0-4 2-4 4 0 3-14 10-14 24 0 11 8 18 18 18s18-7 18-18c0-14-14-21-14-24 0-2-1-4-4-4z" fill="var(--fruit)"/>
  <path d="M24 40c2 6 6 10 12 10" stroke="var(--fruit-hi)" stroke-width="2.4" fill="none" stroke-linecap="round"/>
</svg>"""

ROOTS = """<svg class="roots" viewBox="0 0 1200 60" preserveAspectRatio="none" aria-hidden="true">
  <path d="M60 0c4 20-4 40 2 60M190 0c-6 18 6 36 0 60M330 0c5 22-3 38 3 60M470 0c-4 20 4 42-2 60M610 0c6 16-6 40 1 60M760 0c-5 22 5 36-1 60M900 0c4 18-4 42 2 60M1040 0c-6 20 6 38 0 60M1150 0c3 22-3 38 2 60" stroke="currentColor" stroke-width="2" fill="none" opacity=".35" stroke-linecap="round"/>
</svg>"""

# --- shared base CSS (all colors come from variables set per design) -------------------------

BASE = """
  * { box-sizing:border-box; }
  body { margin:0; font-family:var(--font); background:var(--bg); color:var(--ink); line-height:1.5; }
  a { color:var(--link); }
  .wrap { max-width:1240px; margin:0 auto; padding:0 22px 44px; }
  header.site { background:var(--hdr-bg); color:var(--hdr-ink); padding:30px 0 0; position:relative; overflow:hidden; }
  header.site .brand { display:flex; align-items:center; gap:16px; }
  header.site .emblem { width:64px; height:64px; flex:none; }
  header.site h1 { margin:0; font-family:var(--display); font-size:2.3rem; letter-spacing:var(--h1-track); font-weight:var(--h1-weight); }
  header.site p.tag { margin:2px 0 0; opacity:.92; max-width:760px; }
  header.site nav { margin:16px 0 0; display:flex; gap:20px; flex-wrap:wrap; font-size:.95rem; }
  header.site nav a { color:var(--hdr-link); text-decoration:none; border-bottom:1px solid transparent; }
  header.site nav a:hover { border-bottom-color:currentColor; }
  .stats { display:flex; gap:28px; flex-wrap:wrap; margin:22px 0 0; padding:14px 0 18px; border-top:1px solid var(--hdr-rule); }
  .stats div { display:flex; flex-direction:column; }
  .stats b { font-family:var(--display); font-size:1.55rem; font-variant-numeric:tabular-nums; color:var(--hdr-stat); }
  .stats span { font-size:.8rem; text-transform:uppercase; letter-spacing:.06em; opacity:.8; }
  header.site .roots { display:block; width:100%; height:40px; color:var(--hdr-ink); margin-top:-6px; }
  .notice { background:var(--notice-bg); border-left:4px solid var(--notice-line); border-radius:var(--radius); padding:10px 14px; margin:22px 0; font-size:.9rem; color:var(--notice-ink); }
  h2 { font-family:var(--display); font-size:1.35rem; margin:30px 0 12px; color:var(--h2); }
  h2::before { content:""; display:inline-block; width:12px; height:12px; margin-right:9px; border-radius:var(--bullet-radius); background:var(--accent); vertical-align:middle; transform:var(--bullet-rot); }
  .cards { display:grid; grid-template-columns:repeat(auto-fit,minmax(340px,1fr)); gap:18px; }
  .card { background:var(--card); border:1px solid var(--line); border-radius:var(--radius); padding:18px; box-shadow:var(--shadow); border-top:4px solid var(--accent); }
  .card h3 { margin:0 0 8px; font-family:var(--display); font-size:1.08rem; }
  .card dl { display:grid; grid-template-columns:auto 1fr; gap:3px 12px; margin:12px 0 0; font-size:.88rem; }
  .card dt { color:var(--muted); } .card dd { margin:0; overflow-wrap:anywhere; }
  .badge { display:inline-block; border-radius:999px; padding:1px 9px; font-size:.78rem; background:var(--badge-bg); color:var(--badge-ink); margin-right:4px; }
  .badge.lic { background:var(--lic-bg); color:var(--lic-ink); } .badge.none { background:var(--none-bg); color:var(--none-ink); }
  .controls { display:flex; flex-wrap:wrap; gap:12px; background:var(--card); border:1px solid var(--line); border-radius:var(--radius); padding:12px; margin-bottom:12px; box-shadow:var(--shadow); }
  .controls label { display:flex; flex-direction:column; font-size:.78rem; color:var(--muted); gap:3px; text-transform:uppercase; letter-spacing:.04em; }
  .controls input, .controls select { padding:7px 9px; border:1px solid var(--line); border-radius:calc(var(--radius) / 2); font-size:.92rem; min-width:180px; background:var(--input-bg); color:var(--ink); }
  .controls input:focus, .controls select:focus { outline:2px solid var(--accent); outline-offset:1px; }
  .tablewrap { background:var(--card); border:1px solid var(--line); border-radius:var(--radius); overflow-x:auto; box-shadow:var(--shadow); }
  table { width:100%; border-collapse:collapse; font-size:.9rem; }
  th, td { padding:10px 12px; text-align:left; border-bottom:1px solid var(--row-line); vertical-align:top; }
  th { background:var(--th-bg); color:var(--th-ink); white-space:nowrap; }
  th button { all:unset; cursor:pointer; font-weight:600; }
  th button:focus-visible { outline:2px solid var(--accent); }
  tbody tr.row:hover td { background:var(--row-hover); }
  td.num { text-align:right; font-variant-numeric:tabular-nums; }
  tr.hidden, tr.detail[hidden] { display:none; }
  tr.detail td { background:var(--detail-bg); }
  .grid { display:grid; grid-template-columns:repeat(auto-fit,minmax(300px,1fr)); gap:18px; }
  .grid h4 { margin:0 0 6px; font-size:.95rem; color:var(--h2); }
  .grid dl { display:grid; grid-template-columns:auto 1fr; gap:3px 10px; margin:0; font-size:.85rem; }
  .grid dt { color:var(--muted); } .grid dd { margin:0; overflow-wrap:anywhere; }
  .cite { background:var(--card); border:1px solid var(--line); border-radius:calc(var(--radius) / 2); padding:8px; font-size:.85rem; }
  .btn { display:inline-block; border:1px solid var(--accent); color:var(--btn-ink); background:transparent; border-radius:999px; padding:3px 11px; font-size:.82rem; cursor:pointer; text-decoration:none; margin:2px 4px 2px 0; }
  .btn.primary { background:var(--accent); color:var(--on-accent); }
  .muted { color:var(--muted); } code { font-size:.82rem; }
  footer { color:var(--muted); font-size:.85rem; text-align:center; margin-top:40px; padding-top:18px; border-top:1px solid var(--line); }
"""

# --- designs -------------------------------------------------------------------------------

SANS = '-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif'
SERIF = 'Georgia,"Iowan Old Style","Palatino Linotype",Palatino,"Times New Roman",serif'

DESIGNS: dict[str, dict] = {
    "banyan": dict(
        title="Banyan",
        summary="Deep forest canopy, bark brown and fig gold. Aerial roots hang under the header.",
        emblem=BANYAN, roots=True,
        vars=dict(
            font=SANS, display=SANS, **{"h1-track": "-.01em", "h1-weight": "800"},
            bg="#f5f1e6", ink="#1f2a22", muted="#5f6b5f", line="#ddd5c2", card="#fffdf7",
            link="#2f6b3f", accent="#c99a2e", **{"on-accent": "#1f2a22", "btn-ink": "#7a5a12"},
            h2="#1f3d2b", leaf="#3f7d4f", leaf2="#2f6b3f", vein="#1f3d2b", bark="#6b4f3a",
            fruit="#7b3f6e", **{"fruit-hi": "#c07aa8"},
            **{"hdr-bg": "linear-gradient(160deg,#1f3d2b 0%,#2c5a3c 100%)", "hdr-ink": "#f5f1e6",
               "hdr-link": "#f1d58a", "hdr-rule": "rgba(245,241,230,.25)", "hdr-stat": "#f1d58a"},
            **{"notice-bg": "#f9efd2", "notice-line": "#c99a2e", "notice-ink": "#4a3a12"},
            **{"badge-bg": "#e3ecdf", "badge-ink": "#1f3d2b", "lic-bg": "#f4e4b8", "lic-ink": "#5c430c",
               "none-bg": "#f3d6cf", "none-ink": "#7a2a1a"},
            **{"th-bg": "#eef2e8", "th-ink": "#1f3d2b", "row-line": "#ece6d6", "row-hover": "#f8f4e8",
               "detail-bg": "#faf7ee", "input-bg": "#fffdf7"},
            radius="10px", shadow="0 1px 2px rgba(31,61,43,.08)", **{"bullet-radius": "50% 0", "bullet-rot": "rotate(45deg)"},
        ),
    ),
    "ripe-fig": dict(
        title="Ripe Fig",
        summary="Plum and fig purple with leaf green on warm cream. Rich and distinctive.",
        emblem=FIG, roots=False,
        vars=dict(
            font=SANS, display=SANS, **{"h1-track": ".04em", "h1-weight": "700"},
            bg="#fbf6f3", ink="#2a1a25", muted="#6f5d68", line="#ead9dd", card="#ffffff",
            link="#7b3f6e", accent="#7b3f6e", **{"on-accent": "#ffffff", "btn-ink": "#7b3f6e"},
            h2="#4a1f3d", leaf="#5b8a3a", leaf2="#4a7530", vein="#2f4f1f", bark="#5a3d2b",
            fruit="#7b3f6e", **{"fruit-hi": "#e8a0a8"},
            **{"hdr-bg": "linear-gradient(135deg,#4a1f3d 0%,#7b3f6e 70%,#9c5a86 100%)", "hdr-ink": "#fff5f7",
               "hdr-link": "#f6c9d0", "hdr-rule": "rgba(255,245,247,.25)", "hdr-stat": "#c9e3a8"},
            **{"notice-bg": "#fcefe9", "notice-line": "#e8a0a8", "notice-ink": "#5a2a3a"},
            **{"badge-bg": "#e8f0dd", "badge-ink": "#2f4f1f", "lic-bg": "#f6dbe2", "lic-ink": "#6b2347",
               "none-bg": "#fbe0d0", "none-ink": "#7a2a1a"},
            **{"th-bg": "#f6edf1", "th-ink": "#4a1f3d", "row-line": "#f1e4e8", "row-hover": "#fdf7f9",
               "detail-bg": "#fcf8f6", "input-bg": "#ffffff"},
            radius="14px", shadow="0 2px 6px rgba(74,31,61,.07)", **{"bullet-radius": "50%", "bullet-rot": "none"},
        ),
    ),
    "canopy": dict(
        title="Canopy",
        summary="Light and airy: white, sage and deep teal with a sunlit yellow accent. Clean and modern.",
        emblem=LEAF, roots=False,
        vars=dict(
            font=SANS, display=SANS, **{"h1-track": "-.02em", "h1-weight": "800"},
            bg="#ffffff", ink="#16302e", muted="#5d726f", line="#e1ebe6", card="#ffffff",
            link="#1b6b66", accent="#1b4d4a", **{"on-accent": "#ffffff", "btn-ink": "#1b4d4a"},
            h2="#1b4d4a", leaf="#8fb996", leaf2="#6fa07a", vein="#1b4d4a", bark="#6b4f3a",
            fruit="#7b3f6e", **{"fruit-hi": "#c07aa8"},
            **{"hdr-bg": "linear-gradient(180deg,#eef6f0 0%,#ffffff 100%)", "hdr-ink": "#16302e",
               "hdr-link": "#1b6b66", "hdr-rule": "#d5e6dc", "hdr-stat": "#1b4d4a"},
            **{"notice-bg": "#fff8dc", "notice-line": "#f2c94c", "notice-ink": "#4d3e0c"},
            **{"badge-bg": "#e6f2ea", "badge-ink": "#1b4d4a", "lic-bg": "#fdf1c7", "lic-ink": "#5a4508",
               "none-bg": "#fde2dc", "none-ink": "#7a2a1a"},
            **{"th-bg": "#f4f9f6", "th-ink": "#1b4d4a", "row-line": "#eef4f0", "row-hover": "#f7fbf8",
               "detail-bg": "#fafcfb", "input-bg": "#ffffff"},
            radius="12px", shadow="0 1px 3px rgba(22,48,46,.06)", **{"bullet-radius": "50% 0", "bullet-rot": "rotate(45deg)"},
        ),
    ),
    "night-forest": dict(
        title="Night Forest",
        summary="Dark mode: forest floor greens with lichen and fig-rose highlights. Easy on the eyes.",
        emblem=LEAF, roots=True,
        vars=dict(
            font=SANS, display=SANS, **{"h1-track": ".02em", "h1-weight": "700"},
            bg="#0f1a14", ink="#e3ece5", muted="#93a59a", line="#24382b", card="#15241b",
            link="#a3c95a", accent="#a3c95a", **{"on-accent": "#0f1a14", "btn-ink": "#c5e08c"},
            h2="#c5e08c", leaf="#4f8a5c", leaf2="#3c6e48", vein="#a3c95a", bark="#8a6a4a",
            fruit="#d98ca0", **{"fruit-hi": "#f2c1cd"},
            **{"hdr-bg": "radial-gradient(ellipse at top left,#20402c 0%,#0f1a14 70%)", "hdr-ink": "#e3ece5",
               "hdr-link": "#d98ca0", "hdr-rule": "#24382b", "hdr-stat": "#a3c95a"},
            **{"notice-bg": "#1a2a20", "notice-line": "#d98ca0", "notice-ink": "#d8e3db"},
            **{"badge-bg": "#203527", "badge-ink": "#c5e08c", "lic-bg": "#3a2530", "lic-ink": "#f2c1cd",
               "none-bg": "#3d2420", "none-ink": "#f0a99a"},
            **{"th-bg": "#1a2c21", "th-ink": "#c5e08c", "row-line": "#1f3326", "row-hover": "#1a2c21",
               "detail-bg": "#122019", "input-bg": "#0f1a14"},
            radius="10px", shadow="none", **{"bullet-radius": "50% 0", "bullet-rot": "rotate(45deg)"},
        ),
    ),
    "herbarium": dict(
        title="Herbarium",
        summary="A botanical plate: parchment, ink, olive and sepia with serif type. Scholarly and classic.",
        emblem=LEAF, roots=False,
        vars=dict(
            font=SERIF, display=SERIF, **{"h1-track": ".08em", "h1-weight": "600"},
            bg="#f4ecd8", ink="#2b2a26", muted="#6b6250", line="#d8cbab", card="#fbf6ea",
            link="#5d6b3a", accent="#6e7f4f", **{"on-accent": "#fbf6ea", "btn-ink": "#4e5c2f"},
            h2="#3d3a2c", leaf="#8a9a5b", leaf2="#6e7f4f", vein="#3d3a2c", bark="#8a6a3b",
            fruit="#7b3f6e", **{"fruit-hi": "#c07aa8"},
            **{"hdr-bg": "#efe4c8", "hdr-ink": "#2b2a26", "hdr-link": "#8a6a3b",
               "hdr-rule": "#cbb98f", "hdr-stat": "#5d6b3a"},
            **{"notice-bg": "#f8f0dc", "notice-line": "#8a6a3b", "notice-ink": "#4a3c22"},
            **{"badge-bg": "#e6e2c8", "badge-ink": "#3d3a2c", "lic-bg": "#ead9b4", "lic-ink": "#5a4222",
               "none-bg": "#ecd2c4", "none-ink": "#6e2a18"},
            **{"th-bg": "#efe6cf", "th-ink": "#3d3a2c", "row-line": "#e6dcc2", "row-hover": "#f7f0de",
               "detail-bg": "#f8f2e3", "input-bg": "#fbf6ea"},
            radius="2px", shadow="none", **{"bullet-radius": "50% 0", "bullet-rot": "rotate(45deg)"},
        ),
    ),
}

EXTRA = {
    "herbarium": """
  header.site { border-bottom:3px double #8a6a3b; }
  header.site h1 { text-transform:uppercase; }
  .card { border-top:1px solid var(--line); outline:1px solid var(--line); outline-offset:4px; }
  h2 { font-style:italic; font-weight:600; }
""",
    "night-forest": """
  :root { color-scheme:dark; }
  .card { border-top-color:#d98ca0; }
""",
    "canopy": """
  header.site { border-bottom:1px solid var(--line); }
  .card { border-top:1px solid var(--line); border-left:4px solid var(--accent); }
""",
}


def header_html(d: dict) -> str:
    roots = ROOTS if d["roots"] else ""
    return f"""<header class="site"><div class="wrap">
  <div class="brand">
    {d["emblem"]}
    <div>
      <h1>PHYCUS</h1>
      <p class="tag">Public Haplotype Frequency Curation Service: a catalog of HFX haplotype frequency datasets.</p>
    </div>
  </div>
  <nav>
    {{% for url in catalog.communities %}}<a href="{{{{ url }}}}">SIP community on Zenodo</a>{{% endfor %}}
    <a href="https://github.com/societyforimmunepolymorphism/phycus">Source code</a>
    <a href="catalog.json">catalog.json</a>
  </nav>
  <div class="stats">
    <div><b>{{{{ catalog.statistics.datasets }}}}</b><span>datasets</span></div>
    <div><b>{{{{ catalog.statistics.collections }}}}</b><span>collections</span></div>
    <div><b>{{{{ fmt(catalog.collections|map(attribute='detailed_cohort_total')|select|sum) }}}}</b><span>individuals</span></div>
    <div><b>{{{{ fmt(catalog.datasets|map(attribute='haplotypes')|select|sum) }}}}</b><span>haplotypes</span></div>
  </div>
</div>{roots}</header>"""


def intro_html() -> str:
    """Audience pathways shared by every design: researchers, contributors, funders and partners."""
    return """<main class="wrap">
  <section class="intro" aria-labelledby="mission">
    <p class="mission" id="mission">An open, community-run catalog of immunogenetic haplotype frequencies.
    Every dataset is described in the <a href="https://github.com/societyforimmunepolymorphism/hfx">HFX standard</a>,
    archived on Zenodo with a DOI, and reviewed by curators of the Society for Immune Polymorphism.</p>
    <div class="paths">
      <article>
        <h3>For researchers</h3>
        <p>Find frequency datasets by population, loci and license. Download complete, untrimmed
        frequencies, check them against published checksums, and cite them by DOI.</p>
        <a class="btn primary" href="#datasets">Browse datasets</a>
        <a class="btn" href="https://github.com/societyforimmunepolymorphism/hfx-tools#readme">Tools and guide</a>
      </article>
      <article>
        <h3>For contributors</h3>
        <ol class="steps"><li>Package your frequencies as HFX</li><li>Archive them on Zenodo</li>
        <li>Submit a small HFX file to PHYCUS</li><li>A curator reviews and publishes</li></ol>
        <a class="btn primary" href="https://github.com/societyforimmunepolymorphism/hfx-tools/blob/main/docs/zenodo-publishing.md">How to contribute</a>
      </article>
      <article>
        <h3>For funders and partners</h3>
        <p>Shared, versioned and citable frequency data supports transplant donor matching and
        population genetics. PHYCUS is governed by a neutral scientific society, and its code is
        open, so any region or registry can run its own instance.</p>
        <a class="btn primary" href="https://github.com/societyforimmunepolymorphism">About the project</a>
      </article>
    </div>
  </section>
"""


INTRO_CSS = """
  .intro { margin:26px 0 6px; }
  .intro .mission { font-family:var(--display); font-size:1.18rem; line-height:1.55; max-width:900px; margin:0 0 18px; color:var(--h2); }
  .paths { display:grid; grid-template-columns:repeat(auto-fit,minmax(280px,1fr)); gap:18px; }
  .paths article { background:var(--card); border:1px solid var(--line); border-radius:var(--radius); padding:18px 18px 16px; box-shadow:var(--shadow); display:flex; flex-direction:column; }
  .paths h3 { margin:0 0 8px; font-family:var(--display); font-size:1.05rem; color:var(--h2); }
  .paths p { margin:0 0 12px; font-size:.92rem; flex:1; }
  .paths .steps { margin:0 0 12px; padding-left:1.2em; font-size:.92rem; flex:1; }
  .paths .steps li { margin:2px 0; }
  .paths .btn { align-self:flex-start; }
"""


def build(original: str, name: str) -> str:
    d = DESIGNS[name]
    root = ":root { " + " ".join(f"--{k}:{v};" for k, v in d["vars"].items()) + " }"
    style = f"<style>\n  /* PHYCUS design: {d['title']}. {d['summary']} */\n  {root}\n{BASE}{INTRO_CSS}{EXTRA.get(name, '')}</style>"
    out, n = re.subn(r"<style>.*?</style>", lambda _: style, original, count=1, flags=re.S)
    assert n == 1, "style block not found"
    out, n = re.subn(r"<header class=\"site\">.*?</header>", lambda _: header_html(d), out, count=1, flags=re.S)
    assert n == 1, "header not found"
    assert out.count('<main class="wrap">') == 1, "main not found"
    out = out.replace('<main class="wrap">', intro_html(), 1)
    out = out.replace("<title>PHYCUS - HFX catalog</title>", f"<title>PHYCUS - HFX catalog ({d['title']} design)</title>", 1)
    return out


if __name__ == "__main__":
    src, design, dst = sys.argv[1], sys.argv[2], sys.argv[3]
    Path(dst).write_text(build(Path(src).read_text(encoding="utf-8"), design), encoding="utf-8")
    print(f"{design}: wrote {dst}")
