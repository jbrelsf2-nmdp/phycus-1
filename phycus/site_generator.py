"""
Static Site Generator - Generate searchable HTML table from HFX metadata.
"""

import hashlib
import json
import math
import re
import shutil
import sys
from datetime import datetime
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, select_autoescape

from phycus.catalog import build_catalog, load_sidecars
from phycus.designs import DESIGNS, ORIGINAL, add_picker, page_name, template_name
from phycus.jsonld import render_jsonld
from phycus.metadata_parser import HFXMetadataParser


def filesize(n: int | None) -> str:
    """Human-readable size; ``unknown`` when the sidecar has none."""
    if n is None:
        return "unknown"
    size = float(n)
    for unit in ("B", "KB", "MB", "GB"):
        if size < 1000 or unit == "GB":
            return f"{size:.0f} {unit}" if unit == "B" else f"{size:.1f} {unit}"
        size /= 1000
    return f"{n} B"


_NUMBER_WORDS = [
    "zero",
    "one",
    "two",
    "three",
    "four",
    "five",
    "six",
    "seven",
    "eight",
    "nine",
    "ten",
    "eleven",
    "twelve",
]


def slugify(text: str) -> str:
    """Lower-case ``text``, reduce every run of characters other than a-z and 0-9 to one hyphen."""
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def dataset_slug(dataset: dict) -> str:
    """URL-safe page name for one dataset, derived only from the dataset itself.

    The source is ``hfx_id`` without its ``urn:hfx:`` prefix, or the stem of ``hfx_file`` when there is
    no ``hfx_id``. The source is lower-cased and every run of other characters becomes one hyphen, so
    ``urn:hfx:nmdp:us-hla-untrimmed-v1.0.0:AAFA:A-C-B`` gives ``nmdp-us-hla-untrimmed-v1-0-0-aafa-a-c-b``.
    The slug does not depend on the other datasets, so a URL stays the same when datasets are added.
    """
    source = dataset.get("hfx_id") or Path(dataset.get("hfx_file") or "").stem
    return slugify(re.sub(r"^urn:hfx:", "", source, flags=re.IGNORECASE)) or "dataset"


def assign_slugs(datasets: list[dict]) -> list[str]:
    """One slug per dataset, in order. If two datasets give the same slug, each gets ``-<6 hex of SHA-1>``.

    The suffix hashes the raw ``hfx_id`` (or file name), so it does not depend on catalog order.
    """
    base = [dataset_slug(d) for d in datasets]
    slugs = []
    for d, b in zip(datasets, base, strict=True):
        if base.count(b) > 1:
            raw = d.get("hfx_id") or d.get("hfx_file") or ""
            b = f"{b}-{hashlib.sha1(raw.encode('utf-8')).hexdigest()[:6]}"
        slugs.append(b)
    if len(set(slugs)) != len(slugs):
        raise ValueError("dataset page names are not unique; hfx_id or hfx_file must differ")
    return slugs


def summary_sentence(d: dict) -> str:
    """One plain sentence built only from catalog fields. Missing fields are left out, never guessed."""
    loci = d.get("loci") or []
    nomenclature = d.get("nomenclature") or ""
    kind = "HLA " if ("HLA" in nomenclature or loci) else ""
    trimmed = {True: "Trimmed ", False: "Untrimmed "}.get(d.get("trimmed"), "")
    n = len(loci)
    locus = f"{_NUMBER_WORDS[n] if n < len(_NUMBER_WORDS) else n}-locus " if n else ""
    text = f"{trimmed}{locus}{kind}haplotype frequencies".strip()
    text = text[0].upper() + text[1:]
    who = d.get("population_name") or d.get("population")
    cohort = d.get("cohort_size")
    registry = (d.get("data_source") or "").lower().startswith("registry")
    people = "registry donors" if registry else "individuals"
    if cohort is not None and who:
        text += f" for {cohort:,} {who} {people}"
    elif cohort is not None:
        text += f" for {cohort:,} {people}"
    elif who:
        text += f" for the {who} population"
    if d.get("haplotypes") is not None:
        text += f": {d['haplotypes']:,} haplotypes"
    return text + "."


def cumulative_chart(qc: dict | None, width: int = 480, height: int = 240) -> dict | None:
    """Points for the cumulative-frequency chart (x: top k on a log scale, y: 0 to 1). ``None`` without data."""
    raw = (qc or {}).get("top_k_cumulative_frequency") or {}
    try:
        data = sorted((int(k), float(v)) for k, v in raw.items())
    except (TypeError, ValueError):
        return None
    if not data:
        return None
    left, right, top, bottom = 52, 14, 14, 40
    lo, hi = math.log10(data[0][0]), math.log10(data[-1][0])
    span = (hi - lo) or 1.0

    def xpos(k: int) -> float:
        return round(left + (width - left - right) * ((math.log10(k) - lo) / span if hi > lo else 0.5), 1)

    def ypos(v: float) -> float:
        return round(top + (height - top - bottom) * (1 - min(max(v, 0.0), 1.0)), 1)

    points = [{"k": k, "value": v, "x": xpos(k), "y": ypos(v)} for k, v in data]
    return {
        "width": width,
        "height": height,
        "left": left,
        "right": width - right,
        "top": top,
        "bottom": height - bottom,
        "points": points,
        "path": " ".join(f"{p['x']},{p['y']}" for p in points),
        "yticks": [{"label": f"{t:.0%}", "y": ypos(t)} for t in (0, 0.25, 0.5, 0.75, 1)],
    }


class StaticSiteGenerator:
    """Generate static HTML site from HFX metadata."""

    def __init__(
        self,
        submission_dir: Path | str = "submission",
        output_dir: Path | str = "docs",
        catalog_dir: Path | str = "catalog",
        design: str = ORIGINAL,
        design_picker: bool = False,
    ):
        """Initialize site generator.

        Args:
            submission_dir: Directory containing HFX metadata files
            output_dir: Directory where HTML will be generated
            catalog_dir: Directory holding ``sidecars/`` (archive information per release)
            design: Design rendered as ``index.html`` (see :mod:`phycus.designs`)
            design_picker: Also write every other design to ``index-<key>.html`` and add a
                "Design" menu to each page. Off by default, so the default build is unchanged.
        """
        template_name(design)  # validates the key
        self.design = design
        self.design_picker = design_picker
        self.catalog_dir = Path(catalog_dir)
        self.submission_dir = Path(submission_dir)
        self.output_dir = Path(output_dir)
        self.parser = HFXMetadataParser(submission_dir)

        # Set up Jinja2 environment
        template_dir = Path(__file__).parent / "templates"
        self.env = Environment(
            loader=FileSystemLoader(template_dir),
            autoescape=select_autoescape(["html", "xml"]),
        )
        self.env.filters["filesize"] = filesize

    def generate(self) -> None:
        """Generate static HTML site from all metadata files."""
        # Parse all metadata
        metadata_list = self.parser.parse_all()
        for item in self.parser.invalid:
            print(f"INVALID {item}", file=sys.stderr)
        for message in self.parser.duplicates:
            print(f"DUPLICATE {message}", file=sys.stderr)

        catalog = build_catalog(metadata_list, load_sidecars(self.catalog_dir))
        for message in catalog["warnings"]:
            print(f"WARNING {message}", file=sys.stderr)

        # Page names are only needed for rendering. They are not added to catalog.json.
        slugs = assign_slugs(catalog["datasets"])
        view = {**catalog, "datasets": [{**d, "slug": s} for d, s in zip(catalog["datasets"], slugs, strict=True)]}
        now = datetime.now().strftime("%Y-%m-%d %H:%M")
        jsonld = render_jsonld(catalog)

        def render_design(key: str) -> str:
            html = self.env.get_template(template_name(key)).render(catalog=view, jsonld=jsonld, now=now)
            return add_picker(html, key, self.design) if self.design_picker else html

        # Create output directory if needed
        self.output_dir.mkdir(parents=True, exist_ok=True)

        # Everything is linked relatively, so the site works under a Pages path prefix.
        (self.output_dir / "index.html").write_text(render_design(self.design), encoding="utf-8")
        if self.design_picker:
            for key in DESIGNS:
                if key != self.design:
                    (self.output_dir / page_name(key, self.design)).write_text(render_design(key), encoding="utf-8")
        (self.output_dir / "catalog.json").write_text(
            json.dumps(catalog, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
        )
        # The shared SIP stylesheet ships next to index.html (linked relatively).
        shutil.copyfile(Path(__file__).parent / "static" / "sip.css", self.output_dir / "sip.css")
        hfx_dir = self.output_dir / "hfx"
        hfx_dir.mkdir(exist_ok=True)
        for dataset in catalog["datasets"]:
            shutil.copyfile(self.submission_dir / dataset["hfx_file"], hfx_dir / dataset["hfx_file"])

        page = self.env.get_template("dataset.html")
        pages_dir = self.output_dir / "datasets"
        pages_dir.mkdir(exist_ok=True)
        for d in view["datasets"]:
            html = page.render(
                d=d,
                summary=summary_sentence(d),
                chart=cumulative_chart(d.get("qc")),
                collection=next((c for c in catalog["collections"] if c["id"] == d["collection"]), None),
                now=now,
            )
            (pages_dir / f"{d['slug']}.html").write_text(html, encoding="utf-8")

        print(
            f"Generated {self.output_dir / 'index.html'} and catalog.json ({len(catalog['datasets'])} datasets, {len(slugs)} dataset pages)"
        )
