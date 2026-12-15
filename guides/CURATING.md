# Curating a submission

This guide is for curators of the Society for Immune Polymorphism (SIP) who review frequency
datasets submitted to PHYCUS. If you are a contributor, read the submitting guide instead.

A curator is the human check between a contributor's data and the public catalog. Tools prepare and
verify. They do not decide. You decide whether a dataset is in scope, correctly described and fit to
list.

## Status of this guide

Written from the documentation and from the process test of 2026-12-14/15
(`PROCESS-TEST-LOG.md`). **The curator steps had not been run in the process test when this was
written.** The sandbox record 661093 was published and its community request was waiting for
acceptance. Steps are marked:

- **[tested]** run during the process test or the NMDP release.
- **[untested]** taken from documentation or code, never run by a curator. Check it the first time
  and report what differs.

## 1. Role and access

You need two things. They are independent.

| Access | Used for | Granted by |
|---|---|---|
| Curator of the Zenodo community `sip` (https://zenodo.org/communities/sip) | Accepting or declining the request to include a record | A community owner or manager |
| Maintainer (merge rights) on `societyforimmunepolymorphism/phycus` | Reviewing and merging the pull request that adds the dataset to the catalog | Repository administrators |

Notes:

- SIP decides who is a curator. Roles are not self-service (hfx-submit ADR 0014, proposed and
  accepted by Martin Maiers 2026-12-14). How SIP chooses curators is outside the tools.
- For practice, the sandbox community is `sip-sandbox` on https://sandbox.zenodo.org. The sandbox
  and production are separate sites with separate accounts and tokens.
- You use your own Zenodo account. Nobody needs access to another person's account or token.
- To use the command line you need a Zenodo personal access token with the scopes `deposit:write`
  and `deposit:actions`, held in an environment variable (`ZENODO_TOKEN`, or `ZENODO_SANDBOX_TOKEN`
  for the sandbox). Create it by hand in your browser. Never put it in a file, a URL or a command
  line. The web interface needs no token.
- **Two approvals, either order.** The planned hfx-submit service requires both curator approval and
  researcher authorization before archiving, in either order (ADR 0012, awaiting confirmation by SIP
  governance). Agents may prepare but may not approve (ADR 0004). The same principle applies by hand:
  you approve for SIP, the contributor has already authorized publication on Zenodo, and a person
  merges.

## 2. What you are reviewing

A submission has three parts. Review all three.

1. **The Zenodo record.** The contributor published it with `hfx-zenodo publish`. Zenodo's deposit
   API makes the record public and mints its DOI immediately, even though the community has not yet
   accepted it **[tested]** (publishing guide, decision D4). A record can therefore be public and
   citable before you have reviewed it.
2. **The HFX files and sidecar**, lightweight descriptions of each data file, built by the
   contributor with `hfx-build-release`.
3. **The PHYCUS pull request** that adds them to `submission/` and `catalog/sidecars/`
   (and, for a release folder, `releases/<id>/`).

## 3. Review checklist

Work through every item before accepting anything. Record the answers in a comment on the pull
request so the decision can be traced.

### 3.1 Scope: aggregate frequencies only

- [ ] The files contain **haplotype frequencies for populations**, never individual-level data. Look
      for sample or donor identifiers, genotype columns, one row per person, per-person phenotypes,
      dates of birth or any other row that could describe one individual. Individual-level genetic
      data carries privacy obligations and is out of scope (hfx-submit ADR 0003).
- [ ] The columns are the ones expected (`Haplo`, `Freq`, and nothing identifying). Open a data file
      and read the first rows yourself. Automated checks are heuristic and can miss things, so the
      curator is the final safeguard (ADR 0011).
- [ ] Cohort sizes are plausible for aggregate data, and small cohorts are not a re-identification
      risk. *Open question: there is no agreed minimum cohort size.*
- [ ] The contributor attested that the data are not individual-level. *(The attestation is a
      feature of the planned hfx-submit service. For hand submissions, ask for it in the pull
      request.)*

### 3.2 Licence

The tools preserve and report licences. They never choose, change or interpret one
(`hfx-tools/docs/licensing.md`). You judge whether the licence is acceptable.

- [ ] A licence is present on the Zenodo record and in each HFX file (`metadata.license`).
- [ ] The two **agree**. Compare the Zenodo licence identifier with the HFX licence for every file.
      To check one file:
      `hfx-tools license <file.hfx> --zenodo-license <zenodo licence id>`
      It warns about no licence, custom licences, NC or ND terms and mismatches (case-insensitive).
      **[untested by a curator]**
- [ ] The PHYCUS build reports no mismatch. It lists a mismatch between the HFX licence and the
      sidecar licence, and a sidecar entry with no HFX file, in `warnings` in `catalog.json`.
- [ ] Any NC or ND term is understood and acceptable to SIP. The NMDP release is CC BY-NC-ND 4.0, so
      reduced-loci derivatives need a check against the ND term. *Open question: the SIP Open
      Science and Licensing Policy is a draft and not approved, so there is no policy to check
      against yet.*
- [ ] The contributor appears to hold the rights (for example the record states who owns the data).
      The warnings are not legal determinations. Ask the rights holder if unsure.

### 3.3 Metadata complete

- [ ] Zenodo record: title, creators, description, version, licence, and related identifiers (the
      paper, and any earlier or trimmed record) are filled in and correct.
- [ ] Each HFX file: population, cohort size, loci, species, geographic location, data source,
      description, producer and `frequencyLocation` are present and consistent with the record.
- [ ] `producer.publication.doi` holds the **scientific paper only**, never the data DOI (decision
      D7).
- [ ] The data DOI appears only in the sidecar (`catalog/sidecars/<release>.json`), not in the HFX
      file.
- [ ] `frequencyLocation` is a version-specific `https://zenodo.org/api/records/<record id>/files/<name>/content`
      URL. It is not a DOI landing page, a "latest" link or a signed URL (decision D1).
- [ ] The record does not link to a stale or wrong site. (The NMDP record still links to the former
      PHYCUS site, hfx-tools#24, a known open item.)

### 3.4 Checksums and file integrity

- [ ] For each data file, the size, SHA-256 and MD5 in the HFX equal what Zenodo reports for the
      published file. `hfx-verify-release` does this (see 3.5).
- [ ] The release manifest (`hfx-zenodo manifest`) was written from the **published** record, and
      every file shows `matches_local: true`.
- [ ] Optionally, download one file and compute its SHA-256 yourself.

### 3.5 `hfx-verify-release --deep`

Run from a checkout of the contributor's branch, with the venv that contains hfx-tools:

```bash
hfx-verify-release hfx/ --sidecar hfx/sidecar.json --deep
```

It checks, for every file **[tested for the NMDP release and one population; see below]**:

1. The archive holds only `metadata.json` and `MANIFEST.json` (and a checksum list). No data file.
2. The document passes the HFX JSON Schema.
3. `frequencyLocation` is an `https` URL and matches the remote file in `MANIFEST.json`.
4. `hfxID` is a URI, unique in the directory and present in the sidecar.
5. The data file can be fetched and its size, SHA-256 and MD5 equal the archived values. With
   `--deep`, its records are parsed and counted against the sidecar.

What to expect:

- Pass means exit status 0 and no FAIL lines. Anything else needs an explanation from the
  contributor.
- Large files are downloaded. Use `--cache-dir` to avoid repeating this and expect minutes for
  multi-million-row files.
- On a network with TLS inspection, downloads fail with `CERTIFICATE_VERIFY_FAILED`. Export your
  keychain roots to a PEM file and set `SSL_CERT_FILE` to it (process test finding F4).
- If you check only a **subset** of the files, the missing ones are reported as FAIL and the exit
  status is 1 (finding F3). Check the whole release, or ignore only those lines and say so in
  your review.
- Only the merged sidecar and HFX files are covered. It does not judge scope or licence.

### 3.6 QC warnings

The contributor's QC output (`qc.json`, `<name>.qc.json`, and the sidecar `qc` block) reports
problems and changes nothing (decision D6).

- [ ] Read every warning. Each should be explained by the contributor or understood by you. For
      example, in the NMDP test release one zero frequency gave one warning.
- [ ] `frequency_sum` is close to 1 for each file. (The NMDP files sum to about 1.0000000174, the
      same as their source.)
- [ ] `distinct_haplotypes` equals the record count and the HFX `haplotypes` count.
- [ ] Values look sensible: effective number of haplotypes, maximum frequency, top-k cumulative
      frequency.
- [ ] Data are not silently trimmed, rounded or corrected. If they were, the sidecar
      `trimmed` flag says so.

### 3.7 Naming and `hfxID` uniqueness

- [ ] File names follow `<producer>.<release>.<population>.<loci>.hfx`, using only letters, digits,
      `.`, `_` and `-` (decision D9).
- [ ] Every `metadata.hfxID` is a URI of the form
      `urn:hfx:<producer>:<release>:<population>:<loci>`, unique across the **whole**
      `submission/` folder and not just the new files. A clash with an existing dataset must be
      resolved before merging.
- [ ] Each hfxID has an entry in the sidecar.
- [ ] The release id and version are new, or clearly a new version of an existing release. Each Zenodo
      version has its own record id and DOI, and file URLs use the record id of that version.

## 4. Accepting the Zenodo community request

Accept only after the checklist passes. Accepting adds the record to the SIP community. It does not
change the record or its DOI.

### 4.1 In the web interface **[untested]**

1. Sign in to Zenodo with your curator account.
2. Open the community, https://zenodo.org/communities/sip, and go to **Requests**.
3. Open the pending inclusion request for the contributor's record. The request id is in the URL.
4. Check that the record number is the one you reviewed, then choose **Accept**. Add a comment if
   useful.

This is the route to use when the API refuses (for example, your account is not recognised as a
curator).

### 4.2 With `hfx-zenodo community-accept` **[untested]**

You need the contributor's release file and the `.hfx-zenodo/<release>.<target>.json` state file
(it holds identifiers and checksums only, no secrets), or `--state-dir` pointing to the folder that
holds it. Ask the contributor for both, or use the NMDP copy in
`releases/<id>/zenodo-state`.

```bash
export ZENODO_TOKEN=...        # your own, from the keychain or environment
hfx-zenodo community-status release.json --target production --files-dir data/
hfx-zenodo community-accept release.json --target production --files-dir data/ \
    --approve-accept <request id>
hfx-zenodo community-status release.json --target production --files-dir data/ --require-complete
```

Rules built into the command:

- `--target sandbox|production` is required on every command. There is no default.
- `--approve-accept` must equal the id of the request being accepted. The id is shown in the state
  file (`request_id`) and by `community-status`. Passing it is your explicit approval.
- The command refuses if the release is not published, if the request id does not belong to this
  release's record, or if the request is for a different record.
- If the request is already accepted it reports that and does nothing.
- Accepting is never retried automatically.
- It prints `Request <id>: accepted`. Afterwards `community-status` should report
  `complete: true`, and the contributor can run `hfx-zenodo manifest`.

Practise on the sandbox first (`--target sandbox`, community `sip-sandbox`).

## 5. If a record was published but should be rejected

Because publishing is immediate (section 2), you may be asked to reject a record that is already
public with a DOI. **This whole section is [untested].** Check the details on the sandbox first.

1. **Do not accept the community request.** Decline it in the community Requests page, with a
   comment explaining why. Nothing in `hfx-tools` declines a request, so use the web interface.
2. **Do not merge the PHYCUS pull request.** Close it with the reason.
3. **Understand the limit.** Declining keeps the record out of the SIP community and out of the PHYCUS
   catalog. It does not remove the record. A published Zenodo record, its files and its DOI stay
   public. Zenodo does not let owners delete published records, and removal needs a request to Zenodo
   support (support@zenodo.org) from the owner or the community. Confirm the current Zenodo policy
   before promising anything to the contributor.
4. **If the problem is correctable** (wrong metadata, missing licence), the contributor can edit the
   metadata, or publish a new version with `hfx-zenodo new-version`, and ask again. Each version has its
   own DOI. The old version stays public.
5. **If the data are individual-level or otherwise harmful**, treat it as urgent: contact Zenodo
   support at once, tell the SIP officers, and do not wait for the contributor.
6. If a release was already merged, revert it by a pull request (a person merges the revert) and tell the
   contributor.

## 6. Reviewing and merging the PHYCUS pull request

The contributor opens a pull request against `societyforimmunepolymorphism/phycus` `main`. The CI
workflow (`.github/workflows/pages.yml`) builds the catalog site from `submission/` on a pull
request and uploads it as an artifact. It never deploys from a pull request and never downloads
frequency data. **CI is not a review**: it does not check licences, scope, checksums or the Zenodo
record.

Before merging:

- [ ] The CI build is green. Download the artifact and open `index.html` and `catalog.json`. The
      dataset appears in the right collection with the right population, cohort size, licence,
      citation and download links, and `warnings` is empty or explained.
- [ ] The diff touches only the expected places: new `.hfx` files in `submission/`, the sidecar
      in `catalog/sidecars/`, optionally `releases/<id>/` (build config, `DECISIONS.md`, manifest,
      state). No data files, no tokens, no changes to code, workflows or `pyproject.toml`
      unless that is the purpose of the pull request.
- [ ] The Zenodo community request is accepted, or you will accept it right before merging, so the
      catalog never lists a dataset that the community has not accepted. *Open question: the
      order. The NMDP release was accepted first.*
- [ ] The checklist in section 3 is complete and written in a comment.

Merging:

- **A human presses merge, or explicitly approves a named pull request** ("merge request <number>").
  Nobody and nothing merges by default. Do not enable auto-merge, and do not merge on behalf of a
  tool or agent without that explicit approval. If the pull request changes after approval, approve
  again.
- After merging, the `main` build deploys the site. Open the live site and check the dataset and a
  download link.

## 7. What to tell the contributor

Keep it short, factual and kind. Say what you decided and what happens next.

**Accepted:**
> Thank you for contributing <dataset>. We reviewed scope, licence, metadata, checksums and QC
> and found no problems. We accepted the record into the SIP Zenodo community and merged
> pull request #<n>. It will appear on PHYCUS after the next site build. Please check the entry
> and tell us about any error.

**Changes needed:**
> Thank you for <dataset>. Before we can accept it we need: <numbered list, each with the file and
> the check that failed>. Changing the Zenodo record's files needs a new version (a new DOI); changing
> only its description does not. Tell us when the pull request is updated.

**Rejected after publication:**
> Thank you for <dataset>. We cannot include it in the SIP community or in PHYCUS because <reason,
> in plain words>. We declined the request and closed the pull request. The Zenodo record is yours and
> remains public. <What the contributor can do next, if anything.>

Never include tokens, personal data or details of other contributors in a message. Keep the
reasons about the data and the process, not the person.

## 8. Open questions for Martin

1. **Curator appointment.** Who are the first Zenodo community curators for `sip` and the PHYCUS
   maintainers, and how does SIP record it? (ADR 0014 says SIP appoints them.)
2. **Order of approvals.** Is "curator approval and researcher authorization, in either order"
   (ADR 0012) confirmed by SIP governance? Should hand submissions follow a fixed order, for example
   accept on Zenodo first, then merge?
3. **Rejecting a public record.** What is SIP's position on a record that is already public? Who contacts Zenodo
   support, and under what conditions is removal requested?
4. **Licence policy.** The SIP licensing policy is a draft. Until it is approved, which licences (and NC or
   ND terms) may a curator accept alone, and which need a wider decision?
5. **Minimum cohort size / small-cell rule** for aggregate frequencies, if any.
6. **Second reviewer.** Is one curator enough? For the NMDP release you were the only reviewer. Should
   curators avoid reviewing their own organisation's submissions?
7. **Who holds the `hfx-zenodo community-accept` token** in practice, and is the web interface the
   normal route?
8. **hfxID collisions.** Does anything check uniqueness across `submission/` automatically, or is
   it a manual check for now?
9. **Declining via the API.** Add a `community-decline` command to hfx-tools, or keep it to the web interface?
10. **Expected review time** to promise to contributors.
