"""Build the HW101 brand kit: python scripts/build.py [logos|tokens|favicons|social|sheet|all]"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from hw101 import lockup, svg  # noqa: E402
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


STEPS = {"logos": build_logos}

if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    for key, step in STEPS.items():
        if which in (key, "all"):
            step(ROOT)
            print("built", key)
