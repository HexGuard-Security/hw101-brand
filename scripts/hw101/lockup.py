"""Lockups: the mark with the HW101 wordmark, measured from the HWDOJO lockups.

Units are the mark's 100-unit box. HWDOJO's horizontal lockup puts the
wordmark's ink 26.11 units right of the hexagon (x 122.11), cap height
50.867, baseline 64.345, and the sub-line at cap height 9.07, baseline
86.419. The stacked lockup puts the wordmark baseline at 166.564 and the
sub-line baseline at 188.638.
"""
from pathlib import Path

from . import fonts, mark
from .palette_base import INK, BONE, SIGNAL, STONE_DARK, STONE_LIGHT, WHITE

ROOT = Path(__file__).resolve().parents[2]
WORD = "HW101"
TAGLINE = "THE HARDWARE HACKING COMMUNITY"
WORD_CAP = 50.867
SUB_CAP = 9.07
SUB_TRACK = 0.3
WORD_X = 122.11
PAD = 8

COLORWAYS = {
    "color-on-light": (SIGNAL, INK, STONE_DARK),
    "color-on-dark": (SIGNAL, BONE, STONE_LIGHT),
    "black": (INK, INK, INK),
    "white": (WHITE, WHITE, WHITE),
}

Box = tuple[float, float, float, float]


def _fonts():
    return fonts.ensure_fonts(ROOT / "fonts")


def _text(text: str, font: Path, cap: float, track: float = 0):
    """(d, ink_left, ink_right, size) for text whose cap height is `cap`."""
    _, _, cap_at_100 = fonts.text_path(text, font, 100)
    size = 100 * cap / cap_at_100
    d, _, _ = fonts.text_path(text, font, size, track)
    left, right = fonts.ink_x(font, text, size, track)
    return d, left, right


def _place(d: str, x: float, y: float, fill: str) -> str:
    return f'<path transform="translate({x:.3f} {y:.3f})" d="{d}" fill="{fill}"/>'


def mark_path(fill: str) -> str:
    return f'<path fill-rule="evenodd" d="{mark.mark_d()}" fill="{fill}"/>'


def horizontal(colorway: str, tagline: bool) -> tuple[Box, str]:
    f = _fonts()
    m, w, s = COLORWAYS[colorway]
    wd, wl, wr = _text(WORD, f["display"], WORD_CAP)
    base = 64.345 if tagline else 50 + WORD_CAP / 2
    body = mark_path(m) + _place(wd, WORD_X - wl, base, w)
    right = WORD_X - wl + wr
    if tagline:
        sd, sl, sr = _text(TAGLINE, f["mono500"], SUB_CAP, SUB_TRACK)
        body += _place(sd, WORD_X - sl, 86.419, s)
        right = max(right, WORD_X - sl + sr)
    return (-4, 2.2, right + PAD + 4, 95.6), body


def stacked(colorway: str, tagline: bool) -> tuple[Box, str]:
    f = _fonts()
    m, w, s = COLORWAYS[colorway]
    wd, wl, wr = _text(WORD, f["display"], WORD_CAP)
    parts = [(wd, wl, wr, 166.564, w)]
    if tagline:
        sd, sl, sr = _text(TAGLINE, f["mono500"], SUB_CAP, SUB_TRACK)
        parts.append((sd, sl, sr, 188.638, s))
    width = max(100, *(r - l for _, l, r, _, _ in parts))
    cx = width / 2
    body = f'<g transform="translate({cx - 50:.2f} 0)">{mark_path(m)}</g>'
    for d, l, r, base, fill in parts:
        body += _place(d, cx - (l + r) / 2, base, fill)
    bottom = parts[-1][3] + PAD
    return (-PAD, 2.2, width + 2 * PAD, bottom - 2.2), body


def app_icon(tile: str, fg: str) -> tuple[Box, str]:
    return (0, 0, 100, 100), (
        f'<rect width="100" height="100" fill="{tile}"/>'
        f'<g transform="translate(19 19) scale(0.62)">{mark_path(fg)}</g>'
    )
