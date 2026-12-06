
#!/usr/bin/env python3
"""Checks every skill in skills/ against SPEC.md and can rebuild skills.json.

Usage:
    python3 scripts/validate.py
    python3 scripts/validate.py --build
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

    if (
        len(value) >= 2
        and value[0] == value[-1]
        and value[0] in ("'", '"')
    ):
        value = value[1:-1]

    return value


def parse_frontmatter(text):
    """Parse basic YAML-style frontmatter."""

    lines = text.replace("\r\n", "\n").replace("\r", "\n").split("\n")

    if not lines or lines[0].strip() != "---":
        return None

    end = next(
        (i for i in range(1, len(lines)) if lines[i].strip() == "---"),
        None
    )

    if end is None:
        return None

    data = {}
    current = None

    for line in lines[1:end]:

        if not line.strip() or line.lstrip().startswith("#"):
            continue

        if line.startswith((" ", "\t")):
            if current and isinstance(data.get(current), dict):
                if ":" in line:
                    key, value = line.strip().split(":", 1)
                    data[current][key.strip()] = clean(value)

            continue

        if ":" not in line:
            continue

        key, value = line.split(":", 1)
        key = key.strip()

        if not key:
            continue

        if not value.strip():
            data[key] = {}
            current = key
        else:
            data[key] = clean(value)
            current = None

    return data


def validate_skill(folder):
    """Returns (errors, index entry)."""

    errors = []
    skill_file = folder / "SKILL.md"

    if not skill_file.is_file():
        return [f"skills/{folder.name}: SKILL.md is missing"], None

    for path in sorted(folder.rglob("*")):

        if path.is_dir() or path.name.startswith("."):
            continue

        rel = path.relative_to(ROOT).as_posix()

        if path.suffix.lower() not in ALLOWED_EXTENSIONS:
            errors.append(
                f"{rel}: only .md and .txt files are allowed"
            )

        try:
            if path.stat().st_size > MAX_FILE_BYTES:
                errors.append(f"{rel}: file is larger than 20 KB")
        except OSError as exc:
            errors.append(f"{rel}: cannot access file: {exc}")

    try:
        text = skill_file.read_text(encoding="utf-8")
    except (UnicodeDecodeError, OSError) as exc:
        return errors + [
            f"skills/{folder.name}/SKILL.md: cannot read file: {exc}"
        ], None

    meta = parse_frontmatter(text)

    if meta is None:
        errors.append(
            f"skills/{folder.name}/SKILL.md: invalid or missing frontmatter"
        )
        return errors, None

    name = meta.get("name", "")
    description = meta.get("description", "")

    if not isinstance(name, str):
        errors.append(f"skills/{folder.name}/SKILL.md: name must be a string")
        name = ""

    if not isinstance(description, str):
        errors.append(
            f"skills/{folder.name}/SKILL.md: description must be a string"
        )
        description = ""

    where = f"skills/{folder.name}/SKILL.md"

    if not name:
        errors.append(f"{where}: name field is missing")
    else:
        if not NAME_RE.fullmatch(name):
            errors.append(
                f"{where}: name must contain only lowercase letters, numbers and hyphens"
            )

        if len(name) > MAX_NAME_LEN:
            errors.append(
                f"{where}: name exceeds {MAX_NAME_LEN} characters"
            )

        if name != folder.name:
            errors.append(
                f"{where}: name '{name}' must match folder '{folder.name}'"
            )

    if not description:
        errors.append(f"{where}: description field is missing")
    elif len(description) > MAX_DESC_LEN:
        errors.append(
            f"{where}: description exceeds {MAX_DESC_LEN} characters"
        )

    metadata = meta.get("metadata", {})

    if metadata is None:
        metadata = {}

    if not isinstance(metadata, dict):
        errors.append(f"{where}: metadata must be a mapping")
        metadata = {}

    author = metadata.get("author", "")

    if not isinstance(author, str):
        errors.append(f"{where}: metadata.author must be a string")
        author = ""

    if errors:
        return errors, None

    entry = {
        "id": name,
        "name": name.replace("-", " ").title(),
        "description": description,
        "author": author,
        "path": f"skills/{folder.name}/SKILL.md",
    }

    return errors, entry


def main():
    build = "--build" in sys.argv

    if not SKILLS_DIR.is_dir():
        print("ERROR: skills/ folder was not found")
        return 1

    errors = []
    entries = []

    try:
        folders = sorted(SKILLS_DIR.iterdir())
    except OSError as exc:
        print(f"ERROR: cannot access skills/: {exc}")
        return 1

    for item in folders:

        if item.name.startswith("."):
            continue

        if item.is_file():
            errors.append(
                f"skills/{item.name}: files are not allowed directly inside skills/"
            )
            continue

        if not item.is_dir():
            continue

        skill_errors, entry = validate_skill(item)

        errors.extend(skill_errors)

        if entry is not None:
            entries.append(entry)

    if errors:
        print("\nProblems found:\n")

        for message in errors:
            print(f"  - {message}")

        print(f"\n{len(errors)} problem(s). Fix them and try again.")
        return 1

    print(f"OK: {len(entries)} skills checked, no problems found.")

    if build:
        index = {
            "version": 1,
            "skills": entries,
        }

        try:
            INDEX_FILE.write_text(
                json.dumps(index, indent=2, ensure_ascii=False) + "\n",
                encoding="utf-8",
            )
        except OSError as exc:
            print(f"ERROR: cannot write skills.json: {exc}")
            return 1

        print("skills.json was rewritten.")

    return 0


if __name__ == "__main__":
    sys.exit(main())
