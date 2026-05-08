# Maintenance Rules

> Date: 2026-05-08

Use these rules when an indexed Markdown workspace changes over time.

Maintain mode is deliberately smaller than Bootstrap. Its job is to repair the closest affected route, not to redesign the whole workspace.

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

## Maintain Mode Triggers

Enter Maintain mode only when an existing index system is present and at least one trigger is concrete.

Update the nearest index when:

- add a durable document
- move or rename a durable document
- delete a durable document that was indexed
- archive a document that was previously current
- add a new recurring document series
- add a new project, domain, or decision log
- change which file is authoritative
- discover a missing or stale route while answering a task
- validation reports a missing required section, invalid schema field, or broken local path

Do not enter Maintain mode merely because the user says "the workspace is a little messy." Ask for the target area or treat it as a Bootstrap planning discussion if no index system exists.

## Staleness Tests

An index is stale when one or more checks fail:

| Check | Stale signal | Repair |
|---|---|---|
| Local paths | A path named in Authority Sources, Task Routing, or Markdown links no longer exists | Update, remove, or mark archived path |
| Durable additions | New durable Markdown files are not reachable from the nearest relevant index | Add route or gap note |
| Authority | The current source of truth changed but the index still points to the old file | Update authority row and out-of-scope routes |
| Growth | A child folder now has more than a handful of durable docs or mixed current/archive material | Add or propose a child index |
| Schema | `CONTEXT.md` or `INDEX.md` misses required frontmatter or required sections | Adopt `context-navigator/v1` schema or document legacy status |
| Recency | Visible or frontmatter `updated` date is older than a known doc move, archive, or authority change | Refresh date after real content change |

Do not rely on timestamps alone. A newer body file does not always mean the index is stale; it matters only when the new file changes routing, authority, gaps, or maintenance rules.

## Maintain Workflow

1. **Confirm scope.** Use the user's named folder or the current working directory. Do not expand above it.
2. **Find the nearest entry.** Prefer `CONTEXT.md`, then local `INDEX.md`, then an established `README.md`.
3. **Identify the concrete delta.** Use the user's stated change, Git status/diff if available, or a one-level directory inventory. Do not recursively scan all Markdown files by default.
4. **Read only affected sources.** Read the nearest index and the moved/added/renamed docs needed to route correctly.
5. **Patch the route.** Update authority tables, task-routing rows, out-of-scope redirects, current gaps, and maintenance rules. Keep summaries short.
6. **Validate.** Run `scripts/validate_indexes.py <workspace-root>` when the workspace has adopted the schema. If it has not, manually check required sections and local links.
7. **Report.** List updated indexes, checked paths, skipped areas, and any remaining gaps.

## Update Scope

Prefer the smallest safe edit:

| Change | Usually update |
|---|---|
| One doc added under a domain | That domain `INDEX.md` |
| One doc moved or renamed | The old parent index and new parent index, if both exist |
| A new project/app appears | Root map plus project group index |
| A decision record is added | Decision log index |
| Authority source changes | The nearest index that routes to that authority |
| Folder grows into a new durable surface | Parent index, plus a new child `INDEX.md` after confirmation |

Avoid broad rewrites during Maintain. If the needed repair becomes a full reorganization, stop and propose a Bootstrap or redesign plan.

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

## Maintain Report Template

```markdown
Updated indexes:
- `docs/INDEX.md` -- added route for `architecture/payment-flow.md`

Checked:
- `docs/architecture/payment-flow.md`
- `docs/INDEX.md`

Skipped:
- `archive/` -- historical material, not part of this route

Remaining gaps:
- `docs/runbooks/` has enough durable docs to deserve a child index later.

Validation:
- `python scripts/validate_indexes.py .` passed.
```
