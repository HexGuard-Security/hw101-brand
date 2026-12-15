"""The HW101 mark: "1 0 1" cut from the family hexagon (100-unit box).

Uprights are 9 units wide, like the HWDOJO torii posts. The 0 is a
stadium-shaped hole, condensed like the Archivo 0, so no loose island
is left inside it.
"""
from .svg import fmt

HEX = "M4 50 L27 10.2 L73 10.2 L96 50 L73 89.8 L27 89.8 Z"
STROKE = 9


def rect(x: float, y: float, w: float, h: float) -> str:
    return f"M{fmt(x)} {fmt(y)} H{fmt(x + w)} V{fmt(y + h)} H{fmt(x)} Z"


def stadium(x: float, y: float, w: float, h: float) -> str:
    r = w / 2
    return (
        f"M{fmt(x)} {fmt(y + r)} A{fmt(r)} {fmt(r)} 0 0 1 {fmt(x + w)} {fmt(y + r)} "
        f"V{fmt(y + h - r)} A{fmt(r)} {fmt(r)} 0 0 1 {fmt(x)} {fmt(y + h - r)} Z"
    )


def flagged_one(x: float, top: float, bottom: float, flag_w: float = 6, flag_h: float = 8) -> str:
    pts = [(x - flag_w, top), (x + STROKE, top), (x + STROKE, bottom), (x, bottom), (x, top + flag_h), (x - flag_w, top + flag_h)]
    return "M" + " L".join(f"{fmt(a)} {fmt(b)}" for a, b in pts) + " Z"


TOP, BOT = 28, 72
VARIANTS = {
    # A: plain closed uprights and a condensed 0
    "a": " ".join([HEX, rect(27, TOP, STROKE, BOT - TOP), stadium(43, TOP, 14, BOT - TOP), rect(64, TOP, STROKE, BOT - TOP)]),
    # B: 1s with flags, closed
    "b": " ".join([HEX, flagged_one(30, TOP, BOT), stadium(44, TOP, 13, BOT - TOP), flagged_one(66, TOP, BOT)]),
    # C: uprights running out through the bottom edge like the torii posts
    "c": " ".join([HEX, rect(32, TOP, STROKE, 89.8 - TOP), stadium(44.5, TOP, 11, BOT - 4 - TOP), rect(59, TOP, STROKE, 89.8 - TOP)]),
}
BOTTOM_EXITS = {"c"}
CHOSEN = "b"


def mark_d() -> str:
    return VARIANTS[CHOSEN]
