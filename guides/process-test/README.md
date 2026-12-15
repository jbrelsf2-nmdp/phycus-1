# Process test inputs

Configs for the end-to-end process test recorded in `../process-test-2026-12-14.md`.

- `prepare.json`: input to `hfx-prepare-release` (drops `Count`, runs QC, writes README and data dictionary).
- `populations.csv`: population table for the two synthetic test populations.
- `zenodo-release.json`: input to `hfx-zenodo`. Targets the sandbox community `sip-sandbox`.

The test data are synthetic (derived from `hfx-tools/example/HEGL_AFA.csv`) and are not stored here.
