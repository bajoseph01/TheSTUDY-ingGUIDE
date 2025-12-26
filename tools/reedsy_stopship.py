import pathlib
import re
import sys

BASE_DIR = pathlib.Path(__file__).resolve().parents[1]
MANUSCRIPT_DIR = BASE_DIR / "manuscript" / "chapters"

BANNED_PATTERNS = [
    ("TODO", re.compile(r"\bTODO\b")),
    ("TK", re.compile(r"\bTK\b")),
    ("[INSERT]", re.compile(r"\[INSERT\]")),
    ("coming soon", re.compile(r"coming soon", flags=re.IGNORECASE)),
    ("placeholder", re.compile(r"\bplaceholder\b", flags=re.IGNORECASE)),
]

def has_ellipsis(line: str) -> bool:
    stripped = line.strip()
    return stripped in ("...", "…")

def scan_placeholders() -> list[tuple[str, int, str]]:
    hits = []
    for path in sorted(MANUSCRIPT_DIR.glob("ch*.md")):
        lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
        for idx, line in enumerate(lines, start=1):
            if has_ellipsis(line):
                hits.append((str(path), idx, "... (line contains ellipsis placeholder)"))
            for label, pattern in BANNED_PATTERNS:
                if pattern.search(line):
                    hits.append((str(path), idx, label))
    return hits

REQUIRED_CROSS_REFS = [
    "Chapter 2: Interval Ladder",
    "Chapter 3: Recall Sprint Deck",
    "Chapter 4: Shuffle Grid",
]

def check_cross_refs() -> list[str]:
    path = MANUSCRIPT_DIR / "ch01.md"
    text = path.read_text(encoding="utf-8", errors="replace")
    missing = []
    for ref in REQUIRED_CROSS_REFS:
        if ref not in text:
            missing.append(ref)
    return missing

def main():
    placeholder_hits = scan_placeholders()
    cross_ref_missing = check_cross_refs()

    if placeholder_hits:
        print("Placeholder/stop-ship hits:")
        for file_path, line, label in placeholder_hits:
            print(f"- {file_path}:{line} -> {label}")
        print()
    else:
        print("No placeholder/stop-ship hits found.")

    if cross_ref_missing:
        print("Missing/incorrect Chapter 1 cross-references:")
        for ref in cross_ref_missing:
            print(f"- {ref}")
        print()
    else:
        print("Chapter 1 cross-references OK.")

    if placeholder_hits:
        print("Fix placeholders before rerunning the build.")
    if cross_ref_missing:
        print("Fix cross references before rerunning the build.")

    if placeholder_hits or cross_ref_missing:
        sys.exit(1)


if __name__ == "__main__":
    main()
