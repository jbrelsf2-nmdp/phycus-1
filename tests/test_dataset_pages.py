import re

from test_metadata_parser import doc, write_hfx

from phycus.site_generator import StaticSiteGenerator, assign_slugs, cumulative_chart, dataset_slug, summary_sentence

FULL = {
    "hfx_id": "urn:hfx:nmdp:us-hla-untrimmed-v1.0.0:ALANAM:A-C-B",
    "hfx_file": "x.hfx",
    "population_name": "Native Alaskan",
    "population": "ALANAM",
    "cohort_size": 5025,
    "haplotypes": 25208,
    "trimmed": False,
    "loci": list("ABCDEFGHI"),
    "data_source": "Registry (NMDP)",
    "nomenclature": "IPD-IMGT/HLA 3.57.0",
}


def build(tmp_path, *docs):
    sub = tmp_path / "sub"
    sub.mkdir()
    for i, d in enumerate(docs):
        write_hfx(sub / f"f{i}.hfx", d)
    out = tmp_path / "out"
    StaticSiteGenerator(sub, out, tmp_path / "nocatalog").generate()
    return out


def test_slug_is_url_safe_and_stable():
    slug = dataset_slug(FULL)
    assert slug == "nmdp-us-hla-untrimmed-v1-0-0-alanam-a-c-b"
    assert re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", slug)
    assert dataset_slug({**FULL}) == slug
    assert dataset_slug({"hfx_id": None, "hfx_file": "My File.v2.hfx"}) == "my-file-v2"


def test_slugs_are_unique_and_independent_of_order():
    a = {"hfx_id": "urn:hfx:t:A-1", "hfx_file": "a.hfx"}
    b = {"hfx_id": "urn:hfx:t:a_1", "hfx_file": "b.hfx"}  # same slug as a
    c = {"hfx_id": "urn:hfx:t:other", "hfx_file": "c.hfx"}
    first = dict(zip(["a", "b", "c"], assign_slugs([a, b, c]), strict=True))
    second = dict(zip(["c", "b", "a"], assign_slugs([c, b, a]), strict=True))
    assert first == second
    assert len(set(first.values())) == 3 and first["c"] == "t-other"


def test_page_generated_per_dataset(tmp_path):
    out = build(tmp_path, doc(hfxID="urn:hfx:t:1"), doc(hfxID="urn:hfx:t:2"), doc())
    pages = sorted(p.name for p in (out / "datasets").glob("*.html"))
    assert len(pages) == 3
    index = (out / "index.html").read_text()
    for name in pages:
        assert f'href="datasets/{name}"' in index
    page = (out / "datasets" / pages[0]).read_text()
    assert 'href="../index.html"' in page and 'href="../hfx/' in page
    assert "slug" not in (out / "catalog.json").read_text()


def test_summary_sentence_complete_and_with_missing_fields():
    assert summary_sentence(FULL) == (
        "Untrimmed nine-locus HLA haplotype frequencies for 5,025 Native Alaskan registry donors: 25,208 haplotypes."
    )
    sparse = summary_sentence({"population": "X", "loci": [], "trimmed": None})
    assert sparse == "Haplotype frequencies for the X population."
    assert "None" not in sparse and "unknown" not in sparse


def test_chart_has_text_alternative(tmp_path):
    qc = {"top_k_cumulative_frequency": {"10": 0.05, "100": 0.14, "1000": 0.35}}
    chart = cumulative_chart(qc)
    assert [p["k"] for p in chart["points"]] == [10, 100, 1000]
    assert cumulative_chart(None) is None and cumulative_chart({"top_k_cumulative_frequency": {}}) is None

    d = doc(hfxID="urn:hfx:t:1")
    out = build(tmp_path, d)
    page = next((out / "datasets").glob("*.html")).read_text()
    assert "<svg" not in page and "no chart is shown" in page  # no QC without a sidecar: no fake chart

    from phycus.site_generator import StaticSiteGenerator as G

    html = (
        G(tmp_path / "sub", tmp_path / "o2", tmp_path / "nocatalog")
        .env.get_template("dataset.html")
        .render(
            d={
                **FULL,
                "downloads": {"frequency_data": {}, "hfx_url": "hfx/x.hfx"},
                "identifiers": {},
                "license": {"data": {"status": "none"}},
                "qc": qc,
            },
            summary="s",
            chart=chart,
            collection=None,
            now="now",
        )
    )
    assert 'role="img"' in html and "<desc" in html and "Top 100: 14.0%" in html
    assert "Table version of the chart" in html and "<table" in html
