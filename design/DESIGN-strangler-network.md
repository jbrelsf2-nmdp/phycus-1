# Design: Strangler Network

## Concept
A strangler fig sends roots down and around its host until they interlace into a mesh. A haplotype network
draws related haplotypes as nodes joined by edges. This design joins the two: the header carries a static
network of nodes and curved edges that reads as roots, and the page below stays plain, light and data-first.

## Audience rationale
Visitors are researchers, contributors, funders and partners.
- **Researchers** need dense tables they can scan: tabular numerals, right-aligned counts, sticky column headers, zebra rows, and license, citation and checksum details one click away.
- **Contributors** get a numbered four-step path in the intro, with a visible link to the contributing guide.
- **Funders and partners** get a mission statement and the four headline numbers (datasets, collections, individuals, haplotypes) in the header, then a short statement of governance and openness. No claims beyond what the catalog and README support.
The dark header gives the page identity; the light content area keeps long reading and tables comfortable.

## Palette (contrast computed per WCAG 2.x relative luminance)
| Role | Hex |
|---|---|
| Header gradient start | `#04202b` |
| Header gradient end (deep green-navy) | `#0a3b3c` |
| Header text | `#eaf6f4` |
| Header muted labels | `#a9c6c9` |
| Node accent, cyan | `#22d3ee` |
| Node accent, lime | `#a3e635` |
| Page background | `#f3f7f6` |
| Card surface | `#ffffff` |
| Body ink | `#0e2230` |
| Muted text | `#475b66` |
| Links | `#0a5c72` |
| Buttons, focus ring | `#0a4a5a`, `#0e7490` |
| Table header surface | `#e8f1f2` |

Text and control pairs:

| Pair | Colors | Ratio | Level |
|---|---|---|---|
| Body text | `#0e2230` on `#f3f7f6` | 15.07:1 | AAA |
| Body text on card | `#0e2230` on `#ffffff` | 16.28:1 | AAA |
| Muted text | `#475b66` on `#ffffff` | 7.10:1 | AAA |
| Muted text on page | `#475b66` on `#f3f7f6` | 6.58:1 | AA |
| Links | `#0a5c72` on `#ffffff` | 7.54:1 | AAA |
| Links on page | `#0a5c72` on `#f3f7f6` | 6.98:1 | AA |
| Primary button text | `#ffffff` on `#0a4a5a` | 9.81:1 | AAA |
| Outline button text | `#0a4a5a` on `#ffffff` | 9.81:1 | AAA |
| Table header text | `#0a3b3c` on `#e8f1f2` | 10.74:1 | AAA |
| Badge: dataset count | `#0a4a5a` on `#dff3f7` | 8.55:1 | AAA |
| Badge: license | `#2d4a07` on `#e6f4c9` | 8.67:1 | AAA |
| Badge: no license | `#8a2410` on `#fde4dc` | 7.39:1 | AAA |
| Notice text | `#1f3a08` on `#e9f7d6` | 11.24:1 | AAA |
| Header text | `#eaf6f4` on `#0a3b3c` | 11.14:1 | AAA |
| Header text (darker end) | `#eaf6f4` on `#04202b` | 15.23:1 | AAA |
| Header cyan links/numbers | `#22d3ee` on `#0a3b3c` | 6.82:1 | AA |
| Header lime numbers | `#a3e635` on `#0a3b3c` | 8.17:1 | AAA |
| Header muted labels | `#a9c6c9` on `#0a3b3c` | 6.81:1 | AA |
| Focus ring on page | `#0e7490` on `#f3f7f6` | 4.96:1 | AA |
| Mission text | `#0a3b3c` on `#f3f7f6` | 11.41:1 | AAA |

All text pairs meet AA (4.5:1). The focus ring (3px, `#0e7490`) exceeds the 3:1 non-text minimum on the page background. Cyan and lime are used only on the dark header, and as decorative borders and bullets on the light area, never for text there.

## Typography
System UI sans-serif stack, no web fonts (fast, no external requests). Base 16px, line-height 1.55. Scale: h1 `clamp(2rem, 5vw, 2.9rem)` at 800; mission 1.2rem; h2 1.35rem; card titles 1.12rem; body and table 0.88 to 0.95rem; table headers and field labels 0.74 to 0.78rem uppercase with tracking. Numbers use `tabular-nums`. Monospace for checksums.

## Motif
- Header: inline SVG (about 3 KB), 17 nodes and curved edges with small mid-edge dots, cyan and lime, `aria-hidden`, no script, no animation.
- Cyan top border on the researcher and funder cards, lime on the contributor card; lime dot before each h2; lime edge on expanded detail rows; lime rule under the header.

## Polish and behavior
Focus-visible rings on links, buttons, inputs and sortable headers. Layout holds down to 375px: stats go 2x2, definition lists stack, tables scroll inside their wrapper. Print stylesheet drops the network, nav and controls, expands detail rows and uses black on white. Only motion is a 0.15s button color transition and smooth scroll, both disabled under `prefers-reduced-motion`.

## Implementation
Only `<style>`, `<header>`, the intro after `<main class="wrap">` and `<title>` changed, as in `site-demos/make_designs.py`. All Jinja data, filters, table, detail rows and JavaScript are unchanged.
