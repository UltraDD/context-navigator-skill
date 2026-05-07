# Navigation Checklist

> Date: 2026-05-07

Use this checklist while answering a discovery, synthesis, architecture, or decision-tracing request in a Markdown workspace.

## Task-Time Checklist

1. Restate the target in one sentence.
2. Identify the smallest likely entry point.
3. Read that entry point before reading body documents.
4. Extract candidate paths, authority sources, and exclusions from the index.
5. Pick 1-3 body files that are directly relevant.
6. Read those files in full.
7. Decide whether the answer has enough evidence.
8. If not, expand one level through an index or a linked authority source.
9. Answer with a source note.
10. Report missing indexes as gaps instead of silently broadening the scan.

## Source Note Patterns

Use a compact note for substantial discovery work:

```markdown
Read indexes: `CONTEXT.md`, `apps/INDEX.md`
Read full files: `apps/tiny-crm/README.md`
Not expanded: `archive/`, unrelated app docs
Gaps: `notes/research/` has no child index
```

Use a sentence for small tasks:

```markdown
I read `CONTEXT.md` and then `decisions/2026-05-07-index-first-navigation.md`; I did not expand `apps/`.
```

## Stop Signals

Stop and return to the protocol if you notice any of these behaviors:

- You are opening files because they are nearby, not because an index routed you there.
- You are recursively listing Markdown files before checking for a root map.
- You are reading archive files before current authority sources.
- You are citing a document family without naming the actual files read.
- You are treating search hits as authority.
- You are expanding to another domain without a reason tied to the user's task.

## Missing Index Fallback

When no index exists:

1. List only the current directory one level deep.
2. Choose the 1-3 most relevant files by name and local context.
3. Tell the user the index gap.
4. Avoid recursive scanning unless the user explicitly asks for a full audit.

Example:

```markdown
This folder has no `INDEX.md`, so I listed one level and read `README.md` plus `architecture.md`. Gap: add `docs/INDEX.md` if this folder will keep growing.
```

## Expansion Budget

Default budget for a normal request:

| Step | Budget |
|---|---|
| Entry indexes | 1-3 files |
| Full body documents | 1-3 files |
| Additional expansion | One level at a time |

Raise the budget only when the user asks for a full audit, the index explicitly routes to more files, or the answer would be misleading without additional evidence.
