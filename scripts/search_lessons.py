#!/usr/bin/env python3
"""Search unrepeat lessons by keyword or tag."""

import os
import re
import sys

LESSONS_PATH = os.path.join(os.path.dirname(__file__), "..", ".unrepeat", "lessons.md")


def parse_lessons(content: str) -> list[dict]:
    lessons = []
    blocks = re.split(r"(?=^### \[)", content, flags=re.MULTILINE)
    for block in blocks:
        block = block.strip()
        if not block.startswith("### ["):
            continue
        header = re.match(r"### \[([^\]]+)\] (.+)", block)
        if header:
            lessons.append({
                "id": header.group(1),
                "title": header.group(2),
                "body": block,
            })
    return lessons


def main():
    if len(sys.argv) < 2:
        print("Usage: python search_lessons.py <keyword>")
        sys.exit(1)

    query = " ".join(sys.argv[1:]).lower()

    if not os.path.exists(LESSONS_PATH):
        print(f"Error: {LESSONS_PATH} not found.")
        sys.exit(1)

    with open(LESSONS_PATH, "r") as f:
        content = f.read()

    lessons = parse_lessons(content)
    matches = [l for l in lessons if query in l["body"].lower()]

    if not matches:
        print(f"No lessons found for '{query}'")
        return

    print(f"Found {len(matches)} lesson(s) for '{query}':\n")
    for l in matches:
        print(f"  [{l['id']}] {l['title']}")
    print()

    if input("Show full details? (y/n): ").strip().lower() == "y":
        for l in matches:
            print(f"\n{l['body']}")


if __name__ == "__main__":
    main()
