"""Check the Markdown collection and README using only the Python standard library."""

import re
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
TASK = re.compile(r"## Task (\d+) of (\d+): (\S.*)")
ITEM = re.compile(r"- \[ \] (\d+\.\d+) \*\*(.+?)\.\*\* (\S.*) DONE WHEN (\S.*)")
NOTE = re.compile(r"- \*\*(\d+\.\d+) (.+?)\.\*\* (\S.*)")
LINK = re.compile(r"\]\(([^)]*)\)")
STATUSES = ["Open", "Verified", "Unverified", "Doesn't apply"]


def require(condition, problem):
    if not condition:
        raise ValueError(problem)


def check_links(path, text):
    for url in LINK.findall(text):
        parts = urlsplit(url)
        if parts.scheme:
            valid = parts.scheme == "https" and parts.hostname and not re.search(r"\s", url)
        else:
            valid = parts.path and not parts.netloc and (path.parent / parts.path).is_file()
        require(valid, f"{path.name} has an invalid link to {url!r}")


def check_pair(path, source):
    text = path.read_text(encoding="utf-8")
    notes = source.read_text(encoding="utf-8")
    check_links(path, text)
    check_links(source, notes)
    name = path.name
    statuses = re.findall(r"^\| ([^|]+?) \|", text, re.M)
    require(statuses == ["Status", "---"] + STATUSES, f"{name} has incorrect audit statuses")
    parts = re.split(r"(?=^## Task )", text, flags=re.M)
    sections = re.split(r"(?=^## \d+\. )", notes, flags=re.M)
    tasks = len(parts) - 1
    require(tasks and len(sections) == len(parts), f"{name} has mismatched tasks")
    require(not re.search(r"^- \[", parts[0], re.M), f"{name} has an item outside a task")
    require(not re.search(r"^- \*\*\d", sections[0], re.M), f"{name} has a misplaced note")

    total = audit = 0
    for i in range(1, tasks + 1):
        task, section = parts[i], sections[i]
        label = f"{name} task {i}"
        heading = TASK.fullmatch(task.splitlines()[0])
        require(heading and heading.groups()[:2] == (str(i), str(tasks)), f"{label} heading")
        require(section.splitlines()[0] == f"## {i}. {heading[3]}", f"{label} source heading")
        for field in ("START", "GOAL"):
            fields = re.findall(rf"^{field}:(.*)$", task, re.M)
            require(len(fields) == 1 and fields[0].strip(), f"{label} needs one {field}")

        items = [line for line in task.splitlines() if line.startswith("- [")]
        reasons = [line for line in section.splitlines() if line.startswith("- **")]
        require(items and len(items) == len(reasons), f"{label} item and note counts differ")
        for j, (line, reason) in enumerate(zip(items, reasons), 1):
            number = f"{i}.{j}"
            where = f"{name} {number}"
            item = ITEM.fullmatch(line)
            require(item and item[1] == number, f"{where} invalid item, number or completion test")
            require(line.count("DONE WHEN") == 1, f"{where} needs one DONE WHEN")
            note = NOTE.fullmatch(reason)
            require(note and note.groups()[:2] == item.groups()[:2], f"{where} mismatched note")
            cited = any(url.startswith("https://") for url in LINK.findall(note[3]))
            require(cited or note[3].startswith("Project choice. "),
                    f"{where} needs a source or an explicit project decision")
        total += len(items)
        if i > 1:
            audit += len(items)
    return tasks, total, audit


def main():
    index = ROOT / "README.md"
    readme = index.read_text(encoding="utf-8")
    check_links(index, readme)
    lists = {p.name: p for p in (ROOT / "checklists").glob("*.md")}
    notes = {p.name: p for p in (ROOT / "sources").glob("*.md")}
    require(lists and lists.keys() == notes.keys(),
            f"Check checklist/source pairs: {sorted(lists.keys() ^ notes.keys())}")
    rows = [line for line in readme.splitlines() if "](checklists/" in line]
    require(len(rows) == len(lists), "README needs one row per checklist")
    tasks = items = audit = 0
    for name, path in sorted(lists.items()):
        nt, ni, na = check_pair(path, notes[name])
        matches = [row for row in rows if f"](checklists/{name})" in row]
        require(len(matches) == 1, f"README row missing or repeated for {name}")
        cells = [cell.strip() for cell in matches[0].strip("|").split("|")]
        require(len(cells) == 6 and cells[2:5] == list(map(str, (nt, ni, na)))
                and cells[-1].endswith(f"](sources/{name})"), f"README counts or source for {name}")
        tasks += nt
        items += ni
        audit += na
    summary = f"**{len(lists)} checklists** · **{tasks:,} tasks** · **{items:,} items**"
    require(summary in readme, f"Expected README summary: {summary}")
    print(f"OK: {len(lists)} lists, {tasks} tasks, {items} items with notes, {audit} audit rows.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as error:
        raise SystemExit(f"Validation failed: {error}")
