#!/usr/bin/env python3
"""Initialize .unrepeat in the current project directory."""

import os
import shutil
import sys

TEMPLATE_DIR = os.path.join(os.path.dirname(__file__), "..", ".unrepeat")
TARGET_DIR = os.path.join(os.getcwd(), ".unrepeat")


def main():
    if os.path.exists(TARGET_DIR):
        print("⚠️  .unrepeat/ already exists in this directory.")
        if input("Overwrite? (y/n): ").strip().lower() != "y":
            print("Aborted.")
            sys.exit(0)
        shutil.rmtree(TARGET_DIR)

    shutil.copytree(TEMPLATE_DIR, TARGET_DIR)
    print("✅ .unrepeat/ created successfully!")
    print()
    print("Next steps:")
    print("  1. Edit .unrepeat/config.yaml to set your tech stack")
    print("  2. Add this to your AI tool's rules:")
    print('     "Before starting any task, read .unrepeat/RULES.md"')
    print("  3. git add .unrepeat/ && git commit -m 'Add unrepeat framework'")
    print()


if __name__ == "__main__":
    main()
