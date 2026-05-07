# Maintenance Rules

> Date: 2026-05-07

Use these rules when an indexed Markdown workspace changes over time.

## Growth Gate

Before creating a durable new directory, document series, or project surface, create an entry contract first:

- `README.md` for projects, tools, and repositories
- `INDEX.md` for knowledge domains, docs folders, decision logs, and recurring document series
- `CONTEXT.md` for a workspace-level map

The entry contract should describe scope, authority sources, directory layout, task routing, known gaps, and maintenance rules before durable body files accumulate.

## When to Add a Child Index

Add a child `INDEX.md` or `README.md` when any of these are true:

- A subfolder has more than a handful of durable Markdown files.
- A folder contains both current authority and historical/archive material.
- A folder starts receiving recurring reports, reviews, or decision records.
- Agents have twice needed to list files manually to understand the same area.
- New contributors would not know which file is current.

## Update Triggers

Update the nearest index when you:

- add a durable document
- move or rename a durable document
- archive a document that was previously current
- add a new recurring document series
- add a new project, domain, or decision log
- change which file is authoritative
- discover a missing or stale route while answering a task

## Keep Indexes Useful

Good indexes are routing tables. Avoid turning them into summaries of everything.

Prefer:

- short scope statements
- explicit authority paths
- task-routing tables
- current known gaps
- links to detailed documents

Avoid:

- copying long excerpts from body documents
- listing every minor file
- mixing current authority with superseded history
- creating empty directories to look complete
- letting archive material appear as a default reading path

## Staleness Review

During periodic maintenance, check:

- Are all authority paths still real?
- Are archived or superseded files clearly marked?
- Do new body files appear in the correct index?
- Did any folder grow enough to need its own index?
- Are gaps still intentional, or should they become tasks?

Do not fix staleness by scanning everything on every task. Fix the index so future tasks start cleanly.
