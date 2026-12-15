import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import contrast_audit as ca  # noqa: E402


def test_black_white_is_21():
    assert ca.contrast_ratio("#000", "#fff") == 21.0
    assert ca.contrast_ratio("#ffffff", "#000000") == 21.0


def test_777_on_white():
    assert abs(ca.contrast_ratio("#777777", "#ffffff") - 4.48) < 0.01


def test_same_color_is_1():
    assert ca.contrast_ratio("#abc", "#aabbcc") == 1.0


def test_extract_and_gradient_stops():
    html = ":root{--ink:#111;--hdr-bg:linear-gradient(160deg,#1f3d2b 0%,#2c5a3c 100%);--x:rgba(1,2,3,.2);}"
    v = ca.extract_root_vars(html)
    assert ca.hex_stops(v["hdr-bg"]) == ["#1f3d2b", "#2c5a3c"]
    assert ca.hex_stops(v["x"]) == []


def test_audit_gradient_rows_and_missing():
    v = {"hdr-ink": "#ffffff", "hdr-bg": "linear-gradient(#000000,#333333)"}
    rows = ca.audit(v, [{"name": "h", "fg": "hdr-ink", "bg": "hdr-bg"}, {"name": "m", "fg": "nope", "bg": "hdr-bg"}])
    assert len(rows) == 3 and rows[0]["aaa"] and rows[2]["missing"]


def test_suggest_passes_and_keeps_hue():
    s = ca.suggest("#777777", "#ffffff")
    assert ca.contrast_ratio(s, "#ffffff") >= 4.5
    s2 = ca.suggest("#c99a2e", "#ffffff")
    assert ca.contrast_ratio(s2, "#ffffff") >= 4.5


def test_json_pairs_and_markdown(tmp_path):
    p = tmp_path / "t.html"
    p.write_text(":root{--a:#777777;--b:#ffffff;}")
    pairs = tmp_path / "p.json"
    pairs.write_text(json.dumps([{"name": "a/b", "fg": "--a", "bg": "b"}]))
    rows = ca.audit(ca.extract_root_vars(p.read_text()), json.loads(pairs.read_text()))
    md = ca.render_markdown(rows)
    assert "| a/b |" in md and "FAIL" in md and "PASS" in md
    assert ca.main([str(p), "--pairs", str(pairs)]) == 1
