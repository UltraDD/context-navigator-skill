---
index_schema: context-navigator/v1
updated: 2026-05-08
scope: minimal-workspace
kind: root
---

# Minimal Workspace Context Map

> Updated: 2026-05-08. This toy workspace demonstrates Context Navigator on a small Markdown knowledge base.

## Read First

Read this file when:
- you need to understand the whole workspace
- the user asks where project, decision, or note materials live
- no smaller domain index is already known

Do not use this file for:
- implementation details of Tiny CRM -> read `apps/tiny-crm/README.md`
- why index-first navigation was chosen -> read `decisions/INDEX.md`

## Overview

This workspace contains one toy app, one decision log, and one notes area. The goal is to show routing behavior, not to model a complete company wiki.

## Authority Sources

| Topic | File / path | When to read in full |
|---|---|---|
| App inventory | `apps/INDEX.md` | User asks about projects or app docs |
| Decision log | `decisions/INDEX.md` | User asks why a documentation choice was made |
| Notes inventory | `notes/INDEX.md` | User asks about research notes |

## Task Routing

| User intent | First read | Then read if needed | Do not read first |
|---|---|---|---|
| Understand the workspace | `CONTEXT.md` | Relevant domain index | Every Markdown file |
| Learn about Tiny CRM | `apps/INDEX.md` | `apps/tiny-crm/README.md` | `notes/` |
| Trace index-first decision | `decisions/INDEX.md` | `decisions/2026-05-07-index-first-navigation.md` | App README |
| Find research notes | `notes/INDEX.md` | One note under `notes/research/` | Decision records |

## Current Gaps

- This example has no archive or raw data areas because they are not needed.
- `notes/research/` has only one file, so it does not need a child index yet.

## Maintenance Rules

- Update this map when a new top-level durable area is added.
- Keep this file focused on routing; put local details in child indexes.
- Run `skill/context-navigator/scripts/validate_indexes.py examples/minimal-workspace` after index changes.
