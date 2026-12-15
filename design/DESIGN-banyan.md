# PHYCUS design: Banyan

## Concept
A banyan grows by dropping aerial roots that become new trunks, so one tree becomes a connected grove. That is
how PHYCUS works: many independent labs and registries each publish a dataset, and the catalog joins them into
one citable whole. The header is a deep forest canopy; thin aerial roots hang below it into the page.

Audience: contributors (who need to know how to submit), funders and partners (who need to see scale and
governance), and researchers (who need to find, check, cite and download data). The page keeps the original
information, adds a three-path introduction ("For researchers / contributors / funders and partners"), and
leaves the dataset table and its details rows unchanged in function.

## Palette
Ratios are WCAG 2.x relative-luminance contrast, computed, not estimated. AA needs 4.5:1 for normal text and 3:1 for large text and UI components.

| Name | Hex | Role | Contrast |
|---|---|---|---|
| Cream | `#f5f1e6` | page background; text on header | 7.06 on header end `#2c5a3c`; 10.57 on header start `#1f3d2b` |
| Parchment | `#fffdf7` | cards, table, inputs | n/a (surface) |
| Ink | `#1f2a22` | body text | 13.17 on cream; 14.62 on parchment |
| Canopy | `#1f3d2b` | headings, header gradient start | 11.73 on parchment |
| Canopy light | `#2c5a3c` | header gradient end | n/a (surface) |
| Leaf | `#2f6b3f` | links, card accent | 5.65 on cream; 6.26 on parchment |
| Moss grey | `#5a665a` | secondary text (labels, notes) | 5.34 on cream; 5.93 on parchment; 5.63 on detail rows |
| Sage mist | `#d6e4d0` | secondary text in header | 6.02 on `#2c5a3c`; 9.01 on `#1f3d2b` |
| Fig gold (light) | `#f1d58a` | header links and stat numbers, focus ring in header | 5.55 on `#2c5a3c`; 8.31 on `#1f3d2b` |
| Fig gold | `#c99a2e` | accents, primary button fill, bullets | ink on gold 5.77; ink on hover gold `#dcae45` 7.21. As a bare graphic on cream it is only 2.28, so it is never used alone for meaning |
| Bark | `#6b4f3a` | focus ring, aerial roots, sort arrows | 6.63 on cream; 7.36 on parchment |
| Gold-brown | `#7a5a12` | secondary button text and border | 6.26 on parchment; 5.64 on cream |
| Licence badge | `#5c430c` on `#f4e4b8` | licence badge | 7.35 |
| No-licence badge | `#7a2a1a` on `#f3d6cf` | missing licence | 7.05 |
| Default badge | `#1f3d2b` on `#e3ecdf` | counts | 9.84 |
| Table head | `#1f3d2b` on `#eaefe2` | column headers | 10.19 |
| Notice | `#4a3a12` on `#f9efd2` | licence notice | 9.61 |
| Input border | `#8c8470` | form field outline | 3.65 on parchment (UI component, needs 3:1) |

Header text no longer uses opacity, so the ratios above are the real rendered values.

## Typography
- Headings and the mission statement: serif stack (Iowan Old Style, Palatino, Georgia). It reads as scholarly and needs no web font download.
- Body, table and controls: system sans-serif, with tabular figures for numbers.
- Scale (ratio about 1.2 on 16px): 13, 14, 16, 18, 22, 28, 44px. Smaller sizes on screens narrower than 600px.
- Spacing uses an 8px base (4, 8, 12, 16, 24, 32, 48, 64).
- Body line height is 1.6; the mission statement is limited to 60 characters per line.

## Emblem
A round badge holding a banyan: broad two-tone canopy, short trunk, four aerial roots reaching down, and three
fig-gold fruit. It has `role="img"` and an aria label. The aerial roots under the header are decorative
(`aria-hidden`) and ignore pointer events.

## Usability and robustness
- Visible focus: 3px bark ring on light surfaces, gold ring on the header.
- Skip link to the datasets table.
- Responsive to 375px: stats form a 2x2 grid, filters stack, cards fill the width, and the table scrolls sideways with the Population column pinned.
- Print: header on white, controls, buttons and roots hidden, links show their address, table headers repeat.
- All Jinja variables, filters, details rows, sorting, copy-citation and the existing JavaScript are unchanged.

## Why it suits the audience
Researchers get a calm, high-contrast reading surface and plain labels. Contributors see a numbered submission path in the first screen. Funders see the four headline figures in the header and a short governance statement. The green and brown palette signals a long-lived, shared resource and avoids the look of a commercial product page.
