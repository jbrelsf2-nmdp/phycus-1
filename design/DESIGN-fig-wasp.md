# Design: Fig & Wasp

Branch `design/fig-wasp`. Only `phycus/templates/index.html` changes. All Jinja data, the four header
statistics, the filters, the table, the details rows and the JavaScript are unchanged.

## Concept

A fig is not a fruit in the usual sense. It is a closed flask whose flowers are inside, and fig wasps
enter through a small opening to pollinate them. Fig and wasp each depend on the other. PHYCUS has the
same shape: contributors supply frequency datasets, curators review and publish them, and neither role
works alone. The emblem shows a fig in cross-section with one small wasp at its opening. The page
makes no biological or factual claims about figs; the image is a metaphor only.

The tone is warm and approachable (cream paper, serif headings, coral and ochre accents) but
scientific (deep green, tabular numerals, restrained ornament, no cartoon shapes).

## Palette

Bright coral and ochre fail AA for text on cream, so they are used only for decoration (rules,
bullets, borders, emblem). Text and controls use the darker variants. Ratios are WCAG 2.x relative
luminance contrast, computed from the hex values.

| Role | Hex | Used for | Contrast |
|---|---|---|---|
| Cream | `#FBF6EA` | page background | base |
| Card | `#FFFDF8` | cards, table, inputs | base |
| Ink | `#1F2A22` | body text | 13.79 on cream, 14.62 on card |
| Muted | `#55625A` | labels, secondary text | 5.93 on cream, 6.30 on card, 5.37 on table header |
| Deep green | `#173B2D` | header, headings | 11.45 on cream |
| Green | `#1F5C43` | links, primary buttons | 7.29 on cream, 7.86 white on green |
| Coral (text) | `#A8391F` | hover, focus ring, step numbers, sort arrows | 5.95 on cream, 6.42 white on coral |
| Coral bright | `#E2634B` | decoration only (rules, fig flesh) | 3.18 on cream (not used for text) |
| Ochre (text) | `#7A5400` | reserved ochre text | 6.29 on cream |
| Ochre bright | `#D6962B` | decoration only (header rule, bullets, wasp) | 2.36 on cream (not used for text) |
| Header soft text | `#CFE0D3` | tagline, stat labels | 8.97 on deep green |
| Header link | `#F3C77A` | nav links, focus ring in header | 7.80 on deep green |
| Header stat | `#F6A58F` | the four statistics | 6.29 on deep green |
| Badge, collection | `#1F3F30` on `#DCEAD9` | collection and count badges | 9.28 |
| Badge, license | `#5C4000` on `#F6E3B0` | license badges | 7.55 |
| Badge, no license | `#8A2A14` on `#F9DCD3` | "no license declared" | 6.69 |
| Notice | `#4A3300` on `#F6E3B0` | license notice | 9.37 |
| Input border | `#7C8576` | form field outline | 3.77 on card (UI component, needs 3.0) |

## Typography

- Headings, mission statement and statistics: Georgia, falling back to Iowan Old Style, Palatino and
  system serif. No web fonts are loaded.
- Body, table and controls: the system sans-serif stack.
- Scale: h1 `clamp(2rem, 5vw, 2.75rem)`, h2 `clamp(1.35rem, 2.6vw, 1.7rem)`, card and audience
  headings 1.2rem, body 1rem, table 0.92rem, labels 0.76 to 0.78rem uppercase with letter spacing.
- Spacing uses a fixed scale (0.25, 0.5, 0.75, 1, 1.5, 2.25, 3.25 rem).
- Numbers use `font-variant-numeric: tabular-nums` and right alignment in the table.

## Emblem

Inline SVG, about 92 px wide in the header (64 px under 640 px). Deep green skin, a coral interior,
ochre seed-like dots for the florets, a cream channel for the opening, and a small ochre wasp with two
translucent wings. It has `role="img"` and an `aria-label`. No external assets.

## Audience rationale

Visitors are contributors, potential funders, and scientists and researchers.

- The header shows the four statistics first, so a funder sees scale at a glance.
- A one-paragraph mission follows, then three equal cards: researchers (browse, download, verify,
  cite), contributors (four numbered steps and a single call to action), and funders and partners
  (why shared, citable data matters; open code). The wording is the shared `intro_html()` text.
- Datasets are the working area for researchers: filters at the top, sortable columns, right-aligned
  numbers, license and citation next to the data, and a copy-citation button.
- The license notice keeps its prominent position, with a left rule instead of a boxed warning.

## Polish and accessibility

- Focus: a 3 px coral outline on every link, button, input and select, and an ochre outline inside
  the dark header. A "Skip to content" link is the first focusable element.
- Responsive: layouts use `min(100%, ...)` grid tracks so nothing overflows at 375 px. The four
  statistics become a 2 by 2 grid under 640 px. The table scrolls horizontally inside its frame and the
  open details panel stays pinned to the visible edge.
- Print: header and text turn black on white, filters, buttons and expanded details are hidden,
  cards and the table avoid page breaks inside.
- Motion: only smooth scrolling, disabled under `prefers-reduced-motion`.

## Not verified

The layout was not checked in a browser (the shared browser is off limits to this task). Contrast
ratios are computed; the 375 px and print behavior come from the CSS only.
