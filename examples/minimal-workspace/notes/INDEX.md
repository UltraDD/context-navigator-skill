---
index_schema: context-navigator/v1
updated: 2026-05-08
scope: notes
kind: notes
---

# Notes Index

> Updated: 2026-05-08. Research and working notes for the minimal workspace.

## Read First

Read this index when:
- the user asks what research notes exist
- the root context map routes note discovery here

Do not use this index for:
- current app facts -> read `../apps/INDEX.md`
- adopted architecture decisions -> read `../decisions/INDEX.md`

## Authority Sources

| Topic | File / path | When to read in full |
|---|---|---|
| LLM navigation notes | `research/2026-05-07-llm-navigation-notes.md` | User asks about early research observations |

## Task Routing

| User intent | First read | Then read if needed | Do not read first |
|---|---|---|---|
| Find research notes | `notes/INDEX.md` | Specific research note | Decisions |
| Ask what is current | `CONTEXT.md` or a domain index | Authority source | Research notes |

## Current Gaps

- `research/` has only one note. Add `research/INDEX.md` only if it grows.

## Maintenance Rules

- Update this index when durable notes are added, moved, or archived.
- Add `research/INDEX.md` only after the research folder has several durable notes.
- Do not route current app facts through research notes.
