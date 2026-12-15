"""Render the mark variants side by side with the sibling marks, for choosing."""
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from hw101 import fonts, mark, svg  # noqa: E402

VB = (0, 6.2, 100, 87.6)
VOID, BONE, SIGNAL, INK, STONE = "#000000", "#EDE9E1", "#FF5A1F", "#121212", "#A39C90"
SIBLINGS = {
    "HEXGUARD": ROOT.parent / "hexguard-brand/logo/svg/hexguard-mark-signal.svg",
    "HWDOJO": ROOT.parent.parent / "hwdojo/hwdojo-brand/logo/svg/hwdojo-mark-signal.svg",
}


def mark_png(d: str, color: str, width: int, tmp: Path) -> Image.Image:
    s = tmp / f"m{width}{color[1:]}.svg"
    svg.write_svg(s, VB, f'<path fill-rule="evenodd" d="{d}" fill="{color}"/>', width)
    p = s.with_suffix(".png")
    svg.render_png(s, p, width)
    return Image.open(p).convert("RGBA")


def file_png(src: Path, color: str, width: int, tmp: Path) -> Image.Image:
    s = tmp / f"{src.stem}{color[1:]}.svg"
    s.write_text(src.read_text().replace("#FF5A1F", color))
    p = s.with_suffix(".png")
    svg.render_png(s, p, width)
    return Image.open(p).convert("RGBA")


def main(out: Path) -> None:
    f = fonts.ensure_fonts(ROOT / "fonts")
    label = ImageFont.truetype(str(f["mono500"]), 22)
    tmp = Path(tempfile.mkdtemp())
    rows = [(f"VARIANT {k.upper()}", lambda c, w, k=k: mark_png(mark.VARIANTS[k], c, w, tmp)) for k in mark.VARIANTS]
    rows += [(name, lambda c, w, p=p: file_png(p, c, w, tmp)) for name, p in SIBLINGS.items()]
    W, RH = 2400, 300
    sheet = Image.new("RGB", (W, RH * len(rows) + 80), BONE)
    draw = ImageDraw.Draw(sheet)
    draw.text((40, 30), "HW101 MARK: PICK ONE   ·   SIZES 220 / 64 / 32 / 16 + 16 PX ZOOMED ×6", font=label, fill=INK)
    for i, (name, make) in enumerate(rows):
        y0 = 80 + i * RH
        for half, (bg, fg) in enumerate([(VOID, SIGNAL), (BONE, INK)]):
            x0 = half * W // 2
            draw.rectangle([x0, y0, x0 + W // 2 - 1, y0 + RH - 1], fill=bg, outline=INK)
            draw.text((x0 + 20, y0 + 14), name, font=label, fill=STONE if bg == VOID else "#4D4840")
            x = x0 + 30
            for w in (220, 64, 32, 16):
                im = make(fg, w)
                sheet.paste(im, (x, y0 + 60 + (200 - im.height) // 2), im)
                x += w + 40
            z = make(fg, 16)
            z = z.resize((z.width * 6, z.height * 6), Image.NEAREST)
            sheet.paste(z, (x + 20, y0 + 60 + (200 - z.height) // 2), z)
    sheet.save(out)
    print(out)


if __name__ == "__main__":
    main(Path(sys.argv[1]))
