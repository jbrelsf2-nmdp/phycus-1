# Design: Canopy

## Concept
Light and airy, like looking up through leaves on a clear day. A white page with pale sage
washes, deep teal for structure and text emphasis, and one sunlit-yellow accent used sparingly
(header top rule, stat underlines, row hover, focus halo). The look is a clean scientific
publication, not a marketing site. Nothing is decorative at the cost of legibility.

## Palette (contrast computed with WCAG 2.x relative luminance)
| Hex | Role | Pairing | Ratio |
|---|---|---|---|
| `#16302e` | Body text | on `#ffffff` | 14.0:1 |
| `#16302e` | Text on header wash `#e9f4ec` / hover `#fff3c4` | | 12.4 / 12.6:1 |
| `#2c4a47` | Header tagline | on `#e9f4ec` | 8.6:1 |
| `#5d726f` | Muted text, labels | on `#ffffff` / `#f4f9f6` / `#fff3c4` | 5.1 / 4.8 / 4.6:1 |
| `#1b6b66` | Links | on `#ffffff` / `#e9f4ec` / `#fff8dc` | 6.3 / 5.6 / 5.9:1 |
| `#1b4d4a` | Headings, primary buttons, stats | on `#ffffff`; white on teal | 9.5:1 |
| `#1b4d4a` | Badge text | on `#e6f2ea` | 8.3:1 |
| `#5a4508` | License badge text | on `#fdf1c7` | 8.1:1 |
| `#7a2a1a` | "No license" badge text | on `#fde2dc` | 7.9:1 |
| `#4d3e0c` | Notice text | on `#fff8dc` | 9.8:1 |
| `#7a9a86` | Form field borders (non-text, needs 3:1) | on `#ffffff` | 3.1:1 |
| `#f2c94c` | Sun accent (never used for text) | `#1b4d4a` text on it | 6.0:1 |
| `#8fb996` | Leaf fill (graphic, outlined in teal) | on `#ffffff` alone | 2.2:1, so it is outlined |

Risk notes: sage and yellow fail as text on white (yellow 1.6:1, sage 2.2:1), so both are used
only as fills, rules and halos. Every text color is a teal or ink shade. Focus uses a 3px teal
outline plus a yellow halo.

## Typography
System font stack (no web font loading, fast, no external requests). H1 scales 2rem to 2.8rem
with `clamp`; h2 1.5rem; card titles 1.15rem; body 1rem at 1.6 line height; table 0.95rem with
tabular numerals. Table headers are small uppercase with letter spacing. The lead paragraph is
capped at 68ch for readability.

## Emblem
A ficus leaf (sage fill, teal outline and veins) with a small sun disc in the upper right.
Outlined so it holds contrast on white. Has `role="img"` and an accessible label.

## Layout and behavior
- Header: yellow top rule, brand, links, then a four-cell stat strip (datasets, collections,
  individuals, haplotypes) that goes 2x2 on tablets and phones.
- Three audience cards (researchers, contributors, funders); the contributor card is
  highlighted with the yellow top rule.
- Sticky table header, zebra on summary rows, yellow-tinted hover, sortable column cue.
- At 640px and below the table becomes stacked cards using `data-label` per cell; filters go
  full width. Layout checked by CSS reasoning down to 375px (no fixed widths, `min(100%,340px)` cards).
- Skip link, visible focus on all controls, `aria-live` result count, reduced-motion support.
- Print: header and filters hidden controls removed, link URLs shown after links, rows kept intact.

## Audience rationale
- Researchers: the table is the product. Readable numerals, clear filters, details expand with
  license, citation, checksum and downloads, unchanged from the original data.
- Contributors: a numbered four-step path and a prominent "How to contribute" button.
- Funders: headline totals in the first screen and a plain statement of governance and openness.
  No claims beyond what the catalog and project state.
