"""Check the Markdown index against the repository catalog without network access."""

from collections import Counter
from pathlib import Path
import re


ROOT = Path(__file__).resolve().parent
CATALOG = "arex-chem-pharma-500.md"
INDEX_ROW = re.compile(
    rf"(?m)^\|\s*\[[^]]+\]\({re.escape(CATALOG)}#([\w-]+)\)\s*\|\s*(\d+)\s*\|$"
)
REPO_LINK = re.compile(r"\[([\w.-]+/[\w.-]+)\]\(https://github\.com/([\w.-]+/[\w.-]+)\)")


def check_catalog(readme, catalog):
    errors = []
    expected = {}
    for match in INDEX_ROW.finditer(readme):
        anchor, count = match.groups()
        if anchor in expected:
            errors.append(f"README.md: duplicate section link #{anchor}")
        expected[anchor] = int(count)
    if not expected:
        errors.append("README.md: no catalog section links found")

    section = None
    counts = Counter()
    seen = {}
    for number, line in enumerate(catalog.splitlines(), 1):
        anchor = re.fullmatch(r'<a name="([\w-]+)"></a>', line.strip())
        if anchor:
            section = anchor[1]
            if section in counts:
                errors.append(f"{CATALOG}:{number}: duplicate anchor #{section}")
            counts.setdefault(section, 0)
        elif re.match(r"^\|\s*\[", line):
            fields = re.split(r"(?<!\\)\|", line.strip().strip("|"))
            link = REPO_LINK.fullmatch(fields[0].strip())
            if len(fields) != 4 or not link or link[1].lower() != link[2].lower():
                errors.append(f"{CATALOG}:{number}: invalid repository row or GitHub link")
                continue
            if not fields[1].strip().isdecimal() or fields[3].strip() not in {"✅", "⚠️"}:
                errors.append(f"{CATALOG}:{number}: invalid star count or packaging label")
            if section is None:
                errors.append(f"{CATALOG}:{number}: missing section anchor")
                continue
            name = link[2].lower()
            if name in seen:
                errors.append(f"{CATALOG}:{number}: {name} also appears on line {seen[name]}")
            else:
                seen[name] = number
            counts[section] += 1

    for anchor in sorted(expected.keys() | counts.keys()):
        if anchor not in counts:
            errors.append(f"README.md: link to missing section #{anchor}")
        elif anchor not in expected:
            errors.append(f"README.md: missing link to #{anchor}")
        elif counts[anchor] != expected[anchor]:
            errors.append(f"#{anchor}: index lists {expected[anchor]}, catalog has {counts[anchor]}")
    if len(seen) != 500:
        errors.append(f"{CATALOG}: expected 500 unique repositories, found {len(seen)}")
    return len(seen), len(counts), errors


if __name__ == "__main__":
    total, sections, errors = check_catalog(
        (ROOT / "README.md").read_text(encoding="utf-8-sig"),
        (ROOT / CATALOG).read_text(encoding="utf-8-sig"),
    )
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"OK: {total} unique repositories across {sections} sections.")
