"""schema.org JSON-LD (DataCatalog + Dataset) built from catalog.json fields only.

Follows Google's Dataset structured-data guidelines. Unknown values are omitted,
never invented.
"""

import json
from typing import Any

CONTEXT = "https://schema.org/"
DOI_PREFIX = "https://doi.org/"
CATALOG_NAME = "PHYCUS HFX catalog"
MIN_DESCRIPTION = 50
MAX_DESCRIPTION = 5000
MIME_BY_SUFFIX = {".gz": "application/gzip"}


def _clean(value: Any) -> Any:
    """Recursively drop None, empty strings, empty lists and empty dicts."""
    if isinstance(value, dict):
        out = {k: _clean(v) for k, v in value.items()}
        return {k: v for k, v in out.items() if v not in (None, "", [], {})}
    if isinstance(value, list):
        out = [_clean(v) for v in value]
        return [v for v in out if v not in (None, "", [], {})]
    return value


def _doi_url(doi: str | None) -> str | None:
    if not doi:
        return None
    return doi if doi.startswith("http") else DOI_PREFIX + doi


def _join(items: list[str]) -> str:
    return ", ".join(items)


def _name(ds: dict, collection: dict | None) -> str:
    pop = ds.get("population_name") or ds.get("population") or "unnamed population"
    label = f"{pop} ({ds['population']})" if ds.get("population") and ds.get("population_name") else pop
    if collection and collection.get("title"):
        return f"{collection['title']} [{label}]"
    return f"HFX haplotype frequencies: {label}"


def _description(ds: dict, collection: dict | None) -> str:
    pop = ds.get("population_name") or ds.get("population") or "an unnamed population"
    parts = [f"Haplotype frequency estimates for {pop}"]
    if ds.get("species"):
        parts[0] += f" ({ds['species']})"
    parts[0] += "."
    if ds.get("cohort_size") is not None:
        parts.append(f"Estimated from a cohort of {ds['cohort_size']:,} individuals.")
    if ds.get("haplotypes") is not None:
        parts.append(f"The dataset lists {ds['haplotypes']:,} haplotypes.")
    if ds.get("loci"):
        parts.append(f"Loci: {_join(ds['loci'])}.")
    if ds.get("method"):
        parts.append(f"Method: {ds['method']}.")
    if ds.get("data_source"):
        parts.append(f"Data source: {ds['data_source']}.")
    if ds.get("nomenclature"):
        parts.append(f"Nomenclature: {ds['nomenclature']}.")
    if collection and collection.get("title"):
        parts.append(f"Part of the collection: {collection['title']}.")
    parts.append("Described by an HFX (haplotype frequency exchange) metadata file listed in the PHYCUS catalog.")
    return " ".join(parts)[:MAX_DESCRIPTION]


def _license(ds: dict) -> str | None:
    data = (ds.get("license") or {}).get("data") or {}
    return data.get("url")


def _creator(ds: dict) -> dict | None:
    prod = ds.get("producer") or {}
    org = prod.get("organisation")
    person = prod.get("name")
    if org:
        return {"@type": "Organization", "name": org}
    if person:
        return {"@type": "Person", "name": person}
    return None


def _distribution(ds: dict, site_url: str | None) -> list[dict]:
    dist: list[dict] = []
    freq = (ds.get("downloads") or {}).get("frequency_data") or {}
    if freq.get("url"):
        fname = freq.get("file") or ""
        mime = next((m for s, m in MIME_BY_SUFFIX.items() if fname.endswith(s)), None)
        dist.append(
            {
                "@type": "DataDownload",
                "name": fname or None,
                "contentUrl": freq["url"],
                "encodingFormat": mime,
                "contentSize": f"{freq['bytes']} B" if freq.get("bytes") is not None else None,
                "sha256": freq.get("sha256"),
            }
        )
    hfx = (ds.get("downloads") or {}).get("hfx_url")
    if hfx and site_url:
        dist.append(
            {
                "@type": "DataDownload",
                "name": ds.get("hfx_file"),
                "contentUrl": site_url.rstrip("/") + "/" + hfx,
                "encodingFormat": "application/json",
            }
        )
    return dist


def build_jsonld(catalog: dict, site_url: str | None = None) -> dict:
    """Return a schema.org DataCatalog whose ``dataset`` list holds one Dataset each."""
    collections = {c["id"]: c for c in catalog.get("collections", [])}
    catalog_node: dict[str, Any] = {
        "@type": "DataCatalog",
        "name": CATALOG_NAME,
        "description": (
            "Catalog of population haplotype frequency datasets described with HFX metadata. "
            + (catalog.get("license_notice") or "")
        ).strip(),
        "url": site_url,
        "sameAs": catalog.get("communities"),
    }
    datasets = []
    for ds in catalog.get("datasets", []):
        ident = ds.get("identifiers") or {}
        downloads = ds.get("downloads") or {}
        collection = collections.get(ds.get("collection"))
        node = {
            "@type": "Dataset",
            "name": _name(ds, collection),
            "description": _description(ds, collection),
            "identifier": _doi_url(ident.get("data_doi")),
            "url": downloads.get("zenodo_record"),
            "version": collection.get("version") if collection else None,
            "datePublished": collection.get("publication_date") if collection else None,
            "license": _license(ds),
            "creator": _creator(ds),
            "citation": _doi_url(ident.get("publication_doi")) or ds.get("citation"),
            "isAccessibleForFree": True if downloads.get("frequency_data", {}).get("url") else None,
            "includedInDataCatalog": {"@type": "DataCatalog", "name": CATALOG_NAME, "url": site_url},
            "distribution": _distribution(ds, site_url),
            "variableMeasured": "Haplotype frequency" if ds.get("haplotypes") is not None else None,
        }
        datasets.append(node)
    catalog_node["dataset"] = datasets
    return _clean({"@context": CONTEXT} | catalog_node)


def render_jsonld(catalog: dict, site_url: str | None = None) -> str:
    """Serialize for a ``<script type="application/ld+json">`` block (no raw ``</``, ``<!--``)."""
    text = json.dumps(build_jsonld(catalog, site_url), indent=2, ensure_ascii=False)
    return text.replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026")
