# HFX → Zenodo → PHYCUS process test log

Started 2026-12-14 by Jason Brelsford. Goal: run the whole process from beginning to end, following
only the written docs, and record every step that is unclear, wrong or missing.

Versions under test:
- `societyforimmunepolymorphism/hfx-tools` @ `2057228` (hfx-tools 0.2.0)
- `societyforimmunepolymorphism/phycus` @ main, 2026-12-14
- Python 3.12 (uv), macOS, NMDP network

Test data: two synthetic populations (TSTA, TSTB) derived from `hfx-tools/example/HEGL_AFA.csv`,
renormalised, gzip CSV with `Haplo,Count,Freq`. Folder: `release-test/`.

## Contributor path

| # | Step | Command | Result | Finding |
|---|---|---|---|---|
| C1 | Prepare release folder (drop `Count`, QC, README, dictionary, checksums) | `hfx-prepare-release prepare.json source -o release --work-dir work` | OK. 9 files, 0 errors, 1 warning (one zero frequency) | **F1, F2** |
| C2 | Zenodo dry run | `hfx-zenodo plan zenodo-release.json --target sandbox --files-dir release` | OK. Fingerprint printed, nothing sent | none |
| C3 | Draft + upload + verify + review | `hfx-zenodo run zenodo-release.json --target sandbox --files-dir release` | OK 2026-12-15. Draft 661093, reserved DOI 10.5281/zenodo.661093, 9 files uploaded and checksums match. Fingerprint `f9a83bae…17e4` | Token created in the browser (scopes `deposit:write`, `deposit:actions`); Zenodo shows it once, and the browser-automation page snapshot captured it (**F10**) |
| C4 | Publish (sandbox) | `hfx-zenodo publish ... --approve f9a83bae…17e4` | OK 2026-12-15, approved by Jason Brelsford. Record public at https://sandbox.zenodo.org/records/661093, DOI `10.5072/zenodo.661093`. Community request `f1db35df-8b68-4d48-992b-cfd90e5df14c` submitted, `complete: false` | **F11** |
| C5 | Community request / accept | `community-status`, `community-accept` | | Community `sip-sandbox` (Martin is owner); Martin must accept |
| C6 | Manifest | `hfx-zenodo manifest ... -o release-manifest.json` | | |
| C7 | Lightweight HFX files + sidecar | `hfx-build-release build.json --manifest ... --qc work/qc.json -o hfx/` | | |
| C8 | Verify | `hfx-verify-release hfx/ --sidecar hfx/sidecar.json --deep` | | |
| C9 | PHYCUS pull request | (no command; manual git) | | **F6** |
| C10 | Same build with the Streamlit form | `streamlit run .../streamlit_app.py` | | |

## Data user path (tested against the real release 10.5281/zenodo.25205224, population ALANAM)

| # | Step | Command | Result | Finding |
|---|---|---|---|---|
| U1 | Verify one HFX file against Zenodo | `hfx-verify-release hfx/ --sidecar sidecar.json --deep` | ALANAM OK (size, SHA-256, MD5, record count). Other 25 reported FAIL "listed in the sidecar but not found" | **F3, F4** |
| U2 | Make a 1-locus and a 6-locus file | `hfx-reduce-loci <published.hfx> --loci A -o ...` | Failed before #28 ("Transforming a remote-data HFX is not supported"). **Works on `main` @ `0f03bcc`**: checksum verified, output identical to U2b | **F5** |
| U2b | Workaround: rebuild a bundled HFX locally, then reduce | gunzip data + `metadata.json` (frequencyLocation removed) at folder top level → `hfx-build local -n X` → `hfx-reduce-loci` | OK. A: 73 rows; A-C-B-DRB1-DQB1-DPB1: 18,166 rows; both sum 1.0000000174 (same as source) | **F7** |

## Findings

- **F1. `hfx-prepare-release` config is undocumented.** `docs/release-formats.md` says it has no
  schema; no doc or example shows the keys (`source_glob`, `drop_columns`, `populations_csv`, `qc`,
  `document.{title,summary,sections,columns,haplotype_format,allele_notes,facts}`). The config used for
  the NMDP release is not stored in `phycus/releases/`. I worked it out from `prepare.py`.
  → Add `examples/prepare.example.json`, a schema, and store each release's prepare config.
- **F2. `qc.expected_fields` is ambiguous.** It is the number of fields in an allele name
  (`A*01:01` = 2), not the number of loci. Setting it to the locus count gives one warning per locus.
  → Rename or document it.
- **F3. `hfx-verify-release` cannot check a subset.** A data user who downloads one HFX file gets
  25 FAIL lines and exit 1 while their file is OK. → Correction 2026-12-15: `hfx-verify-release --only <name>.hfx ...` already exists on hfx-tools
  `main` and does this when you name the files. A convenience flag `--only-present` (check whatever
  is in the folder) is on branch `jbrelsf2-nmdp/hfx-tools:fix/verify-release-subset`, not merged.
- **F4. TLS on networks with inspection proxies.** On the NMDP network (Cisco Umbrella) every download
  failed with `CERTIFICATE_VERIFY_FAILED`, because Python does not use the macOS keychain. Fix:
  export the keychain roots to a PEM and set `SSL_CERT_FILE`. → Troubleshooting note in the user guide.
- **F5. The published files cannot be reduced directly.** Martin told the researcher that
  `hfx-reduce-loci` would make 1-locus and 6-locus files; it refuses remote-data HFX, which is what
  PHYCUS publishes. → Let `hfx-reduce-loci` stream remote data (it already has a verified fetch and
  cache), or document the workaround.
  **Fixed:** societyforimmunepolymorphism/hfx-tools#28, merged by Martin Maiers 2026-12-15 as
  `0f03bcc` (no review comments; CI green). Re-tested on `main`: ALANAM output unchanged. Reduces the published file directly, verifies the
  checksum, streams the input. ALANAM output byte-identical to the workaround; CAU 5.3M rows in 73 s.
- **F8. `hfxID` is copied unchanged into reduced files.** A 6-locus derivative carries the 9-locus
  identifier. Raised in #28.
- **F9. DRB3/4/5 cannot be selected.** `outputResolution` declares DRB3, DRB4, DRB5; the data hold
  one position whose locus varies per haplotype (or `DRBX*NNNN`). Raised in #28.
- **F6. No documented way to open the PHYCUS pull request.** Which files go where (`submission/`,
  `catalog/sidecars/`, `releases/<id>/`), branch naming, and what CI checks. → `SUBMITTING.md`.
- **F7. `hfx-build` README does not match the code.** The README says `metadata/` and `data/`
  subfolders; the code reads one `*.json` and one `*.csv`/`*.parquet` at the folder's top level, and
  ignores `.gz`. A `frequencyLocation` already set to a URL is kept, so the build silently produces a
  remote HFX. → Fix README or code.
- **F10. Token pages and browser automation.** Zenodo displays a new token once, in the page. When
  the token is created through browser automation, the automatic page snapshot writes it to disk
  (`.playwright-mcp/page-*.yml`). It was moved straight into the macOS keychain and the snapshot
  deleted. → In the guide, have people create the token by hand and store it with
  `security add-generic-password -s ZENODO_SANDBOX_TOKEN -a "$USER" -w`.
- **F11. Sandbox DOI prefix.** `draft` reports the reserved DOI as `10.5281/zenodo.661093`, but the
  sandbox mints `10.5072/zenodo.661093` (DataCite's test prefix) on publish. The tool notices and
  prints a note. Harmless, but the reserved DOI shown at draft time should not be copied anywhere
  for a sandbox run. → Show the sandbox prefix at draft time, or say it may change.
