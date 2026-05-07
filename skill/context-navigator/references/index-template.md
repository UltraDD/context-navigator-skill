# Index Template

> Date: 2026-05-07

Use this template when creating or reviewing a durable Markdown index for a workspace, domain, project, docs folder, decision log, or recurring document series.

An index is a routing surface, not a second copy of every document. Keep it short enough that an agent can read it first on every relevant task.

## Template

```markdown
# {Scope} Index

> Updated: YYYY-MM-DD. One sentence describing what this index covers.

## Read First

Read this index when:
- {task or question type}
- {task or question type}

Do not use this index for:
- {out-of-scope topic} -> read `{other-entry}` instead
- {out-of-scope topic} -> read `{other-entry}` instead

## Overview

{One short paragraph describing the scope, its purpose, and how it relates to parent or child areas.}

## Authority Sources

| Topic | File / path | When to read in full |
|---|---|---|
| {topic} | `{path}` | {condition} |

## Directory Layout

| Slot | Path | Rule |
|---|---|---|
| Entry | `INDEX.md` or `README.md` | This routing file |
| Authority | `{path}` | Stable sources used for decisions |
| Decisions | `{path}` | Why important choices were made |
| Archive | `{path}` | Historical material, not read by default |

## Task Routing

| User intent | First read | Then read if needed | Do not read first |
|---|---|---|---|
| {intent} | `{index-or-authority}` | `{body-file-or-folder}` | `{low-priority-area}` |

## Current Gaps

- {Known missing index, stale document, or intentionally deferred structure}

## Maintenance Rules

- Update this index when adding, moving, archiving, or renaming durable documents.
- Keep summaries short; link to authority instead of copying it.
- Add a child `INDEX.md` when a subfolder grows beyond a handful of durable Markdown files.
```

## Slot Guide

| Slot | Meaning | Common paths |
|---|---|---|
| Entry | The first file an agent reads | `README.md`, `INDEX.md`, `CONTEXT.md` |
| Authority | Current sources used for action or decisions | `README.md`, `policy.md`, `schema.md` |
| Decisions | Why something was chosen | `decisions/`, `ADR/` |
| Raw | Original facts, exports, or logs | `raw/`, `exports/`, `data/` |
| Analysis | One-time or dated analysis | `analysis/`, `reports/` |
| Reviews | Recurring retrospectives | `reviews/`, `weekly/` |
| Archive | Historical or superseded material | `archive/` |
| Scripts | Repeatable tools | `scripts/`, `tools/` |
| Assets | Media or templates | `assets/`, `templates/` |

Do not create empty slots for neatness. Add a slot only when it has a real document or an imminent use.

## Quality Check

An index is healthy when another agent can answer these questions after reading it:

- What does this area cover?
- What is outside this area?
- Which files are authority sources?
- Which files are historical or low priority?
- Where should a common task begin?
- What known gaps should not trigger a full recursive scan?
