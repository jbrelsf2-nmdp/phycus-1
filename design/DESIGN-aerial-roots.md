# Design: Aerial Roots

## Concept
An editorial look in the register of a scientific journal or a foundation annual report. Large serif
headlines, a restrained palette, ruled sections and numbers set as figures. The banyan's aerial roots
(thin lines that hang from the canopy and become structural supports) provide the one motif: they
appear as vertical hairlines in the header, as column dividers, and as the rule beside each section
heading. The metaphor fits the project: many independent datasets held up by a shared standard.

## Palette
Contrast ratios computed with the WCAG 2.x relative-luminance formula.

| Hex | Role | Pair | Ratio |
|---|---|---|---|
| `#22262a` charcoal | Body text | on `#f6f3ea` page | 13.73:1 |
| `#575a52` | Muted text, labels | on `#f6f3ea` / on `#fdfcf7` card | 6.33:1 / 6.84:1 |
| `#3d5219` moss | Links, buttons, focus ring | on `#f6f3ea` / on `#fdfcf7` | 7.82:1 / 8.45:1 |
| `#ffffff` | Text on primary button | on `#3d5219` | 8.68:1 |
| `#f6f3ea` warm off-white | Page background, header text | on `#1e2225` | 14.44:1 |
| `#1e2225` | Header background | n/a | n/a |
| `#c4d48a` | Header figures, header focus ring | on `#1e2225` | 10.02:1 |
| `#d9e3b0` | Header links | on `#1e2225` | 11.87:1 |
| `#b9b8ad` | Header stat labels | on `#1e2225` | 8.03:1 |
| `#2f3f12` on `#e4e9d3` | Neutral badge | | 9.18:1 |
| `#4f3a0c` on `#efe6c8` | License badge | | 8.66:1 |
| `#7a2316` on `#f4d9d1` | "No license declared" badge | | 7.55:1 |
| `#3b3a2e` on `#ece8d6` | License notice | | 9.33:1 |
| `#22262a` on `#ebe7d8` | Table header | | 12.30:1 |
| `#7d826c` | Form control borders (non-text, needs 3:1) | on `#fdfcf7` | 3.87:1 |
| `#6b7f3a` mid moss | Decorative roots and rules only; never text | on `#f6f3ea` | 4.01:1 |

All text pairs exceed 4.5:1 (AA), and most exceed 7:1 (AAA).

## Typography
- Display: Georgia / Iowan Old Style / Palatino stack (system fonts, nothing downloaded). Used for the
  wordmark (up to 6.4rem), mission statement, section headings, population names, cite blocks and figures.
- Text and interface: the system sans stack, with uppercase letter-spaced micro-labels at .74-.78rem.
- Numbers use `tabular-nums lining-nums` and are right-aligned in the cohort and haplotype columns.
- Fluid sizes via `clamp()`; body line length capped near 68ch.

## Motif
- Header: ten thin curved hairlines (inline SVG, `currentColor`, non-scaling stroke) hang from the top edge, a few ending in a node.
- Intro: a row of short hanging roots above the mission statement.
- Dividers: 1px vertical rules between the four header figures, the three audience columns, collection cards and detail columns.
- Section headings carry a 2px vertical moss mark.
- The motif is decorative (`aria-hidden`); it never carries information.

## Audience rationale
- **Funders:** the four headline figures open the page in large type. A one-sentence mission and a
  "For funders and partners" column state what the catalog is and who governs it, using only text from the shared intro.
- **Researchers and scientists:** a serif reading face, aligned figures, sortable and filterable table,
  and detail rows that give license, citation (with copy button), checksums and method in labelled columns.
  The license notice sits right above the data so reuse terms are not missed.
- **Contributors:** a numbered four-step path with a primary "How to contribute" button, side by side with the other two paths.
- Plain wording throughout; no figures were added beyond those computed from the catalog.

## Behaviour and accessibility
- All Jinja data, filters, sorting, detail toggles and the copy button are unchanged.
- Skip link to the datasets table; visible 3px focus ring on every control; 44px-high form controls.
- Responsive: 3-column intro collapses to one column at 900px; stats go 2x2 and filters stack at 640px, designed for 375px (the table scrolls horizontally inside its container). Not checked in a rendered browser, because browser use was not allowed.
- Print: dark header becomes white, controls and motif are hidden, link URLs are printed after links, rows do not split across pages.
- `prefers-reduced-motion` respected (no animation is used otherwise).
