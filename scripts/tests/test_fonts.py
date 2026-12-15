import pytest
from conftest import ROOT
from hw101 import fonts

FONT_DIR = ROOT / "fonts"


@pytest.fixture(scope="module")
def f():
    return fonts.ensure_fonts(FONT_DIR)


def test_ensure_fonts_returns_all_four(f):
    assert set(f) == {"display", "mono400", "mono500", "sans"}
    assert all(p.exists() for p in f.values())


def test_text_path_width_scales_with_size(f):
    _, w100, _ = fonts.text_path("HW101", f["display"], 100)
    _, w200, _ = fonts.text_path("HW101", f["display"], 200)
    assert w200 == pytest.approx(2 * w100, abs=0.01)


def test_tracking_adds_width(f):
    _, w0, _ = fonts.text_path("HW101", f["mono500"], 100)
    _, wt, _ = fonts.text_path("HW101", f["mono500"], 100, tracking_em=0.3)
    assert wt - w0 == pytest.approx(4 * 0.3 * 100, abs=0.01)


def test_display_font_is_condensed(f):
    wide = fonts.instance_display(FONT_DIR, wdth=100)
    _, w_condensed, _ = fonts.text_path("HW101", f["display"], 100)
    _, w_wide, _ = fonts.text_path("HW101", wide, 100)
    assert w_condensed < 0.8 * w_wide


def test_text_path_is_nonempty_path(f):
    d, _, cap = fonts.text_path("HW101", f["display"], 100)
    assert d.startswith("M") and cap > 50


def test_ink_bounds_start_after_side_bearing(f):
    left, right = fonts.ink_x(f["display"], "HW101", 100)
    _, w, _ = fonts.text_path("HW101", f["display"], 100)
    assert 0 < left < 10 and w - 10 < right <= w
