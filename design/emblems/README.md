# PHYCUS emblem set

All SVGs use a viewBox, no external references, and are under 1 KB. Recolor through CSS variables: `--leaf`, `--vein`, `--bark`, `--fruit`. Each falls back to `currentColor` (`--vein` falls back to white). Inline them in the page and set the variables on a parent element. Sources and cultural notes: [RESEARCH-NOTES.md](RESEARCH-NOTES.md).

| File | Subject | Intended use |
|---|---|---|
| `fig-syconium.svg` | Fig cross-section (the ficus "fruit") | **Primary mark candidate.** Simple, readable at 16/32 px, ties to the fig-wasp mutualism. |
| `fig-leaf-carica.svg` | Lobed common-fig leaf | Header icon (64 px), alternate primary. Lobed silhouette is distinct from generic leaf icons. |
| `banyan.svg` | Banyan canopy with prop roots | Header or section icon (64 px) for "network/community". Too detailed under 32 px. |
| `bodhi-leaf.svg` | F. religiosa leaf with drip tip | Decorative or bullet use only, 24-64 px. See cultural care note. |
| `sycamore-leaf.svg` | F. sycomorus leaf | Secondary leaf accent, 24-64 px. Proportions unverified. |
| `aerial-roots-divider.svg` | Hanging roots rule | Section divider, full width (480:40). Not for small sizes. |
| `wordmark-ideas.svg` | Leaf plus PHYCUS text | Header lockup concept. Text uses a system serif; outline the glyphs before production. |

## Recommendation
Use `fig-syconium.svg` as the primary mark. It is the most distinctive of the set, holds up at 16 px (a filled shape with a stem), avoids sacred-tree imagery, and its meaning (a closed structure that depends on a partner species) fits a shared data commons. Pair it with the wordmark. Use `banyan.svg` and the divider as secondary motifs for network and community themes.

Verification: each file parses with `xml.etree`. Four were rendered once via macOS Quick Look to check shapes. Favicon legibility at 16 px was not tested.
