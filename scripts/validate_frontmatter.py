"""Quick local check for Agent Skills frontmatter (to-md)."""
from __future__ import annotations

import re
import sys
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent
SKILL_MD = SKILL_DIR / "SKILL.md"


def main() -> int:
    text = SKILL_MD.read_text(encoding="utf-8")
    match = re.match(r"^---\r?\n(.*?)\r?\n---", text, re.DOTALL)
    if not match:
        print("FAIL: missing YAML frontmatter")
        return 1

    fields: dict[str, str] = {}
    for line in match.group(1).splitlines():
        if ":" in line and not line.startswith(" "):
            key, _, value = line.partition(":")
            fields[key.strip()] = value.strip().strip('"')

    name = fields.get("name", "")
    if name != "to-md":
        print(f"FAIL: name must be 'to-md', got {name!r}")
        return 1
    if SKILL_DIR.name != "to-md":
        print(f"FAIL: directory must be 'to-md', got {SKILL_DIR.name!r}")
        return 1
    desc = fields.get("description", "")
    if len(desc) < 20:
        print("FAIL: description too short")
        return 1

    print("OK: frontmatter valid")
    print(f"  name: {name}")
    print(f"  description: {len(desc)} chars")
    return 0


if __name__ == "__main__":
    sys.exit(main())
