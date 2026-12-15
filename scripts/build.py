"""Build the HW101 brand kit: python scripts/build.py [logos|tokens|favicons|social|sheet|all]"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import json  # noqa: E402
import tempfile  # noqa: E402

from PIL import Image  # noqa: E402

from hw101 import fonts, lockup, palette, svg  # noqa: E402
from hw101.palette_base import BONE, INK, SIGNAL, STONE_LIGHT, VOID, WHITE  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
MARK_VB = (0, 6.2, 100, 87.6)


def _emit(out: Path, name: str, box, body: str, px_per_unit: float, png_widths) -> None:
    s = out / "logo/svg" / f"{name}.svg"
    svg.write_svg(s, box, body, round(box[2] * px_per_unit))
    for w in png_widths:
        svg.render_png(s, out / "logo/png" / f"{name}-{w}w.png", w)


def build_logos(out: Path) -> None:
    small = (512, 1024, 2048)
    for name, color in {"signal": SIGNAL, "black": INK, "white": WHITE, "bone": BONE}.items():
        _emit(out, f"hw101-mark-{name}", MARK_VB, lockup.mark_path(color), 4, small)
    _emit(out, "hw101-app-icon-dark", *lockup.app_icon(VOID, SIGNAL), 4, small)
    _emit(out, "hw101-app-icon-signal", *lockup.app_icon(SIGNAL, INK), 4, small)
    for shape, fn in (("horizontal", lockup.horizontal), ("stacked", lockup.stacked)):
        for tagline in (False, True):
            for cw in lockup.COLORWAYS:
                name = f"hw101-lockup-{shape}{'-tagline' if tagline else ''}-{cw}"
                _emit(out, name, *fn(cw, tagline), 4, (1000, 2000, 4000))


COLORS_CSS = """/* HexGuard Security / HWDOJO / HW101 brand tokens */
@import url('https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..900&family=IBM+Plex+Mono:wght@400;500&display=swap');

:root {
  --hg-void: #000000;  /* page background: pitch black */
  --hg-ink: #121212;   /* text on light, raised surfaces on Void */
  --hg-bone: #EDE9E1;
  --hg-paper: #F7F5F0;
  --hg-signal: #FF5A1F;
  --hg-stone-dark: #4D4840;
  --hg-stone-light: #A39C90;

  --hg-font-display: 'Archivo', sans-serif; /* use with font-stretch: 75%; font-weight: 800; uppercase */
  --hg-font-mono: 'IBM Plex Mono', monospace;
}

.hg-display {
  font-family: var(--hg-font-display);
  font-stretch: 75%;
  font-weight: 800;
  text-transform: uppercase;
  letter-spacing: 0.01em;
}

.hg-label {
  font-family: var(--hg-font-mono);
  font-weight: 500;
  text-transform: uppercase;
  letter-spacing: 0.3em;
}
"""

TYPE = {  # name: (font, size px, line height, weight)
    "display": ("display", 48, 1.0, 800),
    "title": ("display", 28, 1.15, 800),
    "body": ("sans", 16, 1.6, 400),
    "small": ("sans", 14, 1.5, 400),
    "label": ("mono", 12, 1.4, 500),
    "code": ("mono", 14, 1.55, 400),
}
SPACE = [4, 8, 12, 16, 24, 32, 48]
RADIUS = {"card": "6px", "chip": "4px"}


def _vars(theme: str, indent: str = "  ") -> str:
    return "\n".join(f"{indent}--hw-{k}: {v};" for k, v in palette.THEMES[theme].items())


def hw101_css() -> str:
    type_vars = "\n".join(
        f"  --hw-type-{n}: {w} {s}px/{lh} var(--hw-font-{f});" for n, (f, s, lh, w) in TYPE.items()
    )
    space = "\n".join(f"  --hw-space-{i + 1}: {v}px;" for i, v in enumerate(SPACE))
    return f"""/* HW101 forum tokens. Dark is the default; set data-theme="light" on <html> for light. */
@import url('colors.css');
@import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;600&display=swap');

:root, [data-theme="dark"] {{
{_vars("dark")}
}}

[data-theme="light"] {{
{_vars("light")}
}}

@media (prefers-color-scheme: light) {{
  :root:not([data-theme]) {{
{_vars("light", "    ")}
  }}
}}

:root {{
  color-scheme: dark light;
  --hw-font-display: var(--hg-font-display); /* font-stretch: 75%; uppercase */
  --hw-font-sans: 'IBM Plex Sans', system-ui, sans-serif;
  --hw-font-mono: var(--hg-font-mono);
{type_vars}
  --hw-measure: 70ch;
  --hw-radius-card: {RADIUS["card"]};
  --hw-radius-chip: {RADIUS["chip"]};
{space}
  --hw-focus-ring: 0 0 0 2px var(--hw-focus);
}}

.hw-display {{ font: var(--hw-type-display); font-stretch: 75%; text-transform: uppercase; }}
.hw-title {{ font: var(--hw-type-title); font-stretch: 75%; text-transform: uppercase; }}
.hw-label {{ font: var(--hw-type-label); text-transform: uppercase; letter-spacing: 0.3em; }}
"""


def build_tokens(out: Path) -> None:
    d = out / "tokens"
    d.mkdir(parents=True, exist_ok=True)
    (d / "colors.css").write_text(COLORS_CSS)
    (d / "hw101.css").write_text(hw101_css())
    data = {
        "color": palette.THEMES,
        "font": {"display": "Archivo 800, width 75, capitals", "sans": "IBM Plex Sans 400/600",
                 "mono": "IBM Plex Mono 400/500"},
        "type": {n: {"font": f, "size": s, "lineHeight": lh, "weight": w} for n, (f, s, lh, w) in TYPE.items()},
        "space": SPACE,
        "radius": RADIUS,
    }
    (d / "tokens.json").write_text(json.dumps(data, indent=2) + "\n")


def _render(body: str, w: int, h: int, png: Path, scale: int = 1) -> None:
    """Render an SVG body laid out in a w×h pixel box to `png` at `scale`."""
    with tempfile.TemporaryDirectory() as t:
        s = Path(t) / "x.svg"
        svg.write_svg(s, (0, 0, w, h), body, w * scale)
        svg.render_png(s, png, w * scale)


def _fit(box, body: str, x: float, y: float, width: float) -> str:
    """Place a (viewbox, body) pair with its viewbox's top-left at (x, y), scaled to `width`."""
    bx, by, bw, _ = box
    k = width / bw
    return f'<g transform="translate({x:.2f} {y:.2f}) scale({k:.5f}) translate({-bx:.3f} {-by:.3f})">{body}</g>'


def _centred(box, body: str, cx: float, cy: float, width: float) -> str:
    h = box[3] * width / box[2]
    return _fit(box, body, cx - width / 2, cy - h / 2, width)


def _domain(x_right: float, baseline: float, size: float, fill: str = STONE_LIGHT) -> str:
    f = fonts.ensure_fonts(ROOT / "fonts")["mono400"]
    d, w, _ = fonts.text_path("hw101.me", f, size)
    return f'<path transform="translate({x_right - w:.2f} {baseline:.2f})" d="{d}" fill="{fill}"/>'


def build_favicons(out: Path) -> None:
    d = out / "favicon"
    d.mkdir(parents=True, exist_ok=True)
    svg.write_svg(d / "favicon.svg", MARK_VB, lockup.mark_path(SIGNAL), 32)
    icon = lockup.app_icon(VOID, SIGNAL)
    with tempfile.TemporaryDirectory() as t:
        src = Path(t) / "icon.svg"
        svg.write_svg(src, icon[0], icon[1], 512)
        for name, w in {"favicon-16x16.png": 16, "favicon-32x32.png": 32, "favicon-48x48.png": 48,
                        "apple-touch-icon.png": 180, "android-chrome-192x192.png": 192,
                        "android-chrome-512x512.png": 512}.items():
            svg.render_png(src, d / name, w)
    Image.open(d / "favicon-48x48.png").save(d / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])
    (d / "head-snippet.html").write_text(
        '<link rel="icon" href="/favicon.ico" sizes="48x48">\n'
        '<link rel="icon" href="/favicon.svg" type="image/svg+xml">\n'
        '<link rel="apple-touch-icon" href="/apple-touch-icon.png">\n'
        '<link rel="manifest" href="/site.webmanifest">\n'
        '<meta name="theme-color" content="#000000">\n'
    )
    manifest = {
        "name": "HW101", "short_name": "HW101",
        "icons": [{"src": f"/android-chrome-{n}x{n}.png", "sizes": f"{n}x{n}", "type": "image/png"} for n in (192, 512)],
        "theme_color": VOID, "background_color": VOID, "display": "standalone",
    }
    (d / "site.webmanifest").write_text(json.dumps(manifest, indent=2) + "\n")


def build_social(out: Path) -> None:
    d = out / "social"
    d.mkdir(parents=True, exist_ok=True)
    bg = lambda w, h, c=VOID: f'<rect width="{w}" height="{h}" fill="{c}"/>'
    tag = lockup.horizontal("color-on-dark", True)

    # Profile image: the mark inside the central circle (hexagon corners 46 units from its centre).
    k = 330 / 46
    profile = bg(1000, 1000) + f'<g transform="translate({500 - 50 * k:.2f} {500 - 50 * k:.2f}) scale({k:.4f})">{lockup.mark_path(SIGNAL)}</g>'
    for n in (1000, 400):
        with tempfile.TemporaryDirectory() as t:
            s = Path(t) / "p.svg"
            svg.write_svg(s, (0, 0, 1000, 1000), profile, n)
            svg.render_png(s, d / f"hw101-profile-image-{n}x{n}.png", n)

    # Banners: logo right of centre, where the profile photo doesn't cover it.
    for name, w, h, lw in (("x-header", 1500, 500, 600), ("linkedin-banner", 1584, 396, 560)):
        body = bg(w, h) + _centred(*tag, cx=0.64 * w, cy=h / 2, width=lw) + _domain(w - 0.03 * w, h - 0.08 * h, h * 0.045)
        _render(body, w, h, d / f"hw101-{name}-{w}x{h}.png")
        _render(body, w, h, d / f"hw101-{name}-{w}x{h}@2x.png", 2)

    # Centred cards: GitHub preview and the default share image.
    for name, w, h, scales in (("github-social-preview-1280x640", 1280, 640, (1, 2)), ("share-1200x630", 1200, 630, (1,))):
        body = bg(w, h) + _centred(*tag, cx=w / 2, cy=h / 2 - 10, width=0.62 * w) + _domain(w / 2 + 70, h - 56, 26)
        for sc in scales:
            _render(body, w, h, d / f"hw101-{name}{'@2x' if sc == 2 else ''}.png", sc)

    # Email header logos: opaque, so mail clients' dark modes can't make them vanish.
    for name, cw, tile in (("on-ink", "color-on-dark", INK), ("on-white", "color-on-light", WHITE)):
        box, body = lockup.horizontal(cw, False)
        h = round((600 - 64) * box[3] / box[2] + 48)
        _render(bg(600, h, tile) + _fit((box), body, 32, 24, 600 - 64), 600, h, d / f"hw101-email-logo-{name}-600w.png")


STEPS = {"logos": build_logos, "tokens": build_tokens, "favicons": build_favicons, "social": build_social}

if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    for key, step in STEPS.items():
        if which in (key, "all"):
            step(ROOT)
            print("built", key)
