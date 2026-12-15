"""Check the kit before a release: python scripts/check.py

1. The generator's tests pass.
2. Every file the README names exists.
3. Every SVG is outlines only (no text, images or links).
4. No file or commit message mentions the tools used to make it.
"""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKIP = {".git", ".superpowers", "fonts", "__pycache__", ".pytest_cache", ".venv"}
FILE_RE = re.compile(r"`([^`\s]+\.(?:svg|png|css|json|html|ico|webmanifest|py|md)|[a-z]+/)`")
ALLOWED = {"svg", "g", "path", "rect", "polygon"}
BANNED = re.compile(r"claude|co-authored-by|generated with", re.I)


def files():
    for p in ROOT.rglob("*"):
        if p.is_file() and not SKIP & set(p.relative_to(ROOT).parts):
            yield p


def readme_paths() -> list[str]:
    missing = []
    for ref in FILE_RE.findall((ROOT / "README.md").read_text()):
        if ref.startswith("-"):  # suffix shorthand, as in "`-white.svg`"
            pattern = f"**/*{ref}"
        else:
            pattern = ref if "/" in ref.rstrip("/") else f"**/{ref}"
        if not (ROOT / ref).exists() and not list(ROOT.glob(pattern.rstrip("/"))):
            missing.append(ref)
    return missing


def svg_problems() -> list[str]:
    bad = []
    for p in ROOT.glob("*/**/*.svg"):
        if "scripts" in p.parts:
            continue
        text = p.read_text()
        if set(re.findall(r"<([a-zA-Z]+)", text)) - ALLOWED or "href" in text:
            bad.append(str(p.relative_to(ROOT)))
    return bad


def banned_words() -> list[str]:
    hits = []
    for p in files():
        if p.suffix in {".png", ".ico", ".ttf"} or p.name == "check.py":
            continue
        if BANNED.search(p.read_text(errors="ignore")):
            hits.append(str(p.relative_to(ROOT)))
    log = subprocess.run(["git", "log", "--format=%B%n%an %ae"], cwd=ROOT, capture_output=True, text=True).stdout
    if BANNED.search(log):
        hits.append("git log")
    return hits


def main() -> int:
    ok = subprocess.run([sys.executable, "-m", "pytest", "-q", str(ROOT / "scripts/tests")], cwd=ROOT).returncode == 0
    for name, problems in (("README paths missing", readme_paths()), ("SVGs not outline-only", svg_problems()),
                           ("banned words", banned_words())):
        if problems:
            ok = False
            print(f"FAIL {name}: {', '.join(problems)}")
    print("OK" if ok else "FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
