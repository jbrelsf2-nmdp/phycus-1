# Design: Ripe Fig

## Concept
Plum and fig purple with leaf green on warm cream. The fig is a fitting image for a catalog of
shared fruit-of-research data: ordinary, cultivated, and meant to be passed around. Purple carries
structure (header, headings, links, primary actions). Green marks orientation (section markers,
audience-card tops, detail-panel headings). Cream keeps long reading sessions comfortable.

## Audience rationale
- **Researchers** need to scan and compare. The table has a distinct small-caps header row, alternating
  rows, right-aligned tabular numerals, visible sort affordances, and a keyboard-focusable scroll region.
- **Contributors** get a numbered four-step path and one clear action ("How to contribute") above the data.
- **Funders** see four headline figures in the header (datasets, collections, individuals, haplotypes),
  all computed from the catalog, plus plain statements about DOIs, versioning, license and open code.
  No claims beyond what the catalog and project state.

## Palette and contrast (WCAG 2.x, computed)
| Token | Hex | Role | Pair | Ratio |
|---|---|---|---|---|
| ink | `#2a1a25` | body text | on cream `#fbf6f3` | 15.4 |
| muted | `#6f5d68` | secondary text | on cream / white / table head | 5.7 / 6.1 / 5.3 |
| plum (accent, link) | `#7b3f6e` | links, buttons, card tops | on cream | 7.1 |
| on-accent | `#ffffff` | primary button text | on plum | 7.6 |
| deep plum (h2) | `#4a1f3d` | headings, button hover | on cream | 12.6 |
| header ink | `#fff5f7` | header text | on `#6a3260` (lightest gradient end) | 8.8 |
| header link | `#f6c9d0` | header nav | on `#6a3260` | 6.3 |
| header stat | `#c9e3a8` | stat figures | on `#6a3260` | 6.7 |
| leaf | `#5b8a3a` | decorative markers only | on white | 4.1 (non-text) |
| leaf text | `#3f6a28` | reserved green text | on cream | 5.9 |
| badge | `#2f4f1f` / `#e8f0dd` | collection count | | 7.9 |
| license badge | `#6b2347` / `#f6dbe2` | license | | 8.3 |
| no-license badge | `#7a2a1a` / `#fbe0d0` | warning | | 7.7 |
| notice | `#5a2a3a` / `#fcefe9` | license notice | | 10.2 |
| input border | `#8a7480` | form controls | on white | 4.3 (needs 3.0) |
| focus ring | `#1f5fbf` | keyboard focus, 3px | on cream | 5.7 |

All text pairs are at least 4.5:1. The initial generated gradient ended at `#9c5a86`, where header
links reached only 3.4:1; the gradient now ends at `#6a3260`.

## Typography
- Display (h1, h2, h3, stat figures, mission line): Charter, then Sitka/Cambria/Georgia. System serifs,
  no web fonts, so the page loads without external requests.
- Body and tables: system sans-serif at 15px.
- Scale (about 1.2): 13 / 15 / 17 / 20 / 24 / 36 px. Spacing on a 4px base (4, 8, 12, 16, 24, 32, 48).
- Prose measure capped at 62 to 75 characters.

## Emblem
A fig fruit in plum with a pink highlight stroke and a green leaf, drawn as inline SVG
(`aria-hidden`, colors from CSS variables). h2 markers reuse a small leaf-green drop shape.

## Behavior and accessibility
- Skip link, landmark labels, 3px focus ring on all controls, scrollable table region is focusable.
- Responsive: 4-column controls collapse to 2, then 1; stats to 2 columns; definition lists stack at
  520px; checked down to 375px width by layout rules (not visually in a browser; no browser use allowed).
- Print: header simplified, controls and buttons hidden, details rows hidden, external link URLs shown.
- Jinja data, filters, sort, details toggle and copy-citation JavaScript are unchanged.
