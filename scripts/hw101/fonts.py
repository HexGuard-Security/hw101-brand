"""Fetch the brand fonts and turn text into SVG path outlines."""
from pathlib import Path
from urllib.parse import quote
from urllib.request import urlopen

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

BASE = "https://github.com/google/fonts/raw/main/ofl/"
SOURCES = {
    "archivo-var": "archivo/Archivo[wdth,wght].ttf",
    "mono400": "ibmplexmono/IBMPlexMono-Regular.ttf",
    "mono500": "ibmplexmono/IBMPlexMono-Medium.ttf",
    "sans-var": "ibmplexsans/IBMPlexSans[wdth,wght].ttf",
}


def _fetch(root: Path, key: str) -> Path:
    rel = SOURCES[key]
    dest = root / Path(rel).name
    if not dest.exists():
        root.mkdir(parents=True, exist_ok=True)
        with urlopen(BASE + quote(rel)) as r:
            dest.write_bytes(r.read())
    return dest


def _instance(src: Path, dest: Path, axes: dict) -> Path:
    if not dest.exists():
        font = TTFont(src)
        instancer.instantiateVariableFont(font, axes, inplace=True)
        font.save(dest)
    return dest


def instance_display(root: Path, wdth: float = 75, wght: float = 800) -> Path:
    src = _fetch(root, "archivo-var")
    return _instance(src, root / f"Archivo-wdth{wdth:g}-wght{wght:g}.ttf", {"wdth": wdth, "wght": wght})


def instance_sans(root: Path, wght: float = 400) -> Path:
    src = _fetch(root, "sans-var")
    font = TTFont(src)
    axes = {"wght": wght}
    if "wdth" in [a.axisTag for a in font["fvar"].axes]:
        axes["wdth"] = 100
    return _instance(src, root / f"IBMPlexSans-wght{wght:g}.ttf", axes)


def ensure_fonts(root: Path) -> dict[str, Path]:
    return {
        "display": instance_display(root),
        "mono400": _fetch(root, "mono400"),
        "mono500": _fetch(root, "mono500"),
        "sans": instance_sans(root),
    }


_cache: dict[Path, TTFont] = {}


def _font(path: Path) -> TTFont:
    if path not in _cache:
        _cache[path] = TTFont(path)
    return _cache[path]


def text_path(text: str, font: Path, size: float, tracking_em: float = 0) -> tuple[str, float, float]:
    """Outline `text` with its baseline at y=0 and left edge at x=0.

    Returns (path d, advance width, cap height) in user units.
    """
    f = _font(font)
    scale = size / f["head"].unitsPerEm
    cmap = f.getBestCmap()
    gs = f.getGlyphSet()
    hmtx = f["hmtx"]
    pen = SVGPathPen(gs, ntos=lambda v: f"{v:.3f}".rstrip("0").rstrip("."))
    x = 0.0
    for i, ch in enumerate(text):
        name = cmap[ord(ch)]
        gs[name].draw(TransformPen(pen, (scale, 0, 0, -scale, x, 0)))
        x += hmtx[name][0] * scale
        if i < len(text) - 1:
            x += tracking_em * size
    cap = f["OS/2"].sCapHeight * scale
    return pen.getCommands(), x, cap


def ink_x(font: Path, text: str, size: float, tracking_em: float = 0) -> tuple[float, float]:
    """Left and right x of the inked outline of `text` as placed by text_path."""
    from fontTools.pens.boundsPen import BoundsPen

    f = _font(font)
    scale = size / f["head"].unitsPerEm
    cmap, gs, hmtx = f.getBestCmap(), f.getGlyphSet(), f["hmtx"]
    pen = BoundsPen(gs)
    x = 0.0
    for i, ch in enumerate(text):
        name = cmap[ord(ch)]
        gs[name].draw(TransformPen(pen, (scale, 0, 0, scale, x, 0)))
        x += hmtx[name][0] * scale + (tracking_em * size if i < len(text) - 1 else 0)
    return pen.bounds[0], pen.bounds[2]
