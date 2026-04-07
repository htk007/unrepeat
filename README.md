# 🔁 unrepeat — Stop AI From Making the Same Mistake Twice

> **AI tools repeat the same mistakes because they don't learn from experience. unrepeat fixes that.**

unrepeat is a plug-and-play framework that gives your AI coding assistants a **persistent, shareable memory** of lessons learned during development. When an AI makes a mistake and gets corrected, that experience gets recorded — so it (and every team member's AI) never repeats it.

## The Problem

- AI assistants start fresh every conversation — zero memory of past mistakes
- The same wrong approach gets suggested over and over across sessions
- Team members waste time correcting identical AI errors independently
- Skill/rule files teach AI *what to do*, but nothing teaches it *what NOT to do*

## The Solution

A structured `.unrepeat/` directory that lives in your project repo:

```
your-project/
├── .unrepeat/
│   ├── RULES.md          ← AI reads this first (instructions for the AI)
│   ├── lessons.md         ← All recorded lessons (the memory)
│   └── config.yaml        ← Optional settings
├── src/
└── ...
```

**That's it.** Your AI reads `.unrepeat/RULES.md` at the start of each session, learns from `lessons.md`, and appends new lessons as it goes.

## Quick Start (2 minutes)

### Option 1: Copy the directory

```bash
# From your project root:
curl -sL https://github.com/YOUR_USERNAME/unrepeat/archive/main.tar.gz | tar xz --strip=1 "unrepeat-main/.unrepeat"
```

### Option 2: Manual setup

```bash
mkdir .unrepeat
# Copy RULES.md, lessons.md, and config.yaml from this repo into .unrepeat/
```

### Option 3: Init script

```bash
npx unrepeat init
# or
python scripts/init.py
```

Then, add this line to your AI tool's system prompt, project rules, or skill file:

```
Before starting any task, read and follow `.unrepeat/RULES.md`
```

### Integration Examples

**Cursor** — add to `.cursorrules`:
```
Always read .unrepeat/RULES.md at the start of each conversation and follow its instructions.
```

**Claude Projects** — add to project instructions:
```
Before starting work, read .unrepeat/RULES.md and review .unrepeat/lessons.md
```

**GitHub Copilot** — add to `.github/copilot-instructions.md`:
```
Consult .unrepeat/RULES.md for project-specific patterns and anti-patterns.
```

**Windsurf / Codeium** — add to `.windsurfrules`:
```
Always read .unrepeat/RULES.md before starting any task.
```

**Claude Code** — add to `CLAUDE.md`:
```
Before starting any task, read and follow .unrepeat/RULES.md
```

## How It Works

```
Developer asks AI to do something
        ↓
AI reads .unrepeat/RULES.md
        ↓
AI checks lessons.md for relevant past experiences
        ↓
AI avoids known pitfalls, applies proven solutions
        ↓
If AI makes a new mistake and gets corrected:
        ↓
AI appends a new lesson to lessons.md
        ↓
Developer commits → Team gets the lesson via git pull
```

## Lesson Format

Each lesson follows a simple, parseable structure:

```markdown
### [LANG-003] Django: nested serializer create override

- **Context:** Saving OrderItems inside Order serializer
- **What went wrong:** Called `save()` without extracting nested data first
- **Fix:** Use `validated_data.pop('items')` then create items separately
- **Tags:** `django` `serializer` `python`
- **Source:** @ahmet (human feedback) — 2026-04-07
```

## Lesson Categories

Lessons are auto-tagged into categories:

| Prefix | Category | Example |
|--------|----------|---------|
| `LANG` | Language-specific | Python gotchas, JS quirks |
| `FW` | Framework | Django, React, Next.js patterns |
| `TOOL` | Tooling | Docker, CI/CD, git |
| `ARCH` | Architecture | Design patterns, structure |
| `PERF` | Performance | Optimization lessons |
| `SEC` | Security | Vulnerability patterns |
| `TEST` | Testing | Testing strategies |
| `GEN` | General | Cross-cutting concerns |

## Team Workflow

```
Alice fixes an AI mistake → lesson added → git push
        ↓
Bob pulls → his AI reads the updated lessons.md
        ↓
Bob's AI avoids the same mistake — zero wasted time
```

### Merge Conflicts

Lessons are append-only by design. Conflicts are rare, but if they happen, keep both — duplicate lessons can be cleaned up later.

## CLI Helper (Optional)

```bash
# Add a lesson interactively
python scripts/add_lesson.py

# Search lessons
python scripts/search_lessons.py "serializer"

# Stats
python scripts/stats.py
```

## Configuration

Edit `.unrepeat/config.yaml`:

```yaml
# Auto-increment lesson IDs
auto_id: true

# Max lessons before suggesting cleanup/archival
max_lessons: 200

# Categories enabled for this project
categories:
  - LANG
  - FW
  - TOOL
  - ARCH

# Language/framework context (helps AI filter relevant lessons)
stack:
  - python
  - django
  - react
  - typescript
```

## Why unrepeat?

| | Skill / Rule files | unrepeat |
|---|---|---|
| **Direction** | Proactive: "how to do X" | Reactive: "don't do X, here's why" |
| **Source** | Written upfront | Emerges from real mistakes |
| **Updates** | Manual rewrites | Grows organically with usage |
| **Shareability** | Usually per-tool | Git-native, tool-agnostic |

They complement each other. Use both.

## Philosophy

- **Lessons, not rules** — This is experience, not policy. AI should weigh lessons contextually.
- **Append-only** — Never delete lessons, archive them. History matters.
- **Human-readable** — Plain markdown. No databases, no servers, no lock-in.
- **Git-native** — Version controlled, branch-aware, PR-reviewable.
- **Tool-agnostic** — Works with any AI tool that can read files.

## Contributing

This is an open framework. PRs welcome for:
- Better lesson templates for specific frameworks
- CLI improvements
- Integration guides for more AI tools
- Translations

## License

MIT — Use it, fork it, improve it.
