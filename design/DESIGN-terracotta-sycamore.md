# Design: Sycamore Fig

Branch `design/terracotta-sycamore`. Only `phycus/templates/index.html` changes: the `<style>` block,
the `<header>`, and an audience intro inserted after `<main class="wrap">`. Jinja data, table, filters,
details rows and JavaScript are unchanged.

## Concept

Inspired by *Ficus sycomorus* (the sycamore fig) and Mediterranean light: terracotta roofs, olive
groves, sand and limestone walls. The page is warm and calm, with generous spacing, so a long
catalog reads comfortably. Colour is used for structure (header, section markers, card tops, table
header rule), not decoration.

## Palette and contrast (WCAG 2.x, computed)

| Hex | Role | Pair tested | Ratio |
|---|---|---|---|
| `#faf6ee` | Page background (sand) | ink `#2e2a24` on it | 13.23 |
| `#fffdf9` | Cards, inputs (limestone white) | ink on it | 14.03 |
| `#2e2a24` | Body text (warm charcoal) | see above | AA/AAA |
| `#665c4e` | Muted text, labels | on page / card / table header | 6.08 / 6.45 / 5.38 |
| `#9a3f22` | Terracotta: links, focus ring, primary buttons | on page / card / detail row | 6.27 / 6.65 / 5.90 |
| `#ffffff` | Text on primary button | on `#9a3f22` | 6.76 |
| `#8a3a20` to `#763018` | Header gradient (deep terracotta) | `#fbf7ef` text | 7.26 or higher |
| `#f3dcae` | Header stat numbers, emblem leaf (sand gold) | on `#8a3a20` | 5.79 |
| `#fbe6c4` | Header links | on `#8a3a20` | 6.36 |
| `#f0ddc8` | Header tagline, stat labels | on `#8a3a20` | 5.87 |
| `#5b6130` | Olive: header rule, table header rule, vein | `#faf6ee` on it | 6.09 |
| `#3b4119` | Olive deep: headings, table header text | on page / table header | 8.55 (`#454b1f` variant) / 8.82 |
| `#e6e6c8` + `#3b4119` | Neutral badge | text on fill | 8.44 |
| `#f5e1b8` + `#6b3a0f` | License badge | text on fill | 7.31 |
| `#f6d9cf` + `#7d2314` | "No license declared" badge | text on fill | 7.42 |
| `#f6ead0` + `#4a3a14` | License notice | text on fill | 9.23 |
| `#8c7f6a` | Input borders (non-text, 3:1 needed) | on card | 3.86 |

Terracotta on sand is the risky pair. Plain terracotta (`#c0562f` and lighter) fails. The chosen
`#9a3f22` is darkened until it passes 4.5:1 on every surface it sits on. Hairline borders
(`#d9ccb3`) are decorative only; interactive controls use the stronger `#8c7f6a`.

## Typography

- Headings and the mission statement: Georgia / Iowan Old Style / Palatino serif stack. It adds a
  humane, scholarly tone. No web fonts are loaded.
- Body, table and controls: Segoe UI / system-ui sans stack for legibility at small sizes.
- Scale: 13 / 15 / 17 / 22 / 40 px steps (`--step--1` to `--step-3`), body line height 1.55,
  measure capped near 52 em for the mission and 34 em for card text.
- Numbers use `font-variant-numeric: tabular-nums` and right alignment (cohort, haplotypes,
  header stats) so columns compare at a glance.

## Emblem

A sycamore-fig leaf as inline SVG (`aria-hidden`, no external file): a broad, rounded leaf with a
slightly heart-shaped base, a short petiole, a midrib and three pairs of veins. Fill is sand gold
on the terracotta header, veins are olive. It is decorative; the PHYCUS name carries the meaning.

## Layout and polish

- Header: terracotta gradient, olive base rule, the four stats in a 4-column grid (2 columns under
  900 px), skip link to the datasets.
- Intro: one mission sentence, then three equal cards (researchers, contributors, funders and
  partners), each with a coloured top edge and one clear action.
- Collection cards: terracotta top edge, aligned definition lists, long DOIs and URLs wrap.
- Table: uppercase small header with olive rule and sort affordance (arrows), row hover, sand
  detail panel with terracotta sub-headings, citation in a left-ruled box.
- Focus: a 3 px terracotta outline on every link, button, input and select (light outline on the header).
- Responsive: no horizontal overflow down to 375 px (cards use `min(100%, 340px)`, filters stack,
  definition lists become one column, the table scrolls inside its card).
- Print: white background, black text, filters, buttons and sort arrows hidden, cards and rows
  kept unbroken across pages.
- `prefers-reduced-motion` disables smooth scrolling.

## Audience rationale

Visitors are contributors, potential funders, and scientists and researchers.

- **Researchers** need to find a population, check the license, cite it and verify a download.
  Hence the aligned numeric columns, visible license badges, a citation box with copy button,
  and the SHA-256 shown in the details row.
- **Contributors** need to know what to do. The intro lists the four steps in order, with one
  button to the publishing guide.
- **Funders and partners** need to judge purpose, governance and openness quickly. The mission
  sentence and the third card say what the catalog is for, who governs it, and that the code is
  open. The header stats give scale at a glance.
- The tone is plain and factual. The intro text is the shared audience text from
  `make_designs.intro_html()`; no new claims or numbers were added.
