---
index_schema: context-navigator/v1
updated: 2026-05-08
scope: apps
kind: project
---

# Apps Index

> Updated: 2026-05-08. Toy app inventory for the minimal workspace.

## Read First

Read this index when:
- the user asks about apps, projects, or product docs
- the root context map routes you here

Do not use this index for:
- documentation system decisions -> read `../decisions/INDEX.md`
- research notes -> read `../notes/INDEX.md`

## Overview

The workspace currently has one toy app: Tiny CRM.

## Authority Sources

| Topic | File / path | When to read in full |
|---|---|---|
| Tiny CRM | `tiny-crm/README.md` | User asks what the app does, how it is organized, or what docs exist |

## Task Routing

| User intent | First read | Then read if needed | Do not read first |
|---|---|---|---|
| Understand app inventory | `apps/INDEX.md` | Specific app README | Decision log |
| Understand Tiny CRM | `tiny-crm/README.md` | Future `docs/INDEX.md` if created | Other workspace domains |

## Current Gaps

- Tiny CRM has no `docs/` folder because the README is enough for this example.

## Maintenance Rules

- Update this index when a toy app is added, archived, or renamed.
- Add a child docs index only when an app has durable docs beyond its README.
- Keep app implementation details in the app README or docs.
