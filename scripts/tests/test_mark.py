import numpy as np
import pytest
from scipy import ndimage
from hw101 import mark
from marktools import SCALE, hex_mask, render

VARIANTS = ["a", "b", "c"]


@pytest.mark.parametrize("v", VARIANTS)
def test_mark_is_one_piece(v, tmp_path):
    filled = render(mark.VARIANTS[v], tmp_path)
    _, n = ndimage.label(filled)
    assert n == 1


@pytest.mark.parametrize("v", VARIANTS)
def test_cuts_keep_edge_margin(v, tmp_path):
    filled = render(mark.VARIANTS[v], tmp_path)
    cut = hex_mask(inset_px=2) & ~filled  # ignore the anti-aliased rim
    outside_safe = cut & ~hex_mask(inset_px=4 * SCALE)
    if v in mark.BOTTOM_EXITS:
        outside_safe[round((80 - 6.2) * SCALE):, :] = False
    assert outside_safe.sum() < 20  # anti-aliasing slack


@pytest.mark.parametrize("v", VARIANTS)
def test_mark_holds_at_16px(v, tmp_path):
    filled = render(mark.VARIANTS[v], tmp_path, width=16)
    row = filled[filled.shape[0] // 2 + 1]
    inside = np.flatnonzero(row)
    span = row[inside[0]: inside[-1] + 1]
    gaps = np.flatnonzero(np.diff(span.astype(int)) == -1)
    assert len(gaps) >= 3


@pytest.mark.parametrize("v", VARIANTS)
def test_upright_width_is_9(v, tmp_path):
    filled = render(mark.VARIANTS[v], tmp_path)
    row = filled[round((60 - 6.2) * SCALE)]
    runs, cur = [], 0
    started = False
    for px in row:
        if px:
            started = True
            if cur:
                runs.append(cur)
                cur = 0
        elif started:
            cur += 1
    widths = [runs[0] / SCALE, runs[-1] / SCALE]
    assert widths == pytest.approx([9, 9], abs=0.5)


def test_mark_d_returns_chosen():
    assert mark.mark_d() == mark.VARIANTS[mark.CHOSEN]
