"""Build the HW101 brand kit: python scripts/build.py [logos|tokens|favicons|social|sheet|all]"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import json  # noqa: E402

from hw101 import lockup, palette, svg  # noqa: E402
from hw101.palette_base import BONE, INK, SIGNAL, VOID, WHITE  # noqa: E402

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


STEPS = {"logos": build_logos, "tokens": build_tokens}

if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    for key, step in STEPS.items():
        if which in (key, "all"):
            step(ROOT)
            print("built", key)
