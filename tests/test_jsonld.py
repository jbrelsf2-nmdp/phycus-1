import json
import re

from phycus.jsonld import MAX_DESCRIPTION, MIN_DESCRIPTION, build_jsonld, render_jsonld

CATALOG = {
    "license_notice": "No catalog-wide license.",
    "communities": ["https://zenodo.org/communities/sip"],
    "collections": [
        {"id": "c1", "title": "Coll </script> one", "version": "1.0.0", "publication_date": "2026-01-01"}
    ],
    "datasets": [
        {
            "collection": "c1",
            "hfx_file": "a.hfx",
            "population": "AAFA",
            "population_name": "African American",
            "cohort_size": 1000,
            "haplotypes": 50,
            "loci": ["A", "B"],
            "species": "Homo sapiens",
            "method": "EM",
            "identifiers": {"data_doi": "10.5281/zenodo.1", "publication_doi": "10.1016/x"},
            "producer": {"organisation": "NMDP", "name": "P", "email": "p@example.org"},
            "license": {"data": {"url": "https://creativecommons.org/licenses/by-nc-nd/4.0/"}},
            "downloads": {
                "zenodo_record": "https://zenodo.org/records/1",
                "hfx_url": "hfx/a.hfx",
                "frequency_data": {"url": "https://z/a.freqs.gz", "file": "a.freqs.gz", "bytes": 12, "sha256": "ab"},
            },
        },
        {
            "population": "X",
            "population_name": "Bare",
            "identifiers": {},
            "producer": {},
            "license": {"data": {"url": None}},
            "downloads": {"zenodo_record": None, "hfx_url": "hfx/b.hfx", "frequency_data": {"url": None}},
        },
    ],
}


def no_nulls(v):
    if isinstance(v, dict):
        return all(x is not None and no_nulls(x) for x in v.values())
    if isinstance(v, list):
        return all(x is not None and no_nulls(x) for x in v)
    return v != ""


def test_parses_and_structure():
    doc = json.loads(render_jsonld(CATALOG))
    assert doc["@type"] == "DataCatalog"
    assert len(doc["dataset"]) == 2
    assert no_nulls(doc)


def test_required_properties_per_google():
    for ds in build_jsonld(CATALOG)["dataset"]:
        assert ds["name"]
        assert MIN_DESCRIPTION <= len(ds["description"]) <= MAX_DESCRIPTION


def test_full_dataset_fields():
    ds = build_jsonld(CATALOG)["dataset"][0]
    assert ds["identifier"] == "https://doi.org/10.5281/zenodo.1"
    assert ds["citation"] == "https://doi.org/10.1016/x"
    assert ds["license"].startswith("https://creativecommons.org/")
    assert ds["isAccessibleForFree"] is True
    assert ds["distribution"][0]["contentUrl"] == "https://z/a.freqs.gz"
    assert ds["distribution"][0]["contentSize"] == "12 B"
    assert ds["includedInDataCatalog"]["@type"] == "DataCatalog"
    assert "email" not in json.dumps(ds)


def test_unknown_fields_omitted():
    ds = build_jsonld(CATALOG)["dataset"][1]
    for key in ("identifier", "url", "license", "creator", "distribution", "isAccessibleForFree", "citation"):
        assert key not in ds


def test_site_url_adds_hfx_distribution():
    ds = build_jsonld(CATALOG, "https://example.org/p/")["dataset"][0]
    assert ds["distribution"][1]["contentUrl"] == "https://example.org/p/hfx/a.hfx"


def test_escaping():
    text = render_jsonld(CATALOG)
    assert "</" not in text and "<" not in text
    assert "Coll </script> one" in json.loads(text)["dataset"][0]["name"]


def test_embedded_in_index(tmp_path):
    from pathlib import Path

    from phycus.site_generator import StaticSiteGenerator

    repo = Path(__file__).resolve().parent.parent
    StaticSiteGenerator(repo / "submission", tmp_path, repo / "catalog").generate()
    html = (tmp_path / "index.html").read_text(encoding="utf-8")
    blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)
    assert len(blocks) == 1
    assert len(json.loads(blocks[0])["dataset"]) == len(json.loads((tmp_path / "catalog.json").read_text())["datasets"])
