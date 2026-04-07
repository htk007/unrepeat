# unrepeat — Rules for AI Assistants

> **Read this file at the start of every conversation or task.**

You are working on a project that uses **unrepeat** — a collective experience memory system. Your job is to learn from past mistakes and contribute new lessons when you discover something worth remembering.

## Step 1: Review Past Lessons

Before starting any task, read `.unrepeat/lessons.md` in this project. Pay special attention to:
- Lessons tagged with technologies relevant to the current task
- Recent lessons (they reflect the current state of the project)
- Lessons with high severity (`critical` or `major`)

## Step 2: Apply What You've Learned

When working on a task:
- **Check** if any existing lesson is relevant before choosing an approach
- **Avoid** patterns that have been recorded as problematic
- **Prefer** solutions that are recorded as proven fixes
- **Mention** when you're applying a lesson: *"Based on lesson [FW-012], I'll use X instead of Y"*

## Step 3: Record New Lessons

When any of these happen, **add a new lesson** to `.unrepeat/lessons.md`:

1. **You make a mistake** and the developer corrects you
2. **An approach fails** and you find a better one through trial and error
3. **The developer shares a non-obvious insight** about the project or stack
4. **A dependency or tool behaves unexpectedly** in this project's context
5. **You discover a pattern** that works particularly well here

### Lesson Template

Append this to the end of `lessons.md`:

```markdown
### [CATEGORY-NNN] Short descriptive title

- **Context:** What were you trying to do?
- **What went wrong:** What happened or what was the mistake?
- **Fix:** What's the correct approach?
- **Severity:** `critical` | `major` | `minor` | `tip`
- **Tags:** `tag1` `tag2` `tag3`
- **Source:** @username (human feedback) | self-discovered — YYYY-MM-DD
```

### Category Prefixes

| Prefix | Use for |
|--------|---------|
| `LANG` | Language-specific pitfalls (Python, JS, TS, etc.) |
| `FW` | Framework-specific (Django, React, Next.js, etc.) |
| `TOOL` | Tooling (Docker, CI, git, package managers) |
| `ARCH` | Architecture and design decisions |
| `PERF` | Performance and optimization |
| `SEC` | Security concerns |
| `TEST` | Testing patterns |
| `GEN` | General / cross-cutting |

### Severity Guide

- **critical** — Will cause bugs, data loss, or security issues if ignored
- **major** — Significant time waste or incorrect behavior
- **minor** — Suboptimal but functional
- **tip** — Nice-to-know, best practice

## Step 4: ID Assignment

Use the next available ID in the category. Check existing lessons to find the latest number. Example: if `FW-005` exists, the next framework lesson is `FW-006`.

## Important Principles

1. **Be specific.** "Don't do X" is useless. "Don't do X because Y happens; do Z instead" is a lesson.
2. **Be honest.** If you caused the error, say so. The point is learning, not blame.
3. **Keep it brief.** Each lesson should be scannable in 10 seconds.
4. **Don't duplicate.** If a similar lesson exists, update it instead of creating a new one.
5. **Respect the format.** Consistent formatting makes lessons searchable and parseable.
6. **Ask when unsure.** If you're not sure whether something is lesson-worthy, ask the developer.
