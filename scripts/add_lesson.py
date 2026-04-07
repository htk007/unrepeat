#!/usr/bin/env python3
"""Add a new lesson to .unrepeat/lessons.md interactively."""

import os
import re
import sys
from datetime import date

LESSONS_PATH = os.path.join(os.path.dirname(__file__), "..", ".unrepeat", "lessons.md")

CATEGORIES = {
    "LANG": "Language-specific pitfalls",
    "FW": "Framework-specific",
    "TOOL": "Tooling (Docker, CI, git)",
    "ARCH": "Architecture & design",
    "PERF": "Performance",
    "SEC": "Security",
    "TEST": "Testing",
    "GEN": "General",
}

SEVERITIES = ["critical", "major", "minor", "tip"]


def get_next_id(content: str, category: str) -> str:
    pattern = rf"\[{category}-(\d+)\]"
    ids = [int(m) for m in re.findall(pattern, content)]
    next_num = max(ids, default=0) + 1
    return f"{category}-{next_num:03d}"


def main():
    if not os.path.exists(LESSONS_PATH):
        print(f"Error: {LESSONS_PATH} not found. Run from project root.")
        sys.exit(1)

    with open(LESSONS_PATH, "r") as f:
        content = f.read()

    print("📝 unrepeat — Add a new lesson\n")

    # Category
    print("Categories:")
    for i, (key, desc) in enumerate(CATEGORIES.items(), 1):
        print(f"  {i}. {key} — {desc}")
    choice = input("\nCategory number: ").strip()
    try:
        category = list(CATEGORIES.keys())[int(choice) - 1]
    except (ValueError, IndexError):
        print("Invalid choice.")
        sys.exit(1)

    lesson_id = get_next_id(content, category)

    title = input("Short title: ").strip()
    context = input("Context (what were you trying to do?): ").strip()
    wrong = input("What went wrong: ").strip()
    fix = input("Fix / correct approach: ").strip()

    # Severity
    print(f"\nSeverity: {', '.join(SEVERITIES)}")
    severity = input("Severity: ").strip().lower()
    if severity not in SEVERITIES:
        severity = "minor"

    tags = input("Tags (space-separated): ").strip()
    source = input("Source (@username or 'self-discovered'): ").strip() or "self-discovered"

    today = date.today().isoformat()

    lesson = f"""
### [{lesson_id}] {title}

- **Context:** {context}
- **What went wrong:** {wrong}
- **Fix:** {fix}
- **Severity:** `{severity}`
- **Tags:** {' '.join(f'`{t}`' for t in tags.split())}
- **Source:** {source} — {today}
"""

    with open(LESSONS_PATH, "a") as f:
        f.write(lesson)

    print(f"\n✅ Lesson [{lesson_id}] added to .unrepeat/lessons.md")


if __name__ == "__main__":
    main()
