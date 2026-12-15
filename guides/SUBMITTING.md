# Submitting haplotype frequency data to PHYCUS

DRAFT. Written on 2026-12-15 from a process test that is still running. Each step below says
whether it has been run end to end on the Zenodo sandbox (see [Test status](#test-status)).
Steps marked **not yet tested** are written from the tool documentation and from the real NMDP
release, and may change.

This guide is for a researcher, or an AI agent working for one, who wants to publish haplotype
frequency data so that it has a citable DOI, is checked, and is listed in the PHYCUS catalog.
To download and use published data instead, read [USING.md](USING.md).

## What happens, in one paragraph

You publish your original frequency files on Zenodo, which gives them a DOI and keeps them
permanently. You then build one small HFX file per data file. An HFX file describes the data (loci,
method, population, license) and points to the file on Zenodo. It does not contain the
frequencies. You open a pull request to the PHYCUS repository with the HFX files and a catalog
sidecar. After a curator reviews it and a person merges it, the data appear in the catalog.
PHYCUS never stores or downloads frequency data when it builds the site.

## Who does what

| Role | Does |
|---|---|
| **Contributor** | Owns the data and the Zenodo account. Prepares the release, publishes it, opens the pull request. |
| **Human approver** | The contributor, or someone with authority over the data. Approves publication by hand (step 5). An agent must never do this alone. |
| **Curator** | Accepts the record into the Zenodo community (step 6) and reviews the pull request (step 11). |
| **Maintainer** | Merges the pull request. |

If an AI agent runs the commands, the human approver still decides at step 5 and step 11. The
tools enforce step 5: `publish` fails without the fingerprint of exactly what was reviewed.

## Test status

The process test log is `PROCESS-TEST-LOG.md`. Test data are two synthetic populations (TSTA,
TSTB) on the Zenodo **sandbox**. Nothing was published on production Zenodo for the test.

| Test | Step in this guide | Status |
|---|---|---|
| C1 | 2. Prepare the release folder | **Tested** (2026-12-14). 9 files, 0 errors, 1 warning. |
| C2 | 3. `zenodo plan` | **Tested.** |
| C3 | 4. `zenodo run` (draft, upload, verify, review) | **Tested** (2026-12-15). 9 files uploaded, checksums match. |
| C4 | 5. `zenodo publish` | **Tested** (2026-12-15), approved by a person. Record public on the sandbox with a community request pending. |
| C5 | 6. Community acceptance | **Not yet tested.** Waiting for the community owner to accept. |
| C6 | 7. Manifest | **Not yet tested** in the process test (depends on C5). |
| C7 | 8. Build HFX files and sidecar | **Not yet tested** in the process test. |
| C8 | 9. Verify | **Not yet tested** in the process test. |
| C9 | 10. Pull request | **Not yet tested.** The file layout below is taken from the real NMDP release. |
| C10 | Streamlit form (alternative to step 8) | **Not yet tested.** Not described here. |

Steps 7 to 9 were used for the real NMDP US release (Zenodo record 10.5281/zenodo.25205224, 26
populations), whose inputs are in `releases/nmdp-us-hla-untrimmed-v1.0.0/`. That release is
evidence that the commands work on real data. It is not the same as a clean run by a new
contributor following only this guide.

## Sandbox first, production second

Zenodo has two separate sites: https://sandbox.zenodo.org (practice) and https://zenodo.org
(real). They have separate accounts, tokens, and communities. Do the whole of steps 2 to 9 on the
sandbox with your real files, and read what you would be publishing. Then repeat steps 3 to 9 on
production with `--target production`. The tool has no default target, so you cannot publish to
production by accident.

Records on the sandbox are not permanent and their DOIs are not real. Do not cite them.

## 1. What you need

| Need | Detail |
|---|---|
| Zenodo accounts | One on https://sandbox.zenodo.org and one on https://zenodo.org. |
| A token on each | Account > Applications > Personal access tokens. Scopes: `deposit:write` and `deposit:actions`. A sandbox token does not work on production. |
| GitHub account | To fork the PHYCUS repository and open a pull request. |
| Python 3.10 or later | For the tools. |
| Your data files | Gzip or plain CSV, one file per population, with a haplotype column and a frequency column. |
| A populations table | CSV with the columns `population_code, population_name, broad_population_code, population_level, cohort_size, country`. |
| A license | You choose it, according to your rights and your institution's policy. The tools never choose or change it. |

### Install the tools

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install "hfx-tools @ git+https://github.com/societyforimmunepolymorphism/hfx-tools"
hfx-zenodo --help
```

Use hfx-tools from `main`. Older versions lack features this guide uses (for example
`hfx-verify-release --only`).

### Keep the token out of files

Never put a token in a file, a repository, a URL or a command line argument. `hfx-zenodo` reads it
from an environment variable: `ZENODO_SANDBOX_TOKEN` for `--target sandbox`, `ZENODO_TOKEN` for
`--target production`.

Create the token yourself in the Zenodo web page. Zenodo shows it once. Do not create it with a
browser-automation tool: those tools save page snapshots to disk, and in the process test the
snapshot contained the token (finding F10).

On macOS, store it in the Keychain, then load it for one command at a time:

```bash
security add-generic-password -s ZENODO_SANDBOX_TOKEN -a "$USER" -w      # prompts for the token

ZENODO_SANDBOX_TOKEN="$(security find-generic-password -s ZENODO_SANDBOX_TOKEN -a "$USER" -w)" \
  hfx-zenodo run release.json --target sandbox --files-dir release/
```

Use the same pattern with `ZENODO_TOKEN` for production. On Linux use `secret-tool` or your
password manager's command line. Avoid `export ZENODO_TOKEN=...` in a shell you keep open, and
never in a shell startup file.

An AI agent should not read the Keychain itself. The person runs the commands that need a token,
or gives the agent a shell that already has the variable set for that command.

### Optional: submit to the SIP community

To have your record listed in the Society for Immune Polymorphism community, put its slug in your
release file: `sip` on production, `sip-sandbox` on the sandbox. You use your own account.
Nobody needs access to anyone else's account.

## 2. Prepare the release folder

**Who:** contributor. **Contacts the network:** no. **Tested:** yes (C1).

This step copies your data files into a release folder, optionally removes columns, runs quality
checks, and writes the documents that travel with the data (README, data dictionary, inventory,
QC summary, provenance, checksums). Your source files are only read.

**Inputs**

- A folder of source files, for example `source/AAFA.freqs.gz`.
- `populations.csv` (see step 1).
- `prepare.json`, the preparation config. Start from the example below.

```json
{
  "release_id": "my-release-v1.0.0",
  "source_glob": "*.freqs.gz",
  "drop_columns": ["Count"],
  "populations_csv": "populations.csv",
  "qc": {
    "columns": {"haplotype": "Haplo", "frequency": "Freq"},
    "population_from_filename": "^(?P<population>[A-Za-z0-9]+)\\.freqs\\.gz$",
    "loci": ["A", "C", "B", "DRB1", "DQB1"],
    "expected_fields": 2,
    "separator": "~"
  },
  "document": {
    "title": "Short title of the dataset",
    "summary": "Two or three sentences: what the data are and how they were produced.",
    "sections": [
      {"heading": "Purpose", "text": "Why the data were released."}
    ],
    "columns": {"Haplo": "Haplotype, loci separated by ~", "Freq": "Estimated haplotype frequency"},
    "haplotype_format": "A~C~B~DRB1~DQB1, IPD-IMGT/HLA allele names.",
    "allele_notes": ["Optional notes, one per line, about how alleles are written."],
    "facts": {"Status": "final"}
  }
}
```

Keys:

| Key | Meaning |
|---|---|
| `release_id` | Name of the release. Used in reports. |
| `source_glob` | Which files in the source folder to publish. |
| `drop_columns` | Columns to remove (for example a count column you do not want to release). Optional. Remaining values, row order and line endings are copied exactly. Each new file is read back and compared row by row with its source. |
| `populations_csv` | Path to the populations table, relative to the config file. |
| `qc.columns` | Names of the haplotype and frequency columns in the file. |
| `qc.population_from_filename` | Regular expression with a named group `population`. It must match the population codes in `populations.csv`. |
| `qc.loci` | The loci in order, one per haplotype position. A locus can be a list of alternatives, for example `["DRB3", "DRB4", "DRB5"]`, when one position holds different loci. |
| `qc.separator` | The character between loci in a haplotype. |
| `qc.expected_fields` | **The number of fields in one allele name, not the number of loci.** `A*01:01` has 2 fields, so use 2. If you set it to the number of loci you get one warning per locus (finding F2). |
| `document.*` | Text for the README and data dictionary. Computed tables (files, counts, checksums) are added automatically. |

**Command**

```bash
hfx-prepare-release prepare.json source/ -o release/ --work-dir work/
```

`-o` is the release folder that will be published. `--work-dir` receives the full QC reports,
which are not published. Both must differ from the source folder.

**Outputs**

- `release/`: your data files, `README.md`, `data-dictionary.md`, `inventory.csv`,
  `inventory.json`, `qc-summary.csv`, `provenance.csv`, `SHA256SUMS`.
- `work/`: `qc.json` (needed in step 8), `qc-report.md`, `prepare-summary.json`.

**Check that it worked**

- The command ends with a summary of files, errors and warnings. Errors must be 0.
- Read `work/qc-report.md`. Warnings are findings to understand, not always problems. In the test,
  the one warning was a frequency of zero.
- Open `release/README.md` and `release/data-dictionary.md`. They go on the public record, so read
  them as a stranger would.
- `cd release && shasum -a 256 -c SHA256SUMS` (use `sha256sum -c` on Linux) prints `OK` for every
  data file.

If you change the documentation text only, run the command again with `--docs-only`. It refuses
if a data file changed since the earlier run.

**Common failures**

- *No source files matched the pattern*: `source_glob` or the source path is wrong.
- *columns not found*: a name in `drop_columns` is not in the file header. Names are case sensitive.
- One warning per locus: `qc.expected_fields` is set to the number of loci. See the table above.
- *The output directories must differ from the source directory.*

The QC reports problems. It never trims, rounds, renormalises or corrects data.

## 3. Write the Zenodo release file and make a dry run

**Who:** contributor. **Contacts the network:** no. **Tested:** yes (C2).

`zenodo-release.json` holds the Zenodo metadata and lists the files to upload.

```json
{
  "release_id": "my-release-v1.0.0",
  "community": "sip-sandbox",
  "metadata": {
    "title": "Haplotype frequencies for ...",
    "description": "<p>What the data are, how they were produced, and what they must not be used for.</p>",
    "version": "1.0.0",
    "license": "cc-by-4.0",
    "creators": [
      {"name": "Family, Given", "affiliation": "Institution", "orcid": "0000-0000-0000-0000"}
    ],
    "keywords": ["HLA", "haplotype frequency", "HFX"]
  },
  "files": [
    "AAFA.freqs.gz",
    "README.md", "data-dictionary.md", "inventory.csv", "inventory.json",
    "qc-summary.csv", "provenance.csv", "SHA256SUMS"
  ]
}
```

- Leave out `community` to publish without one.
- `files` are names relative to `--files-dir` (the `release/` folder). List every data file and
  every document.
- Choose `license` yourself. Use the identifier for the license you hold the rights to give.
- `orcid` is checked, including the check digit. Related works (paper, other records) go in `related_identifiers` and use DataCite
  relation names; see `docs/zenodo-publishing.md` and `docs/release-formats.md` in hfx-tools.
- Misspelled keys are rejected, not ignored.

**Command**

```bash
hfx-zenodo plan zenodo-release.json --target sandbox --files-dir release/
```

**Output:** a validation result and a **fingerprint**: a hash of the target, the metadata, the
community and the SHA-256 of every file. Nothing is sent to Zenodo.

**Check that it worked:** the command exits 0 and prints the fingerprint. Fix every reported issue
before continuing.

**Common failures**

- A schema error such as `metadata: 'title' is a required property`.
- A listed file is missing from `--files-dir`.
- A path starting with `/` or containing `..` (paths must be relative).

## 4. Create the draft, upload, verify and review

**Who:** contributor, with the token available for this command. **Contacts the network:** yes.
**Uploads data:** yes. **Tested:** yes (C3). This step never publishes.

```bash
ZENODO_SANDBOX_TOKEN="$(security find-generic-password -s ZENODO_SANDBOX_TOKEN -a "$USER" -w)" \
  hfx-zenodo run zenodo-release.json --target sandbox --files-dir release/
```

`run` does four things in order: `draft` (creates a private draft, reserves a DOI), `upload`
(uploads the files), `verify` (compares Zenodo's checksums with your local files), and `review`
(prints a summary and the fingerprint). You can run them one at a time instead.

**Outputs**

- A private draft on Zenodo. Nobody else can see it.
- `.hfx-zenodo/<release>.sandbox.json` next to the config (or in `--state-dir`): deposit id, DOI
  and file checksums. It holds no secrets. **Keep it.** An interrupted run resumes from it and
  never creates a second deposit.
- The review summary and the fingerprint.

**Check that it worked**

- `verify` reports every file as matching.
- Open the draft in your Zenodo account and read it. Title, creators, license, description and
  files should be what you intend.

**Common failures**

- `CERTIFICATE_VERIFY_FAILED`, or a TLS error: your network inspects HTTPS traffic (common on
  corporate networks) and Python does not use the system certificates. On macOS:

  ```bash
  (security find-certificate -a -p /System/Library/Keychains/SystemRootCertificates.keychain
   security find-certificate -a -p /Library/Keychains/System.keychain) > ca-bundle.pem
  export SSL_CERT_FILE=$PWD/ca-bundle.pem
  ```

  Set this for the commands that contact Zenodo. Do not turn off certificate checking.
- `401` or `403`: the token is for the other site (sandbox and production tokens are separate), is
  missing a scope (`deposit:write` and `deposit:actions` are both needed), or has expired.
- `draft` refuses to create a deposit with the same title: the state file was lost. Run
  `hfx-zenodo draft ... --adopt <deposit id>` to continue with the existing draft.
- *Reserved DOI shows `10.5281/...` on the sandbox.* The sandbox mints `10.5072/...` (DataCite's
  test prefix) when you publish. Do not copy the reserved DOI anywhere for a sandbox run (finding
  F11).
- A network failure while uploading: run the same command again. Reads and uploads are retried and
  safe to repeat. Requests that create or publish are never retried, so a failure cannot publish
  twice.

## 5. A person approves the fingerprint, then publish

**Who:** the human approver. **Contacts the network:** yes. **Tested:** yes (C4).

**Publishing is public and cannot be undone.** Through the deposit API, the record becomes public
and the DOI is minted at once, even if you named a community that has not yet accepted it. The
Zenodo web form behaves differently; the API does not.

Before approving, the person confirms:

1. The draft in Zenodo is what they intend to publish: files, metadata, license.
2. The files do not contain anything that must not be public (personal data, other people's data,
   data you have no rights to release).
3. The fingerprint they approve is the one printed by `review` for this draft.

```bash
ZENODO_SANDBOX_TOKEN="$(security find-generic-password -s ZENODO_SANDBOX_TOKEN -a "$USER" -w)" \
  hfx-zenodo publish zenodo-release.json --target sandbox --files-dir release/ \
  --approve <fingerprint>
```

If any file or metadata changed since `review`, the fingerprint no longer matches and `publish`
refuses. Run `plan` or `review` again and approve the new fingerprint. An agent must not copy a
fingerprint into this command unless the human approver gave it.

**Check that it worked**

- The command prints the record URL and DOI. On the sandbox the DOI starts with `10.5072/`, on
  production with `10.5281/`.
- Open the record URL and read it.
- Running `publish` again on a published record does nothing.

**After a mistake:** published files cannot be changed. Publish a new version with
`hfx-zenodo new-version`, which starts a draft of the next version (new `version` in the release
file, changed files). Each version has its own record id and DOI.

## 6. Community acceptance

**Who:** a curator of the Zenodo community. **Tested:** not yet (C5). In the test, a request was
submitted to `sip-sandbox` and is waiting for the community owner.

If you named a community, Zenodo creates a request for the community's curators. Check it:

```bash
hfx-zenodo community-status zenodo-release.json --target sandbox --files-dir release/
```

- `complete: false`: the community has not accepted yet. Wait. Nothing later in this guide works
  before then.
- `complete: true`: accepted. Go on to step 7.

A curator accepts in the community's *Requests* page on Zenodo, or with the tool:

```bash
hfx-zenodo community-accept zenodo-release.json --target sandbox --files-dir release/ \
  --approve-accept <request id>
```

`community-status` prints the request id. If the API refuses `community-accept` (for example the
account is not a curator), accept in the web page instead. The curator makes this decision
separately from the contributor's publication approval.

## 7. Write the release manifest

**Who:** contributor. **Contacts the network:** yes. **Tested:** not yet in the process test (C6).

```bash
ZENODO_SANDBOX_TOKEN="$(security find-generic-password -s ZENODO_SANDBOX_TOKEN -a "$USER" -w)" \
  hfx-zenodo manifest zenodo-release.json --target sandbox --files-dir release/ \
  -o release-manifest.json
```

**Output:** `release-manifest.json`, written from what Zenodo actually reports for the published
record: record id, DOI, concept DOI, and the URL, size and checksums of each file.

**Check that it worked:** the exit status is 0. Exit status **2** means the release is not
complete (the community has not accepted it); go back to step 6. Look at the file URLs: they have
the form `https://<host>/api/records/<record id>/files/<name>/content`. They contain the record id
of this version, never "latest".

## 8. Build the lightweight HFX files and the sidecar

**Who:** contributor. **Contacts the network:** no. **Tested:** not yet in the process test (C7);
used for the real NMDP release.

An HFX file (about 2 KB) holds `metadata.json` and `MANIFEST.json`. It describes one data file and
points to its Zenodo URL. The **sidecar** (`sidecar.json`) holds what the HFX schema cannot: the
data DOI, the file checksums, counts and QC figures, keyed by each file's `hfxID`.

**Inputs**

- `release-manifest.json` (step 7).
- `work/qc.json` (step 2).
- `populations.csv`.
- `build.json`. Start from `releases/nmdp-us-hla-untrimmed-v1.0.0/build.json`:

| Key | Meaning |
|---|---|
| `producer`, `release` | Short lowercase names. They become part of the file name and the identifier. |
| `name_pattern` | File name without `.hfx`. Only letters, digits, `.`, `_`, `-`. Must be unique. |
| `hfx_id_pattern` | The `hfxID`. A URI that does not depend on where the data are hosted, for example `urn:hfx:{producer}:{release}:{population}:{loci}`. |
| `loci_label` | The loci in the name, in file order, joined by `-`. |
| `file_pattern` | Regular expression that maps a data file name to its population. |
| `populations_csv` | The populations table. |
| `fixed` | Copied into every HFX file: `outputResolution`, `hfeMethod`, `nomenclatureUsed`, `producer` (including `publication.doi` for the scientific paper), `license`, `frequencyFileHeader`. |
| `cohort` | Species, country, data source and a description. `description` and `broad_description` may use `{code}`, `{name}`, `{level}`, `{broad_code}`, `{broad_name}`. |
| `sidecar.trimmed` | `true` or `false` if you know whether the frequency distribution was trimmed, `null` if you do not. |

Three identifiers stay separate. `metadata.hfxID` identifies the HFX submission. The data DOI is
only in the sidecar. `producer.publication.doi` is the scientific paper only and never holds the
data DOI.

The license in `fixed.license` must match the license you gave the Zenodo record. PHYCUS reports a
mismatch as a warning.

**Command**

```bash
hfx-build-release build.json --manifest release-manifest.json --qc work/qc.json -o hfx/
```

**Output:** `hfx/` with one `.hfx` file per data file and `hfx/sidecar.json`.

**Check that it worked**

- It exits 0 and lists one file per population.
- The build refuses to run unless the release is complete, every file's QC checksum equals the
  checksum Zenodo published, and every file has a verified download URL. A refusal here means
  something earlier is wrong; it is not a tool bug.
- `hfx-inspect hfx/<name>.hfx` prints the description, including the `frequencyLocation` URL.

## 9. Verify the HFX files against Zenodo

**Who:** contributor, and again by the curator. **Contacts the network:** yes (downloads every data
file). **Tested:** not yet in the process test (C8).

```bash
hfx-verify-release hfx/ --sidecar hfx/sidecar.json --deep --cache-dir cache/
```

For each file it checks that the archive contains only `metadata.json` and `MANIFEST.json`, that
the document passes the HFX schema, that `frequencyLocation` is an `https` URL matching the
manifest, that `hfxID` is a unique URI present in the sidecar, and that the downloaded data file's
size, SHA-256 and MD5 equal the stored values. `--deep` also parses each file and compares its
record count with the sidecar.

**Check that it worked:** every file prints `OK` and the exit status is 0.

**Common failures**

- TLS errors: see the `SSL_CERT_FILE` note in step 4.
- `listed in the sidecar but not found`: you are checking a subset. Use `--only <name>.hfx ...`.
- A checksum mismatch: the data file on Zenodo differs from the one the HFX was built from. Do
  not open a pull request. Find out why; if a published file was wrong, publish a new version.

Large releases download a lot. Use `--cache-dir` so a second run does not download again.

## 10. Open the PHYCUS pull request

**Who:** contributor. **Tested:** not yet (C9). There is no command for this step; it is ordinary
git. The layout below follows the NMDP release.

Open the pull request only after step 9 passes **against production Zenodo**. A pull request that
refers to sandbox URLs or DOIs must not be merged.

1. Fork https://github.com/societyforimmunepolymorphism/phycus and clone your fork.
2. Create a branch named for the release, for example `release/my-release-v1.0.0`. Do not work on
   `main`.
3. Add these files:

| Where in the PHYCUS repository | What | Source |
|---|---|---|
| `submission/` | One `.hfx` file per population | `hfx/*.hfx` from step 8 |
| `catalog/sidecars/<producer>-<release>.json` | The catalog sidecar | `hfx/sidecar.json`, renamed. For example `nmdp-us-hla-untrimmed-v1.0.0.json`. |
| `releases/<producer>-<release>/README.md` | How the files were made: Zenodo record, DOI, commands used | Write it, based on the NMDP example |
| `releases/<producer>-<release>/build.json` | Input to step 8 | Your `build.json` |
| `releases/<producer>-<release>/populations.csv` | Input to step 8 | Your populations table |
| `releases/<producer>-<release>/release-manifest.json` | Output of step 7 | As written |
| `releases/<producer>-<release>/prepare.json` | Input to step 2 | Your preparation config |
| `releases/<producer>-<release>/DECISIONS.md` | Why: license, what was removed, what was not changed | Optional, recommended |

   Do not commit frequency data, tokens, or `.hfx-zenodo/` state that contains anything you
   consider private. The state file holds only ids and checksums; the NMDP release keeps it under
   `releases/<id>/zenodo-state/`, so the next version can resume correctly.

4. Check that the site builds with your files:

   ```bash
   pip install "jinja2>=3,<4"
   python -m phycus.cli --submission-dir submission --output-dir /tmp/phycus-site
   ```

   Open `/tmp/phycus-site/index.html` and `catalog.json`. Your datasets should show the right
   population, cohort size, license and DOI, and `warnings` in `catalog.json` should not mention
   your release.
5. Commit, push the branch to your fork, and open a pull request against `main` of the PHYCUS
   repository.
6. In the description give the Zenodo record URL and DOI, the license, the number of populations,
   and the output of `hfx-verify-release`.

**What CI does:** the workflow "Build and deploy catalog" builds the site on every pull request
and uploads it as an artifact for preview. It never downloads frequency data, so it does not
re-check the Zenodo files; that is why step 9 matters. A green build means the HFX files parse and
pass the schema, not that the data are correct.

**Common failures**

- The site build fails on an HFX file: the file does not pass the HFX schema. Run
  `hfx-verify-release` and read the message.
- A `warnings` entry in `catalog.json`: the license in the HFX file differs from the sidecar, or a
  sidecar entry has no HFX file in `submission/`. Fix before review.
- Datasets appear under `other`: the sidecar has no entry for the file's `hfxID`.

## 11. Curator review and human merge

**Who:** a curator reviews. A person with merge rights merges. **Tested:** not yet.

The curator checks:

- The Zenodo record is public on production, accepted into the community, and its DOI is the one in
  the sidecar.
- The license is stated, is the one the contributor chose, and matches the HFX files.
- `hfx-verify-release` passes (the curator runs it too).
- The `releases/<id>/` folder explains how the files were made, and no secrets or data files are
  included.
- The preview build looks right.

A person merges. Nobody, and no agent, merges automatically. After the merge the Pages workflow
deploys the catalog, and the data appear on the PHYCUS site.

## Quick reference

| Step | Command | Network | Tested |
|---|---|---|---|
| 2 | `hfx-prepare-release prepare.json source/ -o release/ --work-dir work/` | no | yes (C1) |
| 3 | `hfx-zenodo plan zenodo-release.json --target sandbox --files-dir release/` | no | yes (C2) |
| 4 | `hfx-zenodo run ...` | yes | yes (C3) |
| 5 | `hfx-zenodo publish ... --approve <fingerprint>` | yes | yes (C4) |
| 6 | `hfx-zenodo community-status ...` / `community-accept ... --approve-accept <id>` | yes | no (C5) |
| 7 | `hfx-zenodo manifest ... -o release-manifest.json` | yes | no (C6) |
| 8 | `hfx-build-release build.json --manifest release-manifest.json --qc work/qc.json -o hfx/` | no | no (C7) |
| 9 | `hfx-verify-release hfx/ --sidecar hfx/sidecar.json --deep --cache-dir cache/` | yes | no (C8) |
| 10 | git branch, add files, pull request | | no (C9) |
| 11 | curator review, human merge | | no |

## Rules for an AI agent running this guide

- Do the sandbox first. Use `--target sandbox` until a person says to use production.
- Never read, print, log or store a token. Never pass one on a command line.
- Never run `publish` or `community-accept` without an approval from the human approver or curator
  naming the fingerprint or request id.
- Never merge, approve or enable auto-merge on the pull request.
- If a command fails, stop and report the message. Do not work around it (for example by turning
  off TLS verification or by deleting state files).
- If a step in this guide is marked not yet tested, say so in your report.

## Known gaps

- The preparation config (`hfx-prepare-release`) and the build config (`hfx-build-release`) have no
  JSON Schema yet, so a wrong key may not be reported clearly. The keys are listed above.
- The Streamlit form (C10) is not covered.
- `hfx-reduce-loci` and licenses: a data user making a reduced file from a NoDerivatives release
  is making a modified version. See [USING.md](USING.md).
- The SIP licensing policy is a draft. No catalog-wide license is declared; your license applies.
