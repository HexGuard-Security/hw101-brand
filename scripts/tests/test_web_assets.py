import json

import numpy as np
import pytest
from PIL import Image

import build

FAVICONS = {"android-chrome-192x192.png", "android-chrome-512x512.png", "apple-touch-icon.png",
            "favicon-16x16.png", "favicon-32x32.png", "favicon-48x48.png", "favicon.ico",
            "favicon.svg", "head-snippet.html", "site.webmanifest"}
SOCIAL = {
    "hw101-profile-image-1000x1000.png": (1000, 1000),
    "hw101-profile-image-400x400.png": (400, 400),
    "hw101-x-header-1500x500.png": (1500, 500),
    "hw101-x-header-1500x500@2x.png": (3000, 1000),
    "hw101-linkedin-banner-1584x396.png": (1584, 396),
    "hw101-linkedin-banner-1584x396@2x.png": (3168, 792),
    "hw101-github-social-preview-1280x640.png": (1280, 640),
    "hw101-github-social-preview-1280x640@2x.png": (2560, 1280),
    "hw101-share-1200x630.png": (1200, 630),
    "hw101-email-logo-on-ink-600w.png": (600, None),
    "hw101-email-logo-on-white-600w.png": (600, None),
}


@pytest.fixture(scope="module")
def out(tmp_path_factory):
    d = tmp_path_factory.mktemp("kit")
    build.build_favicons(d)
    build.build_social(d)
    return d


def test_favicon_set(out):
    assert {p.name for p in (out / "favicon").iterdir()} == FAVICONS
    ico = Image.open(out / "favicon/favicon.ico")
    assert set(ico.info["sizes"]) == {(16, 16), (32, 32), (48, 48)}
    assert Image.open(out / "favicon/apple-touch-icon.png").size == (180, 180)


def test_manifest(out):
    m = json.loads((out / "favicon/site.webmanifest").read_text())
    assert m["name"] == m["short_name"] == "HW101"
    assert m["theme_color"] == m["background_color"] == "#000000"
    assert '<meta name="theme-color" content="#000000">' in (out / "favicon/head-snippet.html").read_text()


def test_social_sizes(out):
    assert {p.name for p in (out / "social").iterdir()} == set(SOCIAL)
    for name, (w, h) in SOCIAL.items():
        im = Image.open(out / "social" / name)
        assert im.width == w and (h is None or im.height == h), name


@pytest.mark.parametrize("name", ["hw101-x-header-1500x500.png", "hw101-linkedin-banner-1584x396.png"])
def test_banner_logo_right_of_centre(out, name):
    a = np.array(Image.open(out / "social" / name).convert("RGB")).astype(int)
    ink = np.abs(a - a[0, 0]).sum(axis=2) > 30
    xs = np.flatnonzero(ink.any(axis=0))
    assert (xs[0] + xs[-1]) / 2 > 0.55 * a.shape[1]


def test_profile_mark_fits_circle(out):
    a = np.array(Image.open(out / "social/hw101-profile-image-1000x1000.png").convert("RGB")).astype(int)
    ink = np.abs(a - a[0, 0]).sum(axis=2) > 30
    ys, xs = np.nonzero(ink)
    r = np.hypot(xs - 500, ys - 500).max()
    assert r <= 350


@pytest.mark.parametrize("n", [16, 32])
def test_ico_frames_are_the_crisp_renders(out, n):
    ico = Image.open(out / "favicon/favicon.ico")
    ico.size = (n, n)
    frame = np.array(ico.convert("RGBA")).astype(int)
    png = np.array(Image.open(out / f"favicon/favicon-{n}x{n}.png").convert("RGBA")).astype(int)
    assert np.abs(frame - png).max() <= 2
