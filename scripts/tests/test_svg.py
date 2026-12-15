from PIL import Image
from hw101 import svg


def test_write_and_render_round_trip(tmp_path):
    s = tmp_path / "sq.svg"
    svg.write_svg(s, (0, 0, 10, 5), '<rect width="10" height="5" fill="#FF5A1F"/>', 400)
    text = s.read_text()
    assert 'viewBox="0 0 10 5"' in text and 'width="400"' in text and 'height="200"' in text
    p = tmp_path / "sq.png"
    svg.render_png(s, p, 100)
    im = Image.open(p).convert("RGBA")
    assert im.size == (100, 50)
    assert im.getpixel((50, 25)) == (255, 90, 31, 255)
