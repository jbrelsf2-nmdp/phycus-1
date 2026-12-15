"""
CLI for phycus - generate static HFX index site.
"""

import argparse
from pathlib import Path

from phycus.designs import DESIGNS, ORIGINAL
from phycus.site_generator import StaticSiteGenerator


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description="Generate searchable static HFX index site",
    )
    parser.add_argument(
        "--submission-dir",
        type=Path,
        default="submission",
        help="Directory containing HFX metadata files (default: submission)",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default="docs",
        help="Output directory for generated HTML (default: docs)",
    )

    parser.add_argument(
        "--catalog-dir",
        type=Path,
        default="catalog",
        help="Directory with sidecars/ (archive information per release) (default: catalog)",
    )
    parser.add_argument(
        "--design",
        choices=list(DESIGNS),
        default=ORIGINAL,
        help="Design rendered as index.html (default: original)",
    )
    parser.add_argument(
        "--design-picker",
        action="store_true",
        help="Also build every other design as index-<design>.html, with a Design menu on each page",
    )

    args = parser.parse_args()

    generator = StaticSiteGenerator(
        submission_dir=args.submission_dir,
        output_dir=args.output_dir,
        catalog_dir=args.catalog_dir,
        design=args.design,
        design_picker=args.design_picker,
    )
    generator.generate()


if __name__ == "__main__":
    main()
