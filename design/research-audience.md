# How data-infrastructure sites speak to funders, contributors and researchers

Research note for the PHYCUS redesign. Pages read 2026-12-15. This builds on
`design/site-redesign-research.md` (branch `docs/site-redesign-research`), which covers page
structure (search, collection and dataset pages, cite/download/license box). That material is not
repeated here. This note answers a different question: **what does each of the three audiences
need to see, and what do well-regarded sites do to earn their trust?**

All quotations are avoided; statements are paraphrased from the linked pages. Figures quoted for
other sites are as stated on those pages on the access date and may have changed.

## Audiences (from the project owner)

Main visitors are **data contributors**, **potential funders**, and **scientists and researchers**
who use the data. The site has to look finished and considered, use plain and accurate language,
and make no claim the catalog cannot back.

## Method and limits

Sites were read through fetched page text, so visual layout (hero images, ordering on screen) was
inferred from page text and navigation, not seen. Where a page could not be read, that is noted
and the finding rests on search-result text or a linked policy page instead.

- OpenNeuro's home page is a JavaScript app and returned no text; documentation pages were used.
- Software Heritage's site failed TLS verification from this machine; its mission was taken from
  search-result text for its [site](https://www.softwareheritage.org/) and
  [mission page](https://www.softwareheritage.org/mission/?lang=fr), and its sponsor tiers from
  its newsletters (linked below).
- ORCID's [statistics page](https://info.orcid.org/orcid-statistics/) loaded empty, so no ORCID
  usage numbers are cited.
- ELIXIR's [home page](https://elixir-europe.org/) returned only footer text (funding notice
  and address); structure comes from [About us](https://elixir-europe.org/about-us) and its
  Handbook of Operations.

## Comparison table

| Site | Home page and mission | Impact and metrics shown | Governance and sustainability signals | Contributor path | Trust signals |
|---|---|---|---|---|---|
| [GA4GH](https://www.ga4gh.org/) | Navigation is organised by role: about, community, what we do, products, get involved, news. Mission is responsible sharing of genomic and health data | Counts of members: 500+ organisational members, 5,000+ individuals and organisations in its history, six continents | A named council with three committees, a dedicated [Funders Forum](https://www.ga4gh.org/about-us/) page, a separate not-for-profit entity, host institutions for staff | [Get involved](https://www.ga4gh.org/get-involved/become-a-funder/) has separate entries for joining, open calls, implementing a product and becoming a funder. The funder page is a short pitch about shared standards and global data | Public product approval process; products stated to be free and open source |
| [ELIXIR](https://elixir-europe.org/about-us) | Describes itself as an intergovernmental organisation coordinating European life-science resources into one infrastructure | 24 Nodes, 4 Observers, 240+ organisations, founded December 2013, in its third five-year programme | Funding acknowledgements shown on the home page (Horizon 2020, Horizon Europe grant number). [Handbook of Operations](https://elixir-europe.org/sites/default/files/documents/ELIXIR%20Handbook%20of%20Operations%20-%20V7.1%20April%202025.pdf) is public and versioned; its contents list covers node review and an annual oversight process | Resources apply to be [Core Data Resources](https://f1000research-files.f1000.com/posters/docs/f1000research-222987.pdf) through a documented eligibility, review and ranking process | Published selection criteria and indicators, so "core" status is explained rather than asserted ([Core Data Resource paper](https://www.biorxiv.org/content/10.1101/598318v1.full.pdf)) |
| [Human Cell Atlas](https://www.humancellatlas.org/) | Mission sentence first, then who is building it (18 biological networks, 4 regional networks), then a partnership (UNESCO) and a flagship news item | 3,900+ members, 1,700+ institutes, 100+ countries; a 2024 package of 45+ peer-reviewed papers | [Policies and Procedures](https://www.humancellatlas.org/learn-more/hca-policies-and-procedures/) page covers equity and ethics, data release and atlas assembly. Access to managed data goes through a named [Data Access Committee](https://data.humancellatlas.org/guides/requesting-access-to-controlled-access-data) | [Contribute page](https://data.humancellatlas.org/contribute): what to provide, where each part is stored, inclusion criteria (networks choose what enters an atlas), unpublished data and embargo rules | Public data release policy; contributors are told before their data goes public ([unpublished data policy](https://www.humancellatlas.org/wp-content/uploads/2025/04/Use-of-unpublished_embargoed-data-in-HCA-atlases.pdf)) |
| [CZ CELLxGENE Discover](https://cellxgene.cziscience.com/) | Home page is a menu of tools (explorer, Census, cell guide, collections), each with a one-line job. Collections and datasets are one tile among several | 35 million+ cells, 1,000+ datasets, 700+ cell types in the cell guide | Software is public on GitHub ([data portal](https://github.com/chanzuckerberg/single-cell-data-portal)); the curation schema is versioned in a [public repo](https://github.com/chanzuckerberg/single-cell-curation/blob/main/schema/6.0.0/schema.md) | Contributors upload, review and publish on the portal; a small set of required metadata is the entry condition; a CLI validates files before submission ([curation repo](https://github.com/chanzuckerberg/single-cell-curation)) | Publications listed with DOIs on the home page; schema validation on every dataset |
| [OpenNeuro](https://docs.openneuro.org/) | Docs home leads with "free and open platform", then splits into "looking for data" and "thinking of uploading", with policy links for the latter | No usage counters found in the pages read; the data-management page says download and citation measurement is still being built | Funding source and mechanism stated plainly (an NIH institute grant, five-year); maps itself against the NIH [desirable characteristics for repositories](https://docs.openneuro.org/policy/data_management_plans.html) and says where it does not yet meet one | [Data Management Plans](https://docs.openneuro.org/policy/data_management_plans.html) page gives boilerplate text contributors can paste into a grant; [retention policy](https://docs.openneuro.org/policy/data_retention.html); [CC0 and embargo terms](https://docs.openneuro.org/faq) | A DOI per dataset version, a required community format (BIDS), full change history, and an honest statement of what it does not curate |
| [Zenodo](https://about.zenodo.org/) | About page is a short set of reasons to deposit: no format or licence requirement, open before publication, credit through citation | None on the About page | Operated by CERN with OpenAIRE, launched May 2013; code is open source; metadata released under CC0 | [Communities](https://zenodo.org/communities/sip) can add their own curation policy; community curators review submissions ([policy report](https://sandbox.zenodo.org/api/records/30671/files/D2.2%20Content%20and%20curation%20policy%20for%20the%20Zenodo-communities.pdf/content)) | DOI on every record, but a DOI is not peer review, and third-party guides say so ([CASRAI](https://casrai.org/guides/is-zenodo-peer-reviewed)) |
| [ORCID](https://info.orcid.org/about) | Vision, then mission, then three services, then values, then founding principles | No numbers on this page | Not-for-profit funded by member fees; board with broad stakeholder representation; board meeting summaries and annual financial reports posted publicly; plans published (2026 to 2029) | Free for individuals; organisations join as members and use the APIs | Founding principles are written as commitments: free for researchers, yearly CC0 data dump, open-source software, privacy control with the researcher |
| [AFND](https://allelefrequencies.net/) | One-sentence description of what can be searched (HLA, KIR, MIC, cytokines), then a funder acknowledgement and a statement about a modernisation | The 2020 update paper reports 1,600+ populations and 10 million+ individuals ([paper listing](https://www.researchgate.net/publication/337258312_Allele_frequency_net_database_AFND_2020_update_Gold-standard_data_classification_open_access_genotype_data_and_new_query_tools)); the home page shows no live counters | Maintained by the University of Liverpool with named collaborators ([About](https://allelefrequencies.net/about/)). A private foundation is credited on the home page for starting version 2 | [How to submit](https://allelefrequencies.net/populations/how-to-submit/): four labelled pathways by data type, with a minimum typing resolution for the journal route | [Quality control](https://allelefrequencies.net/populations/quality-control/) and [populations](https://allelefrequencies.net/populations/) pages state minimum criteria; most records come from peer-reviewed papers |
| [Software Heritage](https://www.softwareheritage.org/) | Mission stated as collecting and preserving source code as part of human knowledge | Not captured (site unreadable here) | Hosted initially at Inria; sponsors listed by tier ([CNRS announcement](https://www.softwareheritage.org/wp-content/uploads/2021/01/Software-Heritage-Newsletter-4-January-2021.pdf)); has a [membership brochure](https://stats.export.softwareheritage.org/public/brochures/SWH_SCAI_membership_program.pdf) | Archive is built by crawling; contribution is mostly by sponsoring, membership or adding repositories | Long-term preservation framed as the product |
| [Our World in Data](https://ourworldindata.org/about) | Mission in one sentence; then who runs it (Oxford researchers and a registered charity); then what it does | 120+ topics, 14,000+ charts, 4,000+ donors | [Funding page](https://ourworldindata.org/funding) names foundation grants, links audited accounts and a trustees' report, and lists donors who agreed | Not a contribution site; reuse is the focus | Every chart carries data, metadata and a README; [limits and sources](https://ourworldindata.org/easier-to-reuse-our-data) are stated; third-party licences are flagged as separate from OWID's own |

## What the comparison shows

### Funders

1. **They look for who is behind it, who pays, and what happens if the money stops.** ORCID,
   OWID and OpenNeuro each have a plain page for this. OWID names grant makers and links audited
   accounts. OpenNeuro names its grant and what it covers. ORCID publishes board summaries and
   finances.
2. **A funder page can be short.** GA4GH's is a few paragraphs on why shared standards matter, in
   a section next to joining and open calls. Its governance pages show that a named funders'
   group exists. What matters is that the route is visible, not that the page is long.
3. **Preservation and repository maturity are checked against external lists.** OpenNeuro maps
   itself to the NIH repository characteristics and says where it falls short. ELIXIR publishes
   how a resource qualifies as core. This reads as credible because it admits gaps.
4. **Impact is shown as counts of things the site can verify** (members, datasets, cells, papers),
   not claims about benefit. Where a site cannot yet measure reuse (OpenNeuro on downloads) it
   says so.

### Contributors

1. **A contributor wants to know up front: what do I provide, what happens to it, who can see it,
   under what licence, and what do I get back.** HCA answers all five on one page (platforms,
   inclusion criteria, embargo, notification before release). AFND answers "which route applies
   to my data" with labelled pathways.
2. **Terms are shown before the work, not after.** OpenNeuro states CC0 and the embargo period in
   the upload FAQ and gives text to paste into a data management plan. For a registry or lab
   deciding whether to deposit, that last item saves them a meeting.
3. **A validator or schema removes ambiguity.** CELLxGENE and OpenNeuro both require a standard
   and give a tool to check against it. PHYCUS has the equivalent in HFX and `hfx-tools`.
4. **Inclusion criteria are public even if not all submissions are accepted.** HCA says not every
   dataset becomes part of an atlas; AFND says all submissions are considered but publication
   needs minimum criteria.
5. **Credit is explicit.** Zenodo and OpenNeuro mint DOIs; Zenodo ties this to citation
   credit and funder reporting ([About Zenodo](https://about.zenodo.org/)).

### Researchers and data users

1. **They need to know within seconds what the data is, how it was made, and whether they may use
   it.** OWID puts plain-language metadata, limits and licence beside every download
   ([data reuse](https://ourworldindata.org/easier-to-reuse-our-data)).
2. **They check caveats, not claims.** OWID lists known limitations and units; AFND names
   population by country, place and group and states a naming convention
   ([quality control](https://allelefrequencies.net/populations/quality-control/)).
3. **A DOI is not an endorsement, and careful sites do not let it look like one.** Zenodo records
   are not peer reviewed ([CASRAI](https://casrai.org/guides/is-zenodo-peer-reviewed)). A site
   built on Zenodo should say what the DOI does and does not show.
4. **Versioning and persistence matter.** OpenNeuro mints a DOI for each dataset version and
   keeps landing pages for removed ones.

## What PHYCUS can honestly show from `catalog.json`

Checked against the live
[catalog.json](https://societyforimmunepolymorphism.github.io/phycus/catalog.json)
(generated 2026-12-15T03:28:17Z).

| Metric | Value now | Field | Wording caution |
|---|---|---|---|
| Datasets in catalog | 27 | `statistics.datasets` | 26 in the archived collection plus 1 "other submission" with no licence and no DOI. Say "26 archived datasets" if the headline should mean DOI-backed |
| Collections | 2 (one is the "Other" bucket) | `statistics.collections` | Better: "1 published release". Do not count the "Other" bucket as a release |
| Distinct populations | 26 codes (21 detailed, 5 broad) | `population`, `population_level` | One extra "AFA" row has no collection. Counting codes needs a short note on detailed versus broad |
| Individuals (cohort) | 5,943,682 | `collections[].detailed_cohort_total` | Detailed populations only; broad groups overlap and are excluded by design (`detailed_cohort_note`). Show the note beside the number |
| Haplotype records | per dataset, e.g. 2,995,175 for AAFA | `haplotypes`, `qc.records` | Do not add across datasets: broad groups overlap detailed ones |
| Concentration of frequency | top 10, 100, 1,000, 10,000 haplotypes cover x% | `qc.top_k_cumulative_frequency` | Draw per dataset. Shows how much of a population the common haplotypes explain |
| Effective number of haplotypes | e.g. about 19,000 for AAFA | `qc.effective_number_of_haplotypes` | Needs a one-line plain definition |
| File size and checksums | per download | `downloads.*.bytes`, `sha256`, `md5` | Safe, verifiable |
| Release date and version | 2026-12-14, 1.0.0 | `collections[].publication_date`, `version` | Safe |
| Nomenclature, method, source | e.g. IPD-IMGT/HLA 3.57.0, EM, registry | per dataset | Safe |
| Data DOI, concept DOI, paper DOI | present for the collection | `identifiers` | Link the paper DOI; say the data DOI is an archive identifier |
| Licence per dataset | CC-BY-NC-ND-4.0 for 26 | `license.data` | Echo the catalog's own warning that a public download is not unrestricted open data |

Not shown, and not to be inferred: downloads, citations, users, institutions served, "global
coverage", or any claim about clinical benefit. The catalog holds none of these. Two small data
facts to avoid surfacing raw: `frequency_sum` is about 1 with floating-point residue
(1.00000026 for AAFA) and `min_positive_frequency` is a float underflow value (about 1e-45);
neither is meaningful to a reader.

## Recommendations for PHYCUS

### Priority 1: put these on the home page and make them correct

1. **One mission sentence and three doors.** Below it, three clearly labelled paths, in the
   order the audience cares: "Find and use data" (researchers), "Contribute data"
   (contributors), "Support and sponsor" (funders). GA4GH and OpenNeuro both split by intent
   rather than by site section. A funder who reads only the home page should know what PHYCUS
   is, who runs it and how to get in touch.
2. **A short facts strip built from the catalog, with notes.** Archived datasets, populations,
   individuals (with the "detailed populations only" note), latest release and date. No
   counters that cannot be backed. This follows ELIXIR, HCA and CELLxGENE, which publish counts,
   and OWID and OpenNeuro, which are open about limits.
3. **Licence stated once in plain words, prominently, then per dataset.** The current
   all-or-nothing banner is accurate but heavy. For a contributor, licence terms are a decision
   input (see OpenNeuro's up-front CC0 terms). Say what CC-BY-NC-ND-4.0 allows in one sentence
   and link the text and the no-legal-advice notice.
4. **Say what the DOI is.** A line on release and dataset pages: the DOI identifies an archived
   version on Zenodo; it does not mean the estimate was independently reviewed. Then link the
   paper DOI (`10.1016/j.humimm.2026.111792`) as the peer-reviewed description of the method.
   This separates archive trust from scientific trust, as the Zenodo guidance above recommends.

### Priority 2: contributor path

5. **"Contribute data" page modelled on HCA's contribute page and AFND's pathways.** Sections:
   who can submit, what you provide (HFX file, metadata, licence choice), what the review
   checks, what you keep (rights holder and licence are yours; the catalog does not relicense),
   how you are credited (DOI, citation, listing), and how long review takes if that is known.
   Say which steps are manual today. Do not describe tooling (`hfx-submit`) that does not exist
   yet.
6. **Publish inclusion and review criteria**, even if short, in the style of AFND's quality
   pages and ELIXIR's selection criteria. Include what is checked automatically (HFX
   validation, frequency sum, nomenclature version) and what a human decides.
7. **Paste-ready text for grant data-management plans**, following OpenNeuro. A paragraph on
   persistence (Zenodo archive, checksums, versioned DOIs), format (HFX, open specification),
   and licence. Cheap to write and directly useful to the contributor and to the funder
   reading their plan.
8. **Credit visibly.** Show producer, organisation and publication year on every dataset, with
   the citation string and a copy button. Contributors look for their name.

### Priority 3: funder path

9. **"About and governance" page with three plain parts:** who runs PHYCUS and SIP, who makes
   decisions, and how it is funded or hosted (including the GitHub Pages and Zenodo
   dependencies and the plan if either changes). OWID's funding page and ORCID's principles
   are the models. Where something is undecided (domain, long-term host, funding), write that
   it is undecided; OpenNeuro's honesty about gaps reads as more credible than silence.
10. **A "Support PHYCUS" page** following GA4GH's short funder page: why shared population
    frequency data matters, what support would pay for (curation time, hosting, tooling),
    and a contact. Do not state amounts or outcomes the project has not set.
11. **A sustainability box** listing what is already durable regardless of funding: static site
    that anyone can host, data in a DOI-backed archive, open specification, open-source
    generator. These are facts about the architecture in the earlier proposal.
12. **Reporting-friendly numbers.** Per release: datasets added, populations covered, cohort
    total, date. A funder can lift these into a report without asking.

### Priority 4: researcher path

13. **Every dataset page opens with one plain sentence** on what the data is and what it is not
    (population, loci, size, method, nomenclature), then the QC chart, then the cite, download
    and licence box already proposed.
14. **Define the QC terms in place** (effective number of haplotypes, cumulative frequency).
    OWID's practice of stating units and caveats is the model.
15. **Limits and caveats section per dataset:** broad groups overlap detailed ones (so do not
    sum), registry donors are not a random sample of a population, estimates use EM, nomenclature
    version matters for comparing across releases. State these as facts from the catalog and
    the paper, not as marketing.
16. **A "Compare with AFND" note** on the About or Use page: what PHYCUS offers (full,
    untrimmed, versioned, DOI-backed files) and what AFND offers (population search and
    published criteria). Naming the neighbour reads as confident.
17. **Citation guidance for both the dataset and the paper**, since both exist.

### Priority 5: trust and polish

18. **Show a changelog and version history per release.** OpenNeuro keeps history per dataset;
    HCA announces releases. PHYCUS has one release so far; the page structure should
    anticipate more.
19. **Machine-readable entry points** (`catalog.json`, schema page) described in one sentence on
    the home page for researchers who work in code.
20. **Consistent, calm visual language.** Funders and scientists read restraint as competence:
    one typeface family, tabular numerals for counts, enough contrast, no decorative charts.
    Charts must have text alternatives. Colour-independent licence badges, per the earlier
    proposal.

## What to avoid

- **Superlatives and claims the data cannot support:** "the world's largest", "global",
  "trusted by", "used by N labs". The catalog has no usage figures; do not invent or imply them.
- **Headline numbers that double-count.** Do not add cohort sizes across broad and detailed
  populations. Do not call the "Other" bucket a release.
- **Showing DOIs or the Zenodo community as proof of review.** See the Zenodo guidance above.
- **Presenting the licence as "open data".** The catalog's own notice says a public download is
  not unrestricted open data; NC and ND terms limit commercial and derivative use. A funder who
  assumes CC0-style openness (as with OpenNeuro or ORCID) will be misled.
- **Legal-sounding reassurance.** Keep the no-legal-advice notice; do not add summaries that
  read as advice. State what the licence says and link it.
- **Funding or sustainability language that outruns reality.** No "long-term", "permanent" or
  "guaranteed" unless there is a commitment to point to.
- **Describing tooling or processes that do not exist yet** (for example automated submission).
- **Logos, partner marks or endorsements without permission,** and any reference to or
  recommendation of haplostats.org, which is out of scope for this project.
- **Contact details of individuals** on public pages unless they agree. The catalog carries a
  producer email; decide whether it should appear on the site before the generator prints it.
- **Home pages that are menus of tools** (as CELLxGENE's is). That suits a platform with many
  tools. PHYCUS has one product and three audiences, so lead with purpose and paths.

## Open questions for the maintainers

1. Who is the named steward of PHYCUS (SIP, NMDP, both), and is there a governance document to
   link? Funders will ask first.
2. Is there a review process for submissions beyond automated checks, and who decides?
3. Is there any funding or hosting commitment that can be stated? If none, the page should say
   what is currently covered.
4. Should the producer email in the catalog appear on the public site?
5. Which of the two DOIs (paper, data) should be the primary citation?
6. Can usage numbers (Zenodo downloads and views for the SIP community) be shown? They would be
   real, sourced from Zenodo, and answer the funder question that the catalog cannot.
