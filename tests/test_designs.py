import json
import re

import pytest
from test_metadata_parser import doc, write_hfx

from phycus.designs import DESIGNS, ORIGINAL, add_picker, page_name, template_name
from phycus.site_generator import StaticSiteGenerator


def build(tmp_path, **kwargs):
    sub = tmp_path / "sub"
    sub.mkdir()
    write_hfx(sub / "f0.hfx", doc())
    out = tmp_path / "out"
    StaticSiteGenerator(sub, out, tmp_path / "nocatalog", **kwargs).generate()
    return out


def test_default_build_is_unchanged(tmp_path):
    out = build(tmp_path)
    assert not list(out.glob("index-*.html"))
    assert "dp-picker" not in (out / "index.html").read_text(encoding="utf-8")


def test_every_design_template_exists():
    for key in DESIGNS:
        assert template_name(key)
    with pytest.raises(ValueError):
        template_name("no-such-design")


@pytest.mark.parametrize("key", list(DESIGNS))
def test_each_design_renders_the_catalog(tmp_path, key):
    out = build(tmp_path, design=key)
    html = (out / "index.html").read_text(encoding="utf-8")
    assert "{{" not in html and "{%" not in html
    assert html.count('class="row"') == 1  # the one submission
    assert 'href="datasets/' in html  # link to the dataset page
    block = re.search(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)
    assert block and json.loads(block.group(1))["@type"] == "DataCatalog"


def test_picker_builds_all_designs_and_links_them(tmp_path):
    out = build(tmp_path, design_picker=True)
    pages = {key: out / page_name(key) for key in DESIGNS}
    assert all(p.exists() for p in pages.values())
    for key, path in pages.items():
        html = path.read_text(encoding="utf-8")
        assert html.count('class="dp-picker"') == 1
        selected = re.search(r'<option value="([^"]+)" selected>', html)
        assert selected and selected.group(1) == page_name(key)
        for other in DESIGNS:
            assert f'value="{page_name(other)}"' in html


def test_picker_with_another_default(tmp_path):
    out = build(tmp_path, design="canopy", design_picker=True)
    assert "Canopy" in (out / "index.html").read_text(encoding="utf-8")
    assert (out / "index-original.html").exists()
    assert not (out / "index-canopy.html").exists()


def test_add_picker_goes_before_body_end():
    html = add_picker("<html><body><p>x</p></body></html>", ORIGINAL)
    assert html.index("dp-picker") < html.rindex("</body>")
