import csv
import datetime as dt
import json
import pathlib
import re
from collections import defaultdict
from typing import List, Dict


BASE_DIR = pathlib.Path(__file__).resolve().parents[1]
CHAPTER_GLOB = BASE_DIR / "manuscript" / "chapters" / "ch*.md"
REPORT_DIR = BASE_DIR / "logs"
LOCALE_LOCK_PATH = BASE_DIR / "tools" / "locale_lock.yml"

REQUIRED_HEADINGS = [
    "## 2) Student Pages",
    "### 2.1 Hook",
    "### 2.2",
    "### 2.3 Why this works",
    "### 2.4 How to do it",
    "### 2.5",
    "### 2.6",
    "## 3) Parent Corner",
    "### 3.1",
    "### 3.2",
    "### 3.3",
    "### 3.4",
    "## 4) Workbook Pages",
    "### 4.1",
    "### 4.2",
    "### 4.3",
    "## 5) Chapter Close",
]

RISKY_TERMS = [
    "dopamine",
    "myelin",
    "synapse",
    "synapses",
    "neuron",
    "neurons",
    "cortisol",
    "hippocampus",
]

BAD_CHAR = "\uFFFD"


def parse_front_matter(text: str) -> Dict[str, str]:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}
    front_matter = {}
    for line in lines[1:]:
        stripped = line.strip()
        if stripped == "---":
            break
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        front_matter[key.strip()] = value
    return front_matter


def load_locale_lock_config() -> Dict[str, List[Dict[str, str]]]:
    if not LOCALE_LOCK_PATH.exists():
        return {"hard_bans": [], "soft_flags": []}
    raw = LOCALE_LOCK_PATH.read_text(encoding="utf-8")
    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        return {"hard_bans": [], "soft_flags": []}
    return {
        "hard_bans": data.get("hard_bans", []),
        "soft_flags": data.get("soft_flags", []),
    }


def scan_locale_lock(text: str, config: Dict[str, List[Dict[str, str]]]) -> Dict[str, List[Dict[str, object]]]:
    hits = {"hard_bans": [], "soft_flags": []}
    lines = text.splitlines()
    for list_name in ("hard_bans", "soft_flags"):
        for entry in config.get(list_name, []):
            pattern = entry.get("pattern")
            if not pattern:
                continue
            replacement = entry.get("replacement", "")
            try:
                regex = re.compile(pattern, flags=re.IGNORECASE)
            except re.error:
                continue
            for line_no, line in enumerate(lines, start=1):
                for match in regex.finditer(line):
                    hits[list_name].append(
                        {
                            "line": line_no,
                            "matched": match.group(0),
                            "replacement": replacement,
                            "pattern": pattern,
                        }
                    )
    return hits


def collect_files() -> List[pathlib.Path]:
    return sorted(pathlib.Path().glob(str(CHAPTER_GLOB.relative_to(BASE_DIR))))


def check_headings(text: str) -> List[str]:
    missing = []
    for heading in REQUIRED_HEADINGS:
        if heading not in text:
            missing.append(heading)
    return missing


def count_mini_quiz_items(text: str) -> int:
    match = re.search(r"### 2\.5.*?(?=### 2\.6|## 3\)|## 3|\Z)", text, flags=re.S)
    if not match:
        return 0
    section = match.group(0)
    return len(re.findall(r"^\s*\d+[\).\s]", section, flags=re.M))


def find_risky_terms(text: str) -> List[str]:
    found = []
    lowered = text.lower()
    for term in RISKY_TERMS:
        if term in lowered:
            found.append(term)
    return found


def extract_tool_name(text: str, front_matter: Dict[str, str]) -> str:
    if front_matter.get("tool"):
        return front_matter["tool"]
    match = re.search(r"-\s*Tool:\s*(.+)", text)
    if match:
        return match.group(1).strip()
    return "Missing"


def story_hook_lines(text: str) -> int:
    match = re.search(r"### 2\.1[^\n]*\n(.*?)(?=\n### 2\.[2-6])", text, flags=re.S)
    if not match:
        return 0
    lines = [line for line in match.group(1).splitlines() if line.strip()]
    return len(lines)


def mini_lesson_word_count(text: str) -> int:
    match = re.search(r"### 2\.3.*?(?=### 2\.4)", text, flags=re.S)
    if not match:
        return 0
    section = match.group(0)
    words = re.findall(r"\b\w+\b", section)
    return len(words)


def tool_steps_count(text: str) -> int:
    match = re.search(r"### 2\.4.*?(?=### 2\.5)", text, flags=re.S)
    if not match:
        return 0
    section = match.group(0)
    return len(re.findall(r"^\s*\d+[\.\)]", section, flags=re.M))


def has_3p_tag(text: str, front_matter: Dict[str, str]) -> bool:
    if front_matter.get("p3_tag"):
        return True
    return bool(re.search(r"3P Tag:", text))


def analyze_file(path: pathlib.Path, locale_config: Dict[str, List[Dict[str, str]]]) -> Dict[str, object]:
    text = path.read_text(encoding="utf-8", errors="replace")
    bad_chars = text.count(BAD_CHAR)
    missing = check_headings(text)
    mini_quiz_count = count_mini_quiz_items(text)
    mission_ok = bool(re.search(r"7\s*minutes", text, flags=re.I))
    risky = find_risky_terms(text)
    front_matter = parse_front_matter(text)
    tool_name = extract_tool_name(text, front_matter)
    hook_count = story_hook_lines(text)
    tool_transition = has_tool_transition(text)
    todo_count = text.lower().count("todo")
    mini_words = mini_lesson_word_count(text)
    steps_count = tool_steps_count(text)
    has_3p = has_3p_tag(text, front_matter)
    locale_hits = scan_locale_lock(text, locale_config)
    hard_count = len(locale_hits.get("hard_bans", []))
    soft_count = len(locale_hits.get("soft_flags", []))
    return {
        "file": str(path),
        "bad_chars": bad_chars,
        "missing_headings": missing,
        "mini_quiz_count": mini_quiz_count,
        "has_7_minute_mission": mission_ok,
        "risky_terms": risky,
        "tool_name": tool_name,
        "hook_line_count": hook_count,
        "has_tool_transition": tool_transition,
        "todo_count": todo_count,
        "mini_lesson_word_count": mini_words,
        "tool_steps_count": steps_count,
        "has_3p_tag": has_3p,
        "locale_hits": locale_hits,
        "hard_locale_hits": hard_count,
        "soft_locale_hits": soft_count,
    }


def detect_tool_duplicates(results: List[Dict[str, object]]):
    tool_map = defaultdict(list)
    duplicates = {}
    for item in results:
        tool = item["tool_name"]
        if tool and tool != "Missing":
            tool_map[tool.lower()].append((tool, pathlib.Path(item["file"]).name))
    for tool_key, entries in tool_map.items():
        if len(entries) > 1:
            duplicates[entries[0][0]] = [entry[1] for entry in entries]
    return duplicates


def has_tool_transition(text: str) -> bool:
    return bool(re.search(r"here('?|’)?s the tool:", text, flags=re.I))


def write_reports(results: List[Dict[str, object]]) -> pathlib.Path:
    date_str = dt.date.today().isoformat()
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    report_md = REPORT_DIR / f"QA_REPORT_{date_str}.md"
    summary_csv = REPORT_DIR / f"QA_SUMMARY_{date_str}.csv"
    duplicates = detect_tool_duplicates(results)
    hook_offenders = [
        item for item in results if item["hook_line_count"] > 12
    ]
    missing_transitions = [
        item for item in results if not item["has_tool_transition"]
    ]
    todo_items = [item for item in results if item["todo_count"] > 0]
    long_mini_lessons = [
        item for item in results if item["mini_lesson_word_count"] > 160
    ]
    detailed_tool_steps = [
        item for item in results if item["tool_steps_count"] > 5
    ]
    missing_3p = [item for item in results if not item["has_3p_tag"]]

    with report_md.open("w", encoding="utf-8") as md:
        md.write(f"# QA Report {date_str}\n\n")
        for item in results:
            md.write(f"## {pathlib.Path(item['file']).name}\n")
            md.write(f"- Bad char count: {item['bad_chars']}\n")
            missing_headings = ", ".join(item["missing_headings"]) if item["missing_headings"] else "None"
            md.write(f"- Missing headings: {missing_headings}\n")
            md.write(f"- Mini-quiz question count: {item['mini_quiz_count']}\n")
            md.write(f"- Has '7 minutes' mission: {'yes' if item['has_7_minute_mission'] else 'no'}\n")
            risky = ", ".join(sorted(set(item["risky_terms"]))) if item["risky_terms"] else "None"
            md.write(f"- Risky terms: {risky}\n")
            md.write(f"- Tool name: {item['tool_name']}\n")
            md.write(f"- Story hook lines: {item['hook_line_count']}\n")
            md.write(
                f"- Has \"Here's the tool\" transition: {'yes' if item['has_tool_transition'] else 'no'}\n\n"
            )
            hard_hits = item.get("locale_hits", {}).get("hard_bans", [])
            soft_hits = item.get("locale_hits", {}).get("soft_flags", [])
            if hard_hits:
                md.write("### Locale hard bans\n")
                for hit in hard_hits:
                    md.write(
                        f"- Line {hit['line']}: `{hit['matched']}` -> {hit['replacement']}\n"
                    )
                md.write("\n")
            if soft_hits:
                md.write("### Locale soft flags\n")
                for hit in soft_hits:
                    md.write(
                        f"- Line {hit['line']}: `{hit['matched']}` -> {hit['replacement']}\n"
                    )
                md.write("\n")
        if duplicates:
            md.write("## Tool duplicates\n")
            for tool, files in duplicates.items():
                md.write(f"- {tool}: {', '.join(files)}\n")
            md.write("\n")
        if hook_offenders:
            md.write("## Hook length warnings\n")
            for item in hook_offenders:
                md.write(
                    f"- {pathlib.Path(item['file']).name}: {item['hook_line_count']} lines (limit 12)\n"
                )
            md.write("\n")
        if missing_transitions:
            md.write("## Missing \"Here's the tool\" transitions\n")
            for item in missing_transitions:
                md.write(f"- {pathlib.Path(item['file']).name}\n")
            md.write("\n")

    with summary_csv.open("w", encoding="utf-8", newline="") as csvfile:
        writer = csv.writer(csvfile)
        headers = [
            "file",
            "bad_chars",
            "missing_headings",
            "mini_quiz_count",
            "has_7_minute_mission",
            "risky_terms",
            "tool_name",
            "hook_line_count",
            "has_tool_transition",
            "hard_locale_hits",
            "soft_locale_hits",
        ]
        writer.writerow(headers)
        for item in results:
            writer.writerow(
                [
                    item["file"],
                    item["bad_chars"],
                    "|".join(item["missing_headings"]),
                    item["mini_quiz_count"],
                    item["has_7_minute_mission"],
                    "|".join(sorted(set(item["risky_terms"]))),
                    item["tool_name"],
                    item["hook_line_count"],
                    item["has_tool_transition"],
                    item["hard_locale_hits"],
                    item["soft_locale_hits"],
                ]
            )

    print(f"Report written to {report_md}")
    print(f"Summary written to {summary_csv}")
    return report_md


def main():
    files = list(collect_files())
    if not files:
        print("No chapters found.")
        return
    locale_config = load_locale_lock_config()
    results = [analyze_file(path, locale_config) for path in files]
    write_reports(results)


if __name__ == "__main__":
    main()
