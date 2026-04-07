#!/usr/bin/env python3
"""Show unrepeat lesson statistics."""

import os
import re
from collections import Counter

LESSONS_PATH = os.path.join(os.path.dirname(__file__), "..", ".unrepeat", "lessons.md")


def main():
    if not os.path.exists(LESSONS_PATH):
        print(f"Error: {LESSONS_PATH} not found.")
        return

    with open(LESSONS_PATH, "r") as f:
        content = f.read()

    ids = re.findall(r"### \[([A-Z]+)-\d+\]", content)
    severities = re.findall(r"\*\*Severity:\*\* `(\w+)`", content)
    tags = re.findall(r"`([a-z0-9_-]+)`", content)
    sources = re.findall(r"\*\*Source:\*\* (.+?)—", content)

    total = len(ids)
    print(f"📊 unrepeat Stats\n")
    print(f"Total lessons: {total}\n")

    print("By category:")
    for cat, count in Counter(ids).most_common():
        print(f"  {cat}: {count}")

    print("\nBy severity:")
    for sev, count in Counter(severities).most_common():
        print(f"  {sev}: {count}")

    print(f"\nTop tags:")
    sev_names = {"critical", "major", "minor", "tip"}
    filtered = [t for t in tags if t not in sev_names]
    for tag, count in Counter(filtered).most_common(10):
        print(f"  {tag}: {count}")

    print(f"\nContributors:")
    for src, count in Counter(s.strip() for s in sources).most_common():
        print(f"  {src}: {count}")


if __name__ == "__main__":
    main()
