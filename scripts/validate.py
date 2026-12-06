#!/usr/bin/env python3
"""Checks every skill in skills/ against SPEC.md and can rebuild skills.json.

Usage:
    python3 scripts/validate.py           check all skills
    python3 scripts/validate.py --build   check all skills, then rewrite skills.json
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"
INDEX_FILE = ROOT / "skills.json"

MAX_FILE_BYTES = 20 * 1024
MAX_NAME_LEN = 64
MAX_DESC_LEN = 500
NAME_RE = re.compile(r"^[a-z0-9-]+$")
ALLOWED_EXTENSIONS = {".md", ".txt"}


def clean(value):
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in ("'", '"'):
        value = value[1:-1]
    return value


def parse_frontmatter(text):
    """Reads the block between the two --- lines. Returns a dict or None."""
    lines = text.replace("\r\n", "\n").split("\n")
    if not lines or lines[0].strip() != "---":
        return None
    end = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end = i
            break
    if end is None:
        return None

    data = {}
    current = None
    for line in lines[1:end]:
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if line.startswith((" ", "\t")):
            if current and isinstance(data.get(current), dict) and ":" in line:
                key, value = line.split(":", 1)
                data[current][key.strip()] = clean(value)
            continue
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        key = key.strip()
        if value.strip() == "":
            data[key] = {}
            current = key
        else:
            data[key] = clean(value)
            current = None
    return data


def validate_skill(folder):
    """Returns (list of error messages, index entry or None)."""
    errors = []
    skill_file = folder / "SKILL.md"

    if not skill_file.is_file():
        return [f"skills/{folder.name}: SKILL.md is missing"], None

    for path in sorted(folder.rglob("*")):
        if path.is_dir() or path.name.startswith("."):
            continue
        rel = path.relative_to(ROOT).as_posix()
        if path.suffix.lower() not in ALLOWED_EXTENSIONS:
            errors.append(f"{rel}: this file type is not allowed (only .md and .txt)")
        if path.stat().st_size > MAX_FILE_BYTES:
            errors.append(f"{rel}: file is larger than 20 KB")

    try:
        text = skill_file.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        errors.append(f"skills/{folder.name}/SKILL.md: must be UTF-8 text")
        return errors, None

    meta = parse_frontmatter(text)
    if meta is None:
        errors.append(
            f"skills/{folder.name}/SKILL.md: frontmatter is missing. "
            "The file must start with a line of three dashes, and the block must end with another."
        )
        return errors, None

    name = meta.get("name", "")
    description = meta.get("description", "")
    where = f"skills/{folder.name}/SKILL.md"

    if not name:
        errors.append(f"{where}: the name field is missing")
    else:
        if not NAME_RE.match(name):
            errors.append(f"{where}: name must use only lowercase English letters, numbers and hyphens")
        if len(name) > MAX_NAME_LEN:
            errors.append(f"{where}: name is longer than {MAX_NAME_LEN} characters")
        if name != folder.name:
            errors.append(f"{where}: name '{name}' must be identical to the folder name '{folder.name}'")

    if not description:
        errors.append(f"{where}: the description field is missing")
    elif len(description) > MAX_DESC_LEN:
        errors.append(f"{where}: description is {len(description)} characters, the limit is {MAX_DESC_LEN}")

    if errors:
        return errors, None

    metadata = meta.get("metadata", {})
    author = metadata.get("author", "") if isinstance(metadata, dict) else ""
    version = metadata.get("version", "") if isinstance(metadata, dict) else ""
    entry = {
        "id": name,
        "name": name.replace("-", " ").title(),
        "description": description,
        "author": author,
        "version": version,
        "path": f"skills/{folder.name}/SKILL.md",
    }
    return errors, entry


def main():
    build = "--build" in sys.argv

    if not SKILLS_DIR.is_dir():
        print("ERROR: the skills/ folder was not found")
        return 1

    errors = []
    entries = []

    for item in sorted(SKILLS_DIR.iterdir()):
        if item.name.startswith("."):
            continue
        if item.is_file():
            errors.append(f"skills/{item.name}: files are not allowed directly inside skills/")
            continue
        skill_errors, entry = validate_skill(item)
        errors.extend(skill_errors)
        if entry:
            entries.append(entry)

    if errors:
        print("Problems found:\n")
        for message in errors:
            print(f"  - {message}")
        print(f"\n{len(errors)} problem(s). Fix them and try again.")
        return 1

    print(f"OK: {len(entries)} skills checked, no problems found.")

    if build:
        index = {"version": 1, "skills": entries}
        INDEX_FILE.write_text(
            json.dumps(index, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
        )
        print("skills.json was rewritten.")

    return 0


if __name__ == "__main__":
    sys.exit(main())
