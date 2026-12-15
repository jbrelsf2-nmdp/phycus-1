# Design: Herbarium

## Concept
A botanical plate. The page reads like a curated herbarium sheet: parchment ground, ink text,
olive and sepia accents, and framed "specimen label" cards with a double rule and small-caps
tag line. The metaphor fits the content: PHYCUS is a curated collection of datasets, each with
provenance, a citation and a license, as a herbarium specimen has a label with collector,
locality and determination. The tone is scholarly and plain. No decoration carries information.

## Audience rationale
- **Researchers:** long-form reading comfort (17px serif, 1.6 line height), tabular lining
  numerals in the dataset table so cohort and haplotype counts align, sticky column headers,
  visible keyboard focus, citation and license shown plainly.
- **Contributors:** the "For contributors" path stays numbered and prominent near the top.
- **Funders and partners:** the four header statistics (datasets, collections, individuals,
  haplotypes) are first on the page; the serif, archival look signals stewardship and permanence.
  The mission paragraph uses a drop cap to read as an editorial statement, not marketing.

## Palette
Contrast is the WCAG 2.x relative-luminance ratio, computed for the pairs actually used.
AA requires 4.5:1 for normal text and 3:1 for UI components.

| Hex | Role | Pair | Contrast |
|---|---|---|---|
| `#f4ecd8` | Page background (parchment) | | |
| `#fbf6ea` | Card and input background | | |
| `#efe4c8` | Header background | | |
| `#2b2a26` | Body ink | on `#f4ecd8` | 12.20 |
| `#2b2a26` | Body ink | on `#fbf6ea` | 13.32 |
| `#2b2a26` | Header ink | on `#efe4c8` | 11.36 |
| `#5f5644` | Muted text, labels | on `#fbf6ea` / `#f4ecd8` | 6.71 / 6.15 |
| `#5f5644` | Muted text on table head | on `#efe6cf` | 5.82 |
| `#4a4333` | Header tagline, stat labels | on `#efe4c8` | 7.75 |
| `#4a5a2a` | Links, outline buttons, stat numbers (olive) | on `#fbf6ea` | 6.99 |
| `#4a5a2a` | Links on page ground | on `#f4ecd8` | 6.40 |
| `#4a5a2a` | Header stat numbers | on `#efe4c8` | 5.96 |
| `#566a34` | Accent fill (primary button) with `#fbf6ea` text | | 5.55 |
| `#6b4e1f` | Header nav links (sepia) | on `#efe4c8` | 6.07 |
| `#3d3a2c` | Headings, table head text | on `#f4ecd8` / `#efe6cf` | 9.69 / 9.18 |
| `#4a3c22` | Notice text | on `#f8f0dc` | 9.43 |
| `#3d3a2c` | Badge text | on `#e6e2c8` | 8.74 |
| `#5a4222` | License badge text | on `#ead9b4` | 6.74 |
| `#6e2a18` | "No license" badge text | on `#ecd2c4` | 7.26 |
| `#3f5226` | Focus ring (3px) | on `#f4ecd8` | 7.29 |
| `#8a7c5a` | Input border | on `#fbf6ea` | 3.81 (UI, needs 3) |
| `#b9a97f` | Card frame rules (decorative) | | not required |

Changes from the generator's starting palette: muted text, link, accent, header link and
stat colors were darkened (for example the accent `#6e7f4f` gave a lower button contrast).

## Typography
System fonts only, no downloads: `Georgia, "Iowan Old Style", "Palatino Linotype", Palatino,
"Times New Roman", serif`.
- Body 1.0625rem / 1.6. Table 0.95rem with `tabular-nums lining-nums`.
- H1: uppercase, wide tracking, fluid size `clamp(1.7rem, 5vw, 2.3rem)`.
- H2: italic, with a hairline rule. H3/H4, table heads and card tags: small caps with
  letter-spacing, as on a specimen label.
- Mission paragraph: 1.2rem with a drop cap.

## Emblem
A single pressed leaf (olive fill, ink midrib and veins) in the header, `aria-hidden`, drawn as
inline SVG using palette variables. Section headings carry a small rotated leaf-shaped bullet.

## Behavior and accessibility
- Responsive: single-column cards, stacked full-width filters, tighter padding at 640px and
  below; the table scrolls horizontally inside its frame. Designed for 375px.
- Focus: 3px olive ring on all interactive elements, including sort buttons.
- Print: white ground, filters, nav and buttons hidden, cards and table avoid page breaks,
  links underlined in black, table not clipped.
- Reduced motion respected for smooth scrolling.
- All Jinja data, filters, sortable table, detail rows, copy-citation and JavaScript are unchanged.
