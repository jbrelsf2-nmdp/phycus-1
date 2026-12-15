# PHYCUS site copy

Audience: contributors, potential funders, scientists and researchers. Plain, precise, no hype,
no invented facts or numbers. Every factual claim is listed in section 7 with its source.
Items marked **[UNVERIFIED]** could not be confirmed from the sources read and need an answer from
the maintainers before use. Where copy contains a number, it comes from the live
`catalog.json` or the sidecar and should be filled from `catalog.*` in the template, not typed.

Sources read: `phycus/templates/index.html`; `intro_html` in `site-demos/make_designs.py`;
`releases/nmdp-us-hla-untrimmed-v1.0.0/DECISIONS.md` and `README.md`; `catalog/README.md`;
`catalog/sidecars/nmdp-us-hla-untrimmed-v1.0.0.json`; PHYCUS `README.md`; live
`catalog.json`; HFX spec README (`societyforimmunepolymorphism/hfx`); hfx-tools `README.md` and
`docs/` (licensing, release-hfx, zenodo-publishing, release-formats); `PROCESS-TEST-LOG.md`.

Placeholders: `{n_datasets}`, `{n_collections}` etc. are template values.

---

## 1. Tagline options

Pick one; each is a statement of what the site does.

1. **Haplotype frequency datasets you can find, check and cite.**
2. **A community catalog of HFX haplotype frequency data.**
3. **Where published haplotype frequencies are indexed, with their licenses and DOIs.**

Recommendation: option 1 for the header (short, names the three things a researcher does).
Option 2 is the safest literal description. Option 3 is the most precise but long.

Current header line, for reference: "Public Haplotype Frequency Curation Service: a catalog of HFX
haplotype frequency datasets." Keep it as the expanded name under the tagline.

---

## 2. Mission paragraph options (60 words or fewer)

**A (neutral, shortest) - 41 words**
PHYCUS indexes haplotype frequency datasets described in the HFX format. The data stay on Zenodo,
each with its own DOI, checksum and license. PHYCUS lists them in one searchable place so that
researchers can find them and contributors can add theirs.

**B (researcher-first) - 50 words**
Haplotype frequencies are published in many forms, and it is hard to tell which can be reused.
PHYCUS lists datasets in one standard format, HFX. For each one it shows the population, loci,
license, checksum and citation. The frequency files remain at their archive, and you download them
from there.

**C (community-first) - 52 words**
PHYCUS is a community-run catalog of haplotype frequency data. Contributors archive their
frequencies on Zenodo and describe them in HFX. A curator reviews each submission before it is
listed. The catalog records what each dataset is, who holds the rights and how to cite it, and it
does not change the data.

Check before use: B's first sentence is a general statement about the field, not taken from a
source. It is a framing claim; keep only if the maintainers agree. "A curator reviews each
submission" in C is **partly verified** (see claim F12).

---

## 3. Pathway cards

Three cards, order: researchers, contributors, funders and partners. Each has a heading, body,
primary button and optional secondary button. Variant 1 is concise; variant 2 is fuller.

### 3.1 For researchers

**Variant 1**
- Heading: For researchers
- Body: Search by population, locus or license. Each dataset page gives the cohort size, the number
  of haplotypes, the license, a ready-made citation and the SHA-256 checksum of the data file.
- Buttons: **Browse datasets** (`#datasets`) / Download tools and guide
  (hfx-tools README)

**Variant 2**
- Heading: Find and use frequency data
- Body: Every entry states where the data are held, under which license, and how to cite them.
  Download the frequency file from its archive and compare it with the published SHA-256 checksum.
  To work with fewer loci, `hfx-reduce-loci` writes a smaller file from a published one. Check the
  license first: some datasets do not allow shared adaptations.
- Buttons: **Browse datasets** / How to verify a download

Notes: "complete untrimmed" is true only for the NMDP release, so it is not used in generic copy.
The `hfx-reduce-loci` sentence is supported by the process-test log (F5, fixed in hfx-tools#28);
the licence caveat comes from `docs/licensing.md` and the NoDerivatives term.

### 3.2 For contributors

**Variant 1**
- Heading: For contributors
- Body (numbered): 1. Archive your frequency files on Zenodo. 2. Describe them in HFX. 3. Open a
  pull request that adds the small HFX file to PHYCUS. 4. A curator reviews it.
- Buttons: **How to contribute** (hfx-tools `docs/zenodo-publishing.md`) / Practice on the Zenodo
  sandbox

**Variant 2**
- Heading: Add your dataset
- Body: You keep your data and your Zenodo account. PHYCUS stores only a small HFX file that
  points to your files and records their checksums. You choose the license. The tools do not choose
  one for you. Rehearse the full process on the Zenodo sandbox before publishing, because publishing
  on Zenodo through the API is immediate and cannot be undone.
- Buttons: **How to contribute** / Tools on GitHub

Notes: "You keep your data and your Zenodo account" is from `zenodo-publishing.md` ("Contributors
use their own Zenodo accounts" in DECISIONS D3). The "pull request" step is how this release was
submitted (DECISIONS D10), but the process test found no written guide (finding F6), so the card
link should point to a `SUBMITTING.md` once it exists (a separate branch is writing one).
**[UNVERIFIED]** whether every contributor must open a pull request, or a form exists.

### 3.3 For funders and partners

**Variant 1**
- Heading: For funders and partners
- Body: PHYCUS makes frequency datasets citable, checkable and comparable in one format. The code
  is open (Apache 2.0) and the catalog is built from public files, so other organisations can run
  their own copy.
- Buttons: **About PHYCUS** (`about.html`) / Source code

**Variant 2**
- Heading: Support open frequency data
- Body: The catalog lists each dataset with its DOI, license, checksum and quality summary, so
  readers can judge a dataset before using it. The software is Apache 2.0 licensed. Any registry,
  region or institution can run its own instance from the same code and publish its own datasets.
  To discuss support or a partnership, contact the Society for Immune Polymorphism.
- Buttons: **About PHYCUS** / Contact **[UNVERIFIED: no contact address found in any source read]**

Notes: copy deliberately does not say who benefits (for example "transplant donor matching"), which
the draft `intro_html` states and no source read supports. See claim F18. Do not add funding
figures, user counts or outcomes: none exist in the sources.

---

## 4. Section headings and microcopy

### Page structure
| Place | Text |
|---|---|
| Page title | PHYCUS: catalog of HFX haplotype frequency datasets |
| Header nav | Datasets / Contribute / About / Source code / catalog.json |
| Collections heading | Collections |
| Collections lead | A collection is one release from one source, with one DOI. |
| Datasets heading | Datasets |
| Datasets lead | One row per population. Select Details for license, citation and downloads. |
| Pathways heading | Choose your path (or no heading; the cards are labelled) |
| Footer | Generated {now} from the HFX files and catalog sidecars in phycus. Machine-readable: catalog.json. |

### Search and filters
| Element | Text |
|---|---|
| Search label | Search |
| Search placeholder | Population, locus, DOI or file name |
| Collection filter label / all | Collection / All collections |
| Level filter label | Population level |
| Level options | All / Detailed population / Broad group |
| Level help (tooltip) | A broad group contains several detailed populations, so their cohorts overlap and are not added together. |
| License filter label / all | License / All licenses |
| License option for none | No license declared |
| Result count | Showing {n} of {total} datasets |
| Clear filters button | Clear filters |

### Empty states
| Case | Text |
|---|---|
| No search match | No datasets match. Clear a filter or search for a population code such as CAU, a locus such as DRB1, or a DOI. |
| No datasets at all | No HFX submissions found. See "Contribute" to add one. |
| No citation | No data DOI is recorded for this submission, so no data citation is available. |
| No frequency URL | No public frequency data URL is recorded. |
| Unknown value | not stated (use for license metadata, access rights, attribution) |
| Number unknown | unknown |

### Buttons and labels
| Element | Text |
|---|---|
| Expand row | Details |
| Collapse (aria) | Hide details |
| Copy citation | Copy citation / **Copied** |
| Frequency data | Download frequency data ({size}) |
| HFX file | HFX file |
| Archive record | Zenodo record |
| Paper | Paper (DOI) |
| Checksum label | SHA-256 |
| Show collection link | Show these datasets |
| Detail headings | License and attribution / Cite / Downloads / Description |

Wording notes: "Cohort" is the number of people the estimate came from; label it "Cohort size" and
add the tooltip "People in the study group, not haplotypes". The template uses `cohort_size` and
"haplotypes" separately, which the sidecar confirms. Do not call the table "frequencies": it lists
datasets.

---

## 5. Licence copy

### 5.1 Plain-language replacement for the long notice

Current notice (from `catalog.json`, 65 words):
> Each entry carries the license its rights holder chose for the data. The catalog does not relicense
> any dataset, and a public download is not unrestricted open data. Metadata license, data license and
> access rights are recorded separately. No catalog-wide license is declared. Read the license text,
> or ask the rights holder, before reuse; this catalog gives no legal advice.

Replacement, top-of-page version (short, 44 words):

> **Check the license before you reuse a dataset.** Each dataset has its own license, set by the
> people who hold the rights. A free download is not always free to reuse. PHYCUS shows the license
> as recorded and does not change it. It is not legal advice.

Replacement, "About licenses" page version (fuller):

> **How licenses work here**
> - Every dataset keeps the license its rights holder chose. PHYCUS does not add, remove or change it.
> - There is no license for the catalog as a whole. The Society's licensing policy is a draft, and
>   contributor terms apply.
> - A dataset can have up to three separate statements: the license on the data, the license on the
>   description (metadata), and the access rights. If one is missing, the page says "not stated". It
>   never assumes the data are open.
> - If a dataset says "no license declared", ask the rights holder before reuse.
> - The PHYCUS software is licensed under Apache 2.0. That license does not cover the datasets.
> - PHYCUS gives no legal advice.

Why this wording: it keeps every point of the current notice (no relicensing, public is not open,
three separate statements, no catalog license, ask the rights holder, no legal advice) and puts the
action first. The draft status of the policy is from `catalog/README.md` ("the SIP licensing policy
is a proposal") and `docs/licensing.md` ("draft, not approved").

### 5.2 Per-dataset one-line explanations

Shown beside the licence badge in each row's detail panel.

**CC BY-NC-ND 4.0**
> Free to download and share unchanged, with credit, for non-commercial use only. You may not share
> adapted versions.

Longer tooltip: "Attribution: credit the rights holder. NonCommercial: no commercial use. NoDerivatives:
you may use the data privately in your analysis, but may not publish a modified version. Read the
full license text for the exact terms."

Caution: "you may use the data privately in your analysis" is a common reading of the CC licence FAQ,
not a statement in the sources. **[UNVERIFIED]** by the project; the safer one-liner above omits it,
and the tooltip's second sentence should be dropped unless a maintainer or the CC legal code
confirms it. The existing template text ("NonCommercial: commercial use is restricted;
NoDerivatives: adapted versions may not be shared") comes from the catalog and is verified.

Note on derived files: hfx-tools warns when `reduce-loci` is run on a NoDerivatives source
(`docs/licensing.md`). Do not tell users that `reduce-loci` output may be shared.

**No license declared**
> No license is stated for this dataset, so reuse is not allowed until you ask the rights holder.

Shorter variant: "No license declared. Ask the rights holder before reuse."

Check: "reuse is not allowed until you ask" is a stricter claim than the template's current line ("Ask
the rights holder before reuse"). Use the template line unless the maintainers want the stronger one.
The generic rule (no licence means all rights reserved) is general copyright practice and is not
stated in the project sources.

---

## 6. About page draft

### About PHYCUS

**What PHYCUS is**
PHYCUS (Public Haplotype Frequency Curation Service) is a static website and catalog of haplotype
frequency datasets. Each dataset is described by a small HFX file. The frequency data themselves are
held in an archive, currently Zenodo, and PHYCUS links to them. The site is built from the HFX files
and from sidecar files that record the archive details, and it also writes a machine-readable
`catalog.json`.

**What HFX is**
HFX (Haplotype Frequency eXchange) is a JSON format for publishing haplotype frequency data. An HFX
document describes the output resolution of each locus, the estimation method, the cohort (species,
population, size, data source), the nomenclature used, the producer, the license and a unique
`hfxID`. The frequencies are either inline or in a separate file named by URL. The format is
versioned with Semantic Versioning, as HML and HAML are. The specification and JSON Schema are at
github.com/societyforimmunepolymorphism/hfx.

**What SIP is**
SIP is the Society for Immune Polymorphism, whose website describes it as a home for scientists
dedicated to understanding the genetic and functional variation of the immune system. The HFX
specification, hfx-tools and PHYCUS are in the Society's GitHub organisation. The Society also runs
a Zenodo community, `sip`, which holds the datasets listed here.

**What is in the catalog now**
Fill from the build: {n_datasets} datasets in {n_collections} collections. At the time of writing
the catalog had 27 datasets: the NMDP US HLA untrimmed nine-locus release (26 datasets, CC BY-NC-ND
4.0) and one other submission with no license declared. Source: live `catalog.json`. Update this
paragraph from the build rather than by hand.

**How data get into PHYCUS**
1. The contributor archives the original frequency files on Zenodo, with a README, data dictionary
   and checksums, and chooses a license.
2. They build one small HFX file per data file with hfx-tools. The HFX file points to the exact
   file URL for that version and records its checksums.
3. They submit the HFX file to PHYCUS together with a sidecar entry (DOI, checksums, counts, quality
   summary).
4. A curator reviews the submission and the Zenodo community request. The site is then rebuilt.

PHYCUS does not trim, round or correct data. Quality checks report problems and change nothing.
(From DECISIONS D6; true of the NMDP release. **[UNVERIFIED]** as a general policy for all
submissions: restate as "for the NMDP release" if the maintainers do not confirm.)

**Governance**
- The code and the HFX specification are open source on GitHub under the Society for Immune
  Polymorphism organisation. PHYCUS software is Apache 2.0.
- Each dataset belongs to its rights holder and keeps its own license. PHYCUS does not own or
  relicense data.
- Zenodo community `sip` curators accept records into the community. Acceptance is a separate
  decision from publishing. A release counts as complete only when the community accepts it.
- The Society's open science and licensing policy is a draft that has not been approved.
- **[UNVERIFIED]** Who forms the curation team, how curators are chosen, and the criteria for
  accepting or rejecting a submission. For the first release the maintainer, Martin Maiers, was the
  only reviewer (DECISIONS). No governance document was found. Do not publish a governance claim
  beyond the bullets above until the Society supplies one.

**How to run your own instance**
PHYCUS is a Python program that writes a static site.

```bash
git clone https://github.com/societyforimmunepolymorphism/phycus.git
cd phycus
make venv && source .venv/bin/activate && make install
uv run phycus --submission-dir submission --output-dir docs
```

Put your HFX files in `submission/` (and sidecars in `catalog/sidecars/`). The output is plain
HTML and JSON that can be served from GitHub Pages or any static host, and links are relative so
the site works under a path prefix. Datasets stay at their own archive. The build does not download
frequency data. hfx-tools provides the commands for preparing a release, publishing it on Zenodo,
building the HFX files and verifying them. Zenodo is the tested archive; hfx-tools works with
"any Zenodo-compatible server" through `--api-base`.

**Cite and credit**
Cite the dataset you used by its data DOI, using the citation on its detail panel. For the NMDP
release the associated paper is doi:10.1016/j.humimm.2026.111792. To cite PHYCUS itself:
**[UNVERIFIED]** no preferred citation for PHYCUS or HFX was found.

**Contact and support**
**[UNVERIFIED]** No contact address or issue policy beyond GitHub issues was found. Add one before
publishing.

---

## 7. Fact-check table

Status: V = verified in a source I read; P = partly verified; U = could not verify (do not publish
as written).

| # | Claim in the copy | Source | Status |
|---|---|---|---|
| F1 | PHYCUS = Public Haplotype Frequency Curation Service | PHYCUS README title; template header | V |
| F2 | It is a static site generated from HFX files, with a searchable table | PHYCUS README ("searchable static table") | V |
| F3 | HFX = Haplotype Frequency eXchange; JSON; versioned with semver like HML and HAML | HFX spec README | V |
| F4 | HFX holds output resolution, method, cohort, nomenclature, producer, license, hfxID | HFX spec README (key metadata) | V |
| F5 | Frequencies are inline or at a URL (`frequencyLocation`) | HFX spec README; hfx-tools README | V |
| F6 | Catalog writes `catalog.json` and copies of HFX files in `hfx/`; build never downloads frequency data; links are relative | `catalog/README.md` | V |
| F7 | Catalog has 27 datasets, 2 collections; 26 CC-BY-NC-ND-4.0, 1 with none | live `catalog.json` statistics, 2026-12-15 | V (changes as data are added) |
| F8 | NMDP release: 26 datasets, 21 detailed, 5 overlapping broad groups; detailed cohort total 5,943,682 | live `catalog.json` collection; sum of sidecar entries | V |
| F9 | Release 1.0.0 published 2026-12-14, CC BY-NC-ND 4.0, DOI 10.5281/zenodo.25205224, community `sip` | sidecar `release`; DECISIONS D2 | V |
| F10 | Paper DOI 10.1016/j.humimm.2026.111792 (release `isSupplementTo`) | DECISIONS D2 | V |
| F11 | Data stay on Zenodo; HFX files only point to them; repos hold no large data | DECISIONS D1 | V |
| F12 | A curator reviews each submission | Zenodo community curators accept requests (`zenodo-publishing.md`); first release reviewed by maintainer only (DECISIONS preamble); no stated review policy | P |
| F13 | Contributors use their own Zenodo accounts and keep their data | `zenodo-publishing.md`; DECISIONS D3 | V |
| F14 | Contributor chooses licence; tools do not choose one | `zenodo-publishing.md` ("The tool does not choose one for you"); `licensing.md` | V |
| F15 | Publishing via the API is immediate and irreversible; rehearse on sandbox | `zenodo-publishing.md`; DECISIONS D4; log C4 | V |
| F16 | Submission is by pull request to PHYCUS | DECISIONS D10 ("merged by pull request"); log F6 says no documented procedure | P |
| F17 | PHYCUS software is Apache 2.0; datasets keep their own licence | PHYCUS README License section | V |
| F18 | PHYCUS "supports transplant donor matching and population genetics" (draft `intro_html`) | none of the sources read | U (removed from copy) |
| F19 | "Governed by a neutral scientific society" (draft `intro_html`) | none; repos sit in the Society's GitHub org, policy is a draft | U (replaced by "in the Society's GitHub organisation") |
| F20 | SIP is a home for scientists dedicated to understanding genetic and functional variation of the immune system | GitHub org description; society site (thin) | V (paraphrase) |
| F21 | SIP runs the Zenodo community `sip` | `zenodo-publishing.md`; DECISIONS D3 | V |
| F22 | The SIP licensing policy is a draft / proposal | `docs/licensing.md` ("draft, not approved"); `catalog/README.md` | V |
| F23 | No catalog-wide licence is declared | `catalog/README.md`; catalog `license_notice` | V |
| F24 | Metadata licence, data licence and access rights are recorded separately; absent never means open | `catalog/README.md`; template | V |
| F25 | CC BY-NC-ND restrictions: commercial use restricted, adapted versions may not be shared | catalog `restrictions` field (from NMDP record) | V |
| F26 | Under NC-ND, "you may use the data privately in your analysis" | general CC knowledge; not in sources | U (omit) |
| F27 | "No licence means reuse not allowed until you ask" | template says "Ask the rights holder before reuse"; the legal rule is not in sources | P (use template wording) |
| F28 | hfx-reduce-loci can reduce a published file; checksum verified; streams the input | log F5 (fixed in hfx-tools#28, `0f03bcc`) | V |
| F29 | reduce-loci keeps the licence unchanged and warns for NoDerivatives sources | `docs/licensing.md` | V |
| F30 | Site shows cohort size, haplotypes, loci, licence, citation, SHA-256, QC summary | template (`d.cohort_size`, `d.haplotypes`, `d.loci`, `d.citation`, `f.sha256`); sidecar `qc` | V (QC summary is in the data but not currently shown in the template; confirm before promising it) |
| F31 | PHYCUS never trims, rounds or corrects data | DECISIONS D6, for the NMDP release | P (one release only) |
| F32 | How to run your own instance (clone, make install, `uv run phycus ...`, host on Pages) | PHYCUS README | V |
| F33 | hfx-tools works with other Zenodo-compatible servers (`--api-base`) | `zenodo-publishing.md` | V |
| F34 | Zenodo is the only tested archive | log and docs cover Zenodo only; no test of another host | P (stated as "tested archive") |
| F35 | `hfx-verify-release` checks size, SHA-256, MD5 of each data file | `release-hfx.md` | V |
| F36 | Contact address, curation team, selection criteria, preferred PHYCUS/HFX citation | not found | U |
| F37 | "Haplotype frequencies are published in many forms and it is hard to tell which can be reused" (mission B) | general framing, not in sources | U (optional; remove if not confirmed) |
| F38 | Cohort "the number of people" | sidecar `cohort_size` with population field; HFX `cohortSize`; wording is a gloss | P |

## 8. Open questions for the maintainers

1. Contact for funders and partners (address or form)?
2. Who curates, and what are the acceptance criteria? Is there a governance document?
3. Is a pull request the intended submission route for everyone? Is a web form planned?
4. Preferred citation for PHYCUS and for the HFX specification?
5. May the site state the intended uses (donor matching, population genetics)? Provide a source.
6. Is the "does not trim, round or correct data" rule a policy for all submissions?
7. Should the QC summary (distinct haplotypes, effective number, top-k) appear on the page? It is
   in `catalog.json`, not in the current template.
8. Confirm the NC-ND explanation wording for the "private analysis" point (F26).
