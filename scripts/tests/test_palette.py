import colorsys
import json
import re
from pathlib import Path

import pytest

import build
from hw101 import palette

HWDOJO_COLORS = Path(__file__).resolve().parents[3].parent / "hwdojo/hwdojo-brand/tokens/colors.css"


def hue(hexstr):
    r, g, b = (int(hexstr[i:i + 2], 16) / 255 for i in (1, 3, 5))
    return colorsys.rgb_to_hls(r, g, b)[0] * 360


def test_contrast_known_values():
    assert palette.contrast("#000000", "#FFFFFF") == pytest.approx(21.0)
    assert palette.contrast("#FF5A1F", "#000000") >= 6


def test_pairs_cover_the_forum():
    fgs = {fg for fg, _, _ in palette.TEXT_PAIRS}
    need = {"text", "text-muted", "link", "success", "warning", "danger", "info",
            "role-admin", "role-moderator", "role-crew", "role-speaker", "role-member", "focus", "accent-text"}
    need |= {f"tag-{i}" for i in range(1, 9)}
    assert need <= fgs


@pytest.mark.parametrize("theme", ["dark", "light"])
def test_all_pairs_pass_aa(theme):
    t = palette.THEMES[theme]
    failures = [(fg, bg, round(palette.contrast(t[fg], t[bg]), 2), need)
                for fg, bg, need in palette.TEXT_PAIRS if palette.contrast(t[fg], t[bg]) < need]
    assert failures == []


@pytest.mark.parametrize("theme", ["dark", "light"])
def test_danger_is_not_signal(theme):
    d = abs(hue(palette.THEMES[theme]["danger"]) - hue("#FF5A1F"))
    assert min(d, 360 - d) >= 12


def test_family_colours_unchanged():
    dark, light = palette.THEMES["dark"], palette.THEMES["light"]
    assert (dark["bg"], dark["surface"], dark["text"], dark["text-muted"], dark["accent"]) == \
        ("#000000", "#121212", "#EDE9E1", "#A39C90", "#FF5A1F")
    assert (light["bg"], light["surface"], light["text"], light["text-muted"], light["accent"]) == \
        ("#EDE9E1", "#F7F5F0", "#121212", "#4D4840", "#FF5A1F")


@pytest.fixture(scope="module")
def tokens(tmp_path_factory):
    d = tmp_path_factory.mktemp("kit")
    build.build_tokens(d)
    return d / "tokens"


@pytest.mark.skipif(not HWDOJO_COLORS.exists(), reason="hwdojo-brand checkout not next to this repo")
def test_colors_css_matches_siblings(tokens):
    ours = (tokens / "colors.css").read_text().splitlines()[1:]
    theirs = HWDOJO_COLORS.read_text().splitlines()[1:]
    assert ours == theirs


def test_css_and_json_agree(tokens):
    css = (tokens / "hw101.css").read_text()
    data = json.loads((tokens / "tokens.json").read_text())
    for theme, selector in (("dark", ':root, [data-theme="dark"]'), ("light", '[data-theme="light"]')):
        block = css.split(selector + " {", 1)[1].split("}", 1)[0]
        found = dict(re.findall(r"--hw-([a-z0-9-]+):\s*(#[0-9A-F]{6});", block))
        assert found == data["color"][theme]
    assert data["radius"] == {"card": "6px", "chip": "4px"}
