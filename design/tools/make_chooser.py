"""Build site-demos/index.html: a side-by-side chooser for the PHYCUS design branches."""

from __future__ import annotations

import html
import re
from pathlib import Path

HERE = Path(__file__).parent
WT = HERE.parent / "wt"

DESIGNS = [
    ("original", "Current site (#18)", "The catalog as merged on main today. Baseline for comparison.", None),
    ("banyan", "Banyan", "Forest canopy green, bark brown, fig gold; banyan emblem with aerial roots under the header.", "design/banyan"),
    ("ripe-fig", "Ripe Fig", "Plum and fig purple with leaf green on warm cream; fig-fruit emblem. Funder copy already fact-checked.", "design/ripe-fig"),
    ("canopy", "Canopy", "Light and airy: white, sage, deep teal, sunlit yellow; clean modern scientific look.", "design/canopy"),
    ("night-forest", "Night Forest", "Dark mode: forest-floor greens, lichen and fig-rose highlights; prints on white.", "design/night-forest"),
    ("herbarium", "Herbarium", "Botanical plate: parchment, ink, olive, sepia, serif type, specimen-label cards.", "design/herbarium"),
    ("aerial-roots", "Aerial Roots", "Bold editorial, like a journal or foundation report: charcoal, moss, off-white, big serif wordmark.", "design/aerial-roots"),
    ("fig-wasp", "Fig & Wasp", "Fig/fig-wasp mutualism as a metaphor for contributors and curators: deep green, coral, ochre, cream.", "design/fig-wasp"),
    ("terracotta-sycamore", "Sycamore Fig", "Mediterranean light: terracotta, olive, sand, limestone white; sycamore-fig leaf.", "design/terracotta-sycamore"),
    ("strangler-network", "Strangler Network", "Strangler-fig roots drawn as a haplotype-style network; navy-green with cyan and lime nodes.", "design/strangler-network"),
    ("high-contrast-ink", "Ink & Leaf", "Accessibility first: AAA contrast, large type, one ficus green, aria-sort on columns.", "design/high-contrast-ink"),
]

HEX = re.compile(r"#[0-9a-fA-F]{6}\b")


def palette(name: str) -> list[str]:
    path = (HERE / name / "index.html")
    text = path.read_text(encoding="utf-8")
    m = re.search(r":root\s*\{(.*?)\}", text, re.S)
    seen: list[str] = []
    for h in HEX.findall(m.group(1) if m else text):
        h = h.lower()
        if h not in seen:
            seen.append(h)
    return seen[:8]


def card(slug: str, title: str, blurb: str, branch: str | None) -> str:
    sw = "".join(f'<i style="background:{c}" title="{c}"></i>' for c in palette(slug))
    br = (f'<a href="https://github.com/jbrelsf2-nmdp/phycus-1/tree/{branch}"><code>{branch}</code></a>'
          if branch else "<code>main</code>")
    doc = (f' · <a href="https://github.com/jbrelsf2-nmdp/phycus-1/blob/{branch}/design/DESIGN-{slug}.md">design notes</a>'
           if branch else "")
    return f"""<article>
  <a class="shot" href="{slug}/"><img src="shots/{slug}.png" alt="{html.escape(title)} desktop" loading="lazy">
  <img class="m" src="shots/{slug}-mobile.png" alt="{html.escape(title)} mobile" loading="lazy"></a>
  <h2><a href="{slug}/">{html.escape(title)}</a></h2>
  <p>{html.escape(blurb)}</p>
  <div class="sw">{sw}</div>
  <p class="meta">Branch {br}{doc}</p>
</article>"""


def main() -> None:
    cards = "\n".join(card(*d) for d in DESIGNS)
    page = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>PHYCUS design options</title>
<style>
 body{{margin:0;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Arial,sans-serif;background:#f4f4f2;color:#1c1c1a}}
 header{{padding:28px 32px 8px}} h1{{margin:0 0 6px}} header p{{margin:4px 0;color:#555;max-width:900px}}
 main{{display:grid;grid-template-columns:repeat(auto-fill,minmax(400px,1fr));gap:22px;padding:20px 32px 40px}}
 article{{background:#fff;border:1px solid #ddd;border-radius:10px;padding:14px;box-shadow:0 1px 3px rgba(0,0,0,.05)}}
 .shot{{position:relative;display:block}} .shot img{{width:100%;border:1px solid #e3e3e3;border-radius:6px;display:block}}
 .shot img.m{{position:absolute;right:8px;bottom:8px;width:22%;box-shadow:0 2px 8px rgba(0,0,0,.25)}}
 h2{{font-size:1.1rem;margin:12px 0 4px}} h2 a{{color:inherit}} p{{margin:4px 0;font-size:.9rem}}
 .sw{{display:flex;gap:4px;margin:8px 0}} .sw i{{width:26px;height:18px;border-radius:3px;border:1px solid rgba(0,0,0,.12)}}
 .meta{{color:#666;font-size:.8rem}} code{{font-size:.78rem}}
 .also{{padding:0 32px 40px}} .also li{{margin:4px 0}}
</style></head><body>
<header><h1>PHYCUS design options</h1>
<p>Ten ficus-themed designs, each on its own branch off <code>main</code>. All use the same data, table, filters and
JavaScript; only the look and the audience introduction change. Click a screenshot to open the live demo. Small inset = 390 px phone.</p>
<p>Before adopting any design: use the fact-checked wording in <code>research/copywriting</code> (design/copy.md); most designs still carry two unverified claims in the funders card.</p>
</header>
<main>
{cards}
</main>
<section class="also"><h2>Also built</h2><ul>
<li><a href="dataset-pages/">Dataset pages</a> (branch <code>feat/dataset-pages</code>): one page per dataset with a QC chart and a cite/download/licence/code box. Example: <a href="dataset-pages/datasets/">datasets/</a></li>
<li><a href="schema-org/">schema.org JSON-LD</a> (branch <code>feat/schema-org-dataset</code>): Google Dataset Search markup in the page head.</li>
</ul></section>
</body></html>"""
    (HERE / "index.html").write_text(page, encoding="utf-8")
    print("wrote", HERE / "index.html")


if __name__ == "__main__":
    main()
