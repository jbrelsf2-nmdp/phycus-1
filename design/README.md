# PHYCUS design options (team/design)

Ten ficus-themed designs, one branch each off `main`: `design/banyan`, `design/ripe-fig`, `design/canopy`,
`design/night-forest`, `design/herbarium`, `design/aerial-roots`, `design/fig-wasp`,
`design/terracotta-sycamore`, `design/strangler-network`, `design/high-contrast-ink`.
Each branch changes only `phycus/templates/index.html` and adds `design/DESIGN-<name>.md`.

- `tools/make_designs.py`: generated the starting point for the first five designs.
- `tools/make_chooser.py`: builds the local comparison page from built demos and `shots/`.
- `shots/`: desktop (1440 px) and phone (390 px) screenshots taken 2026-12-15.

Related branches: `research/copywriting` (fact-checked copy), `research/contrast-audit` (WCAG audit tool and
report), `research/ficus-motifs` (SVG emblems), `research/funder-audience` (audience research),
`feat/dataset-pages`, `feat/schema-org-dataset`.

## All designs on one branch (`integrate/all-designs`)

The ten design branches are merged here. Each design is a template in
`phycus/templates/designs/<key>.html`; the original stays `phycus/templates/index.html`.
The list and labels are in `phycus/designs.py`.

```bash
# default build: unchanged, only index.html (original design)
python -m phycus.cli --submission-dir submission --output-dir _site

# every design, with a "Design" menu (bottom right) on each page
python -m phycus.cli --submission-dir submission --output-dir _site --design-picker

# make another design the default index.html
python -m phycus.cli --submission-dir submission --output-dir _site --design canopy --design-picker
```

With `--design-picker` the default design is `index.html` and every other design is
`index-<key>.html`. All designs share the data, filters, details rows, dataset pages
(`datasets/<slug>.html`) and the schema.org JSON-LD. The GitHub Pages workflow is not changed, so
production keeps building the original design until a design is chosen.

Before choosing: the funders card in most designs still says PHYCUS supports transplant donor
matching and is governed by a neutral scientific society. Neither claim is sourced
(`design/copy.md`, fact-check table). `design/aerial-roots`: the header root lines cross the
large stats numbers.
