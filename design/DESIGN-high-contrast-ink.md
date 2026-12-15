# PHYCUS design: Ink & Leaf

Branch `design/high-contrast-ink`. File changed: `phycus/templates/index.html` (style, header, audience intro, and small accessibility attributes). Jinja data, filters, table and JavaScript behaviour are unchanged.

## Concept

Accessibility first, elegant rather than stark. Near-black ink on white, one ficus green used for links, buttons, rules and the emblem. No gradients, shadows or textures. Hierarchy comes from type size, serif headings, weight and thin rules, so the page reads like a well-set journal page. Every text pair meets WCAG AAA (7:1 or more).

## Palette and contrast

Ratios are WCAG 2.x relative-luminance ratios, computed for each pair.

| Hex | Role | Used on | Ratio |
|---|---|---|---|
| `#111812` ink | Body and heading text | `#ffffff` page/cards | 18.05:1 |
| `#111812` ink | Text in table header, detail rows, controls bar | `#f3f6f2` tint | 16.57:1 |
| `#111812` ink | Row text on hover; license badge text | `#e9f0e8` hover / `#e4eee3` badge | 15.56:1 / 15.16:1 |
| `#3d4a40` muted | Secondary text, labels, stat captions | `#ffffff` | 9.33:1 |
| `#3d4a40` muted | Same, on tint and hover | `#f3f6f2` / `#e9f0e8` | 8.56:1 / 8.03:1 |
| `#0b5a2b` green | Links, outline buttons, sort arrows | `#ffffff` | 8.36:1 |
| `#0b5a2b` green | Links in detail rows / on hover | `#f3f6f2` / `#e9f0e8` | 7.67:1 / 7.20:1 |
| `#ffffff` | Text on primary buttons and skip link | `#0b5a2b` | 8.36:1 |
| `#ffffff` | Text on primary button hover | `#07421f` | 11.61:1 |
| `#6b0f0f` | "No license declared" badge text | `#fbe8e6` | 10.46:1 |
| `#5b685e` edge | Input, select and badge borders (non-text, needs 3:1) | `#ffffff` | 5.86:1 |
| `#cdd6cf` line | Decorative hairlines only; never the sole indicator | `#ffffff` | about 1.5:1 (decorative) |

Focus ring: 3px `#0b5a2b` outline with 3px offset and a white halo, 8.36:1 against white. It appears on every link, button, input, select and the scrollable table region.

## Typography

- Body: system sans, 17px (16px under 520px), line height 1.6.
- Headings, mission statement and stat numbers: Georgia (serif fallback stack). h1 2.6rem, h2 1.65rem, h3 1.25-1.3rem.
- Table: 1rem, tabular numerals, numeric columns right-aligned with right-aligned headers.
- Measure: mission text 62ch, notice 75ch.

## Emblem

A single-colour ficus leaf (`currentColor`, green) with the midrib and veins cut out in white. It is decorative (`aria-hidden`) and reproduces in one-colour print.

## Accessibility details

- Skip link to `#main`; landmarks `header`, `nav` (labelled), `main`.
- All four filter controls have visible text labels bound with `for`/`id`.
- Sort buttons are `type="button"` inside `th scope="col"`; `aria-sort` is `none` until sorted, then `ascending` or `descending`, and an arrow shows the state (not colour alone).
- Details buttons keep `aria-expanded` and gain `aria-label="Details for <population>"`.
- The table scrolls inside a focusable labelled region on narrow screens; the count line is `aria-live="polite"`.
- Table has a screen-reader caption. Targets are at least 40px tall; filter controls 46px.
- Responsive: checked in CSS down to 375px (stats become 2x2, definition lists stack, cards use `min(100%, ...)` so nothing forces horizontal scroll except the table region).
- `prefers-reduced-motion` honoured (the page uses no animation). Print: filters, buttons and nav hidden, external link URLs printed after links, rows kept intact, no backgrounds needed.

## Audience rationale

- Scientists and researchers: large comfortable type, aligned numerals and clear license badges make the table easy to scan; cohort, haplotype count, loci and license are visible without opening a row; citation, checksum and DOI sit in the details.
- Contributors: a numbered four-step path with one clear button, placed before the catalog.
- Funders and partners: the header shows four totals taken from the catalog (datasets, collections, individuals, haplotypes), and a short plain statement says what the project is and who governs it. All wording reuses the shared intro text; no new claims or numbers.
