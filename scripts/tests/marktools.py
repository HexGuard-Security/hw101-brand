"""Rasterise a mark path for tests. 1 unit = SCALE px; y origin at 6.2."""
import numpy as np
from PIL import Image, ImageDraw
from hw101 import svg

SCALE = 4
VB = (0, 6.2, 100, 87.6)
HEX = [(4, 50), (27, 10.2), (73, 10.2), (96, 50), (73, 89.8), (27, 89.8)]


def render(d: str, tmp_path, width: int = 400) -> np.ndarray:
    s = tmp_path / "m.svg"
    svg.write_svg(s, VB, f'<path fill-rule="evenodd" d="{d}" fill="#000"/>', width)
    p = tmp_path / "m.png"
    svg.render_png(s, p, width)
    return np.array(Image.open(p).convert("RGBA"))[:, :, 3] >= 128


def hex_mask(inset_px: int = 0) -> np.ndarray:
    from scipy import ndimage
    w, h = round(100 * SCALE), round(87.6 * SCALE)
    im = Image.new("1", (w, h), 0)
    ImageDraw.Draw(im).polygon([(x * SCALE, (y - 6.2) * SCALE) for x, y in HEX], fill=1)
    m = np.array(im)
    return ndimage.distance_transform_edt(m) > inset_px if inset_px else m
