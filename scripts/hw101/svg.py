"""Write standalone SVG files and render them to PNG with resvg."""
import subprocess
from pathlib import Path


def fmt(v: float) -> str:
    return f"{v:.2f}".rstrip("0").rstrip(".")


def svg_doc(viewbox: tuple[float, float, float, float], body: str, width_px: int) -> str:
    x, y, w, h = viewbox
    height_px = round(width_px * h / w)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{fmt(x)} {fmt(y)} {fmt(w)} {fmt(h)}" '
        f'width="{width_px}" height="{height_px}">{body}</svg>\n'
    )


def write_svg(path: Path, viewbox: tuple[float, float, float, float], body: str, width_px: int) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(svg_doc(viewbox, body, width_px))


def render_png(svg: Path, png: Path, width: int) -> None:
    png.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["resvg", "-w", str(width), str(svg), str(png)], check=True)
