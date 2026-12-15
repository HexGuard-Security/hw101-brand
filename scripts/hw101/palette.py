"""Forum colour tokens for both themes, and the WCAG contrast rules they must meet."""
from .palette_base import BONE, INK, PAPER, SIGNAL, STONE_DARK, STONE_LIGHT, VOID

THEMES: dict[str, dict[str, str]] = {
    "dark": {
        "bg": VOID, "surface": INK, "line": "#2E2B27", "divider": "#1E1C1A",
        "text": BONE, "text-muted": STONE_LIGHT, "link": SIGNAL, "accent": SIGNAL, "accent-text": INK,
        "success": "#4CC38A", "warning": "#F2B33D", "danger": "#F2555A", "info": "#5AA9F0",
        "tag-1": "#F0A27A", "tag-1-bg": "#2B1A12",  # clay
        "tag-2": "#E8C46A", "tag-2-bg": "#2A2312",  # brass
        "tag-3": "#9CCB6E", "tag-3-bg": "#1B2614",  # fr4 green
        "tag-4": "#5FC9B5", "tag-4-bg": "#112622",  # teal
        "tag-5": "#7DB4F0", "tag-5-bg": "#132030",  # blue
        "tag-6": "#A9A0F2", "tag-6-bg": "#1E1B33",  # violet
        "tag-7": "#E69AC8", "tag-7-bg": "#2D1726",  # magenta
        "tag-8": "#C8C1B5", "tag-8-bg": "#24221F",  # solder grey
        "role-admin": SIGNAL, "role-moderator": "#5AA9F0", "role-crew": "#4CC38A",
        "role-speaker": "#A9A0F2", "role-member": STONE_LIGHT, "focus": SIGNAL,
    },
    "light": {
        "bg": BONE, "surface": PAPER, "line": "#D6D0C5", "divider": "#E2DDD3",
        "text": INK, "text-muted": STONE_DARK, "link": "#B33A0B", "accent": SIGNAL, "accent-text": INK,
        "success": "#1E7148", "warning": "#8A5A00", "danger": "#B4232B", "info": "#1F5FA8",
        "tag-1": "#8F3A12", "tag-1-bg": "#F6DCCD",
        "tag-2": "#6E5200", "tag-2-bg": "#F2E4BC",
        "tag-3": "#3C6118", "tag-3-bg": "#DDEBCB",
        "tag-4": "#0F6152", "tag-4-bg": "#CBEAE3",
        "tag-5": "#1D5592", "tag-5-bg": "#D3E3F5",
        "tag-6": "#4E3FA8", "tag-6-bg": "#E2DEF7",
        "tag-7": "#8C2465", "tag-7-bg": "#F4D9E8",
        "tag-8": "#4D4840", "tag-8-bg": "#E0DBD2",
        "role-admin": "#B33A0B", "role-moderator": "#1F5FA8", "role-crew": "#1E7148",
        "role-speaker": "#4E3FA8", "role-member": STONE_DARK, "focus": "#B33A0B",
    },
}

_TEXT = ["text", "text-muted", "link", "success", "warning", "danger", "info",
         "role-admin", "role-moderator", "role-crew", "role-speaker", "role-member"]
TEXT_PAIRS: list[tuple[str, str, float]] = (
    [(fg, bg, 4.5) for fg in _TEXT for bg in ("bg", "surface")]
    + [(f"tag-{i}", f"tag-{i}-bg", 4.5) for i in range(1, 9)]
    + [("accent-text", "accent", 4.5)]
    # Signal fills (buttons, unread dots) carry Ink labels, so only the focus ring needs 3:1 on its own.
    + [("focus", bg, 3.0) for bg in ("bg", "surface")]
)


def _lum(hexstr: str) -> float:
    def ch(c: float) -> float:
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (ch(int(hexstr[i:i + 2], 16) / 255) for i in (1, 3, 5))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a: str, b: str) -> float:
    la, lb = sorted((_lum(a), _lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)
