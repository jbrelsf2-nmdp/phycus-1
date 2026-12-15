"""Alternative visual designs for the catalog page, and the design picker.

Each design is a complete Jinja template in ``templates/designs/<key>.html`` rendered with the same
context as ``templates/index.html`` (``catalog``, ``jsonld``, ``now``). The default build is
unchanged: only ``index.html`` is written. With the picker enabled, every design is also written to
``index-<key>.html`` and each page gets a small "Design" menu to switch between them. The designs
were proposed during the 2026-12 site redesign; see ``design/README.md``.
"""

from __future__ import annotations

from html import escape

ORIGINAL = "original"

# Order shown in the picker. Key -> label.
DESIGNS: dict[str, str] = {
    ORIGINAL: "SIP style (current main, #26)",
    "banyan": "Banyan",
    "ripe-fig": "Ripe Fig",
    "canopy": "Canopy",
    "night-forest": "Night Forest",
    "herbarium": "Herbarium",
    "aerial-roots": "Aerial Roots",
    "fig-wasp": "Fig & Wasp",
    "terracotta-sycamore": "Sycamore Fig",
    "strangler-network": "Strangler Network",
    "high-contrast-ink": "Ink & Leaf",
}


def template_name(key: str) -> str:
    """Jinja template for a design key."""
    if key not in DESIGNS:
        raise ValueError(f"Unknown design {key!r}; choose one of: {', '.join(DESIGNS)}")
    return "index.html" if key == ORIGINAL else f"designs/{key}.html"


def page_name(key: str, default: str = ORIGINAL) -> str:
    """Output file for a design: the default design is ``index.html``, others ``index-<key>.html``."""
    return "index.html" if key == default else f"index-{key}.html"


def picker_html(current: str, default: str = ORIGINAL) -> str:
    """Self-contained design menu, placed before ``</body>``.

    It uses its own colors so it stays readable on every design, is hidden when printing, and
    works without JavaScript as a list of links (the select is progressive enhancement).
    """
    options = []
    links = []
    for key, label in DESIGNS.items():
        target = page_name(key, default)
        sel = " selected" if key == current else ""
        options.append(f'<option value="{escape(target)}"{sel}>{escape(label)}</option>')
        links.append(f'<a href="{escape(target)}">{escape(label)}</a>')
    return f"""
<div class="dp-picker" role="region" aria-label="Design picker">
  <label for="dp-select">Design</label>
  <select id="dp-select" onchange="location.href=this.value">{"".join(options)}</select>
  <noscript><span class="dp-links">{" · ".join(links)}</span></noscript>
</div>
<style>
  .dp-picker {{ position:fixed; right:16px; bottom:16px; z-index:2147483000; display:flex; align-items:center; gap:8px;
    background:#ffffff; color:#1a1a1a; border:1px solid #9a9a9a; border-radius:10px; padding:8px 10px;
    box-shadow:0 4px 16px rgba(0,0,0,.25); font:600 13px/1.2 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Arial,sans-serif; }}
  .dp-picker label {{ color:#1a1a1a; }}
  .dp-picker select {{ font:inherit; font-weight:500; color:#1a1a1a; background:#fff; border:1px solid #767676; border-radius:6px; padding:4px 6px; }}
  .dp-picker select:focus-visible {{ outline:3px solid #1a5fb4; outline-offset:2px; }}
  .dp-picker a {{ color:#1a5fb4; }}
  @media print {{ .dp-picker {{ display:none !important; }} }}
</style>
"""


def add_picker(html: str, current: str, default: str = ORIGINAL) -> str:
    """Insert the picker before the last ``</body>``."""
    i = html.rfind("</body>")
    if i < 0:
        return html + picker_html(current, default)
    return html[:i] + picker_html(current, default) + html[i:]
