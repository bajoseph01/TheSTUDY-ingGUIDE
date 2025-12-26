from docx import Document
from pathlib import Path

DOCX = Path("templates/chapter-engine_and_ch01.docx")
OUT  = Path("templates/_IMPORT_chapter-engine_and_ch01.md")

doc = Document(str(DOCX))

def md_line(p):
    style = (p.style.name or "").strip()
    text = "".join(run.text for run in p.runs).strip()
    if not text:
        return ""

    # Headings
    if style.lower().startswith("heading"):
        try:
            lvl = int(style.split()[-1])
        except Exception:
            lvl = 1
        lvl = max(1, min(lvl, 6))
        return "#" * lvl + " " + text

    # Bullets / numbering (best-effort)
    if "list bullet" in style.lower():
        return "- " + text
    if "list number" in style.lower():
        return "1. " + text

    return text

lines = []
for p in doc.paragraphs:
    line = md_line(p)
    if line:
        lines.append(line)
    else:
        if lines and lines[-1] != "":
            lines.append("")

# compress excessive blank lines
out = "\n".join(lines)
while "\n\n\n" in out:
    out = out.replace("\n\n\n", "\n\n")

OUT.write_text(out, encoding="utf-8")
print(f"WROTE: {OUT}  |  lines={len(out.splitlines())}")
