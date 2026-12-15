# Design: Night Forest

Branch `design/night-forest`. Only `phycus/templates/index.html` changes. All Jinja data, the filter controls, the sortable table, the details rows and the JavaScript are unchanged.

## Concept
A dark, low-glare reading theme. The page sits on forest-floor greens, with lichen green for structure and actions and fig-rose for the few places that need attention (license notice, links in the header, focus ring). The leaf emblem stands for living, branching lineage. Aerial roots hang from the header into the page, a nod to haplotypes inherited along a line. Nothing is animated.

## Palette
Contrast ratios are WCAG 2.x, computed from the hex values.

| Token | Hex | Role | Contrast |
|---|---|---|---|
| `--bg` | `#0f1a14` | page background | n/a |
| `--card` | `#15241b` | cards, table, controls | n/a |
| `--ink` | `#e3ece5` | body text (off-white, no pure white) | 14.8:1 on bg |
| `--muted` | `#93a59a` | labels, secondary text | 6.9:1 on bg, 6.2:1 on card |
| `--link` / `--accent` | `#a3c95a` | links, primary button fill, accents | 9.4:1 on bg, 8.5:1 on card |
| `--h2` / `--btn-ink` | `#c5e08c` | headings, outline buttons, table headers | 11.1:1 on card |
| `--hdr-link` | `#e8a3b4` | header nav links | 5.6:1 on header gradient corner (`#20402c`), 8.8:1 on bg |
| `--fruit` | `#d98ca0` | card top rule, notice rule (decorative) | 7.0:1 on bg |
| `--line-strong` | `#6f9179` | input borders, table header rule | 5.1:1 on bg (needs 3:1) |
| `--line` | `#2b4233` | card and row dividers (decorative) | n/a |
| `--focus` | `#f2c1cd` | focus ring, 3px | high on all surfaces |
| badge: data license | `#f2c1cd` on `#3a2530` | named license | 8.9:1 |
| badge: no license | `#f0a99a` on `#3d2420` | no license declared | 7.4:1 |
| badge: count | `#c5e08c` on `#203527` | dataset count | 9.0:1 |
| primary button | `#0f1a14` on `#a3c95a` | main actions | 9.4:1 |

All text pairs meet 4.5:1. Muted text meets it with margin.

## Not relying on color alone
- Links are underlined in every context, including the header.
- The "no license declared" badge has a dashed border and its text says so; named licenses have a solid border.
- Sort buttons carry an arrow glyph, focus has a 3px ring, and hover on buttons changes fill as well as color.

## Typography
- Headings and the mission statement: Charter / Iowan Old Style / Palatino / Georgia (system serif), giving a scholarly tone without a web font download.
- Body and tables: the system sans stack.
- Type scale, ratio 1.2: 0.8, 0.875, 1, 1.15, 1.4, 1.75, 2.5 rem. Body is 1rem at line-height 1.6. Reading text is capped at 60 to 68 characters per line.
- Numbers use tabular figures and are right-aligned in the table.
- Spacing uses a 4, 8, 12, 16, 24, 32, 48 px scale.

## Layout and hierarchy
1. Header: name, one-line description, links, four statistics.
2. Mission sentence, then three audience cards (researchers, contributors, funders and partners) with one primary action each.
3. License notice.
4. Collection cards (rose top rule).
5. Dataset controls and table. Uppercase small headers, sticky header row, subtle row banding, hover highlight, expandable details panel on a darker surface.

Responsive: cards and filters use `min(100%, N px)` so nothing overflows at 375px. The statistics become a 2x2 grid below 560px. The table keeps a 720px minimum width inside a horizontal scroll container, so columns stay readable.

## Emblem
A leaf in `--leaf` with veins in lichen green, decorative (`aria-hidden`). The aerial-root strip uses `currentColor` at 35% opacity.

## Print
`@media print` switches to white paper and near-black text, removes the header gradient, roots, filters and buttons, and gives badges and cards plain borders. External links print their URL after the link text. Rows and cards avoid page breaks. Details rows stay collapsed; open them before printing if needed.

## Audience rationale
- Researchers need to scan and compare. Banded rows, right-aligned numbers, sortable columns, and license badges that read at a glance support that.
- Contributors need a clear route in. The "For contributors" card gives four steps and one button.
- Funders need credibility quickly. The statistics, a plain mission sentence and the governance and open-code statement sit above the fold, and the print view works for sharing in a packet.
- Dark mode is a preference, not a default for every reader, so the print view is light and the colors are muted instead of glowing.

## Not verified
Rendered in no browser (rules forbid the shared browser), so contrast is computed and layout is reasoned from the CSS. Check at 375px and in print preview before adopting. `prefers-color-scheme` is not honored: the design is always dark on screen.
