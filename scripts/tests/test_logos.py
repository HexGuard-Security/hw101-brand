import re

import pytest
from PIL import Image

import build
from hw101 import lockup

COLORWAYS = ["color-on-light", "color-on-dark", "black", "white"]
MARKS = ["signal", "black", "white", "bone"]
ALLOWED = {"svg", "g", "path", "rect", "polygon"}


@pytest.fixture(scope="module")
def out(tmp_path_factory):
    d = tmp_path_factory.mktemp("kit")
    build.build_logos(d)
    return d


def expected_svgs():
    names = [f"hw101-mark-{m}" for m in MARKS] + ["hw101-app-icon-dark", "hw101-app-icon-signal"]
    for shape in ("horizontal", "stacked"):
        for tag in ("", "-tagline"):
            names += [f"hw101-lockup-{shape}{tag}-{c}" for c in COLORWAYS]
    return names


def test_logo_file_set(out):
    svgs = {p.stem for p in (out / "logo/svg").glob("*.svg")}
    assert svgs == set(expected_svgs())
    pngs = {p.name for p in (out / "logo/png").glob("*.png")}
    want = set()
    for n in expected_svgs():
        sizes = (1000, 2000, 4000) if "lockup" in n else (512, 1024, 2048)
        want |= {f"{n}-{w}w.png" for w in sizes}
    assert pngs == want
    im = Image.open(out / "logo/png/hw101-lockup-horizontal-color-on-dark-1000w.png")
    assert im.width == 1000 and im.mode == "RGBA"


def test_svgs_are_fonts_free(out):
    for p in (out / "logo/svg").glob("*.svg"):
        tags = set(re.findall(r"<([a-zA-Z]+)", p.read_text()))
        assert tags <= ALLOWED, p.name
        assert "href" not in p.read_text()


def test_wordmark_height_ratio_matches_hwdojo():
    # HWDOJO: cap height 64.345 - 13.478 = 50.867 for a 79.6-unit-tall hexagon
    assert lockup.WORD_CAP / 79.6 == pytest.approx(50.867 / 79.6, rel=0.02)


def test_colorways_use_family_colours(out):
    fills = lambda n: re.findall(r'fill="(#[0-9A-F]{6})"', (out / f"logo/svg/{n}.svg").read_text())
    assert fills("hw101-lockup-horizontal-tagline-color-on-dark") == ["#FF5A1F", "#EDE9E1", "#A39C90"]
    assert fills("hw101-lockup-horizontal-tagline-color-on-light") == ["#FF5A1F", "#121212", "#4D4840"]
    assert set(fills("hw101-lockup-stacked-black")) == {"#121212"}
    assert fills("hw101-app-icon-dark") == ["#000000", "#FF5A1F"]
