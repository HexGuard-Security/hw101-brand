from PIL import Image

import build


def test_brand_sheet_size(tmp_path):
    build.build_sheet(tmp_path)
    im = Image.open(tmp_path / "guidelines/hw101-brand-sheet@2x.png")
    assert im.size == (2560, 1480)
    assert im.convert("RGB").getpixel((5, 5)) == (0xED, 0xE9, 0xE1)
