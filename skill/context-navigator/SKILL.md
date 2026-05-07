---
name: context-navigator
description: Bootstrap, navigate, and maintain index systems for large Markdown workspaces through hierarchical indexes and progressive disclosure. Use when Codex needs to create a root CONTEXT.md or domain INDEX.md files for a repository, Obsidian vault, docs folder, decision log, personal knowledge base, or project workspace; when a user asks to organize folders for AI readability; when understanding materials without recursively reading every Markdown file; when tracing architecture or historical decisions; when creating or reviewing workspace/domain indexes; or when an indexed documentation system is missing, stale, or growing messy.
---

# Context Navigator

Context Navigator is an index system skill for Markdown workspaces. It can create a lightweight map for a messy folder, read an existing map without wasting context, and keep indexes current as the workspace grows.

The core promise: make folders AI-readable without turning every task into a recursive scan.

## Workflow

1. Choose a mode: Navigate, Bootstrap, or Maintain.
2. Locate the smallest relevant workspace scope.
3. Prefer existing entry files before reading body documents.
4. Open or inspect only enough files to understand durable structure.
5. Create or update indexes only for important long-term folders.
6. Report what was created, read, skipped, and left as a gap.

## Modes

| Mode | Use when | Primary action |
|---|---|---|
| Navigate | Indexes already exist and the user asks a question | Read indexes, then 1-3 relevant body files |
| Bootstrap | The user asks to organize a workspace, create indexes, or make folders AI-readable | Create a root map and key domain indexes |
| Maintain | Files moved, docs grew, or indexes became stale | Update the nearest index instead of rebuilding everything |

## Request Types

| Scenario | Action |
|---|---|
| User names one exact file | Read that file directly |
| User asks about a topic, directory, project, or knowledge area | Start from the nearest workspace or domain index |
| User asks why something was decided | Start from the decision index, then read the linked decision record |
| User asks to bootstrap or organize indexes | Read `references/bootstrap-workflow.md`, then create the smallest useful index system |
| No index exists during ordinary navigation | List only the current directory one level deep, choose the most relevant 1-3 files, and report the index gap |
| User explicitly asks for a full audit | State that this bypasses progressive disclosure, then follow the user's instruction |

## Index Priority

Prefer the smallest index that can route the task.

| Scope | Preferred entry |
|---|---|
| Whole workspace | `CONTEXT.md`, `README.md`, `AGENTS.md`, or a root `INDEX.md` |
| Project or app | Project `README.md`, then `docs/INDEX.md` if present |
| Domain knowledge | Domain `INDEX.md` |
| Decisions | `decisions/INDEX.md` or equivalent decision log |
| Skill or procedural docs | The relevant `SKILL.md`, then only linked references |

If several entry points exist, pick the one that most directly matches the user's wording. Do not widen the search just because more documentation exists.

## Reading Protocol

1. Read the entry index and extract candidate paths, authority sources, and routing rules.
2. Select 1-3 candidate body files that directly answer the task.
3. Read those files in full.
4. If the answer is still under-supported, continue one level along the indexes.
5. Stop once the user-facing answer has enough evidence.

## Bootstrap Protocol

When asked to create an index system, read `references/bootstrap-workflow.md` and `references/index-template.md`.

Default outputs:

- root `CONTEXT.md` for a workspace-level map, unless a root `README.md` or `INDEX.md` is clearly the better entry point
- `INDEX.md` for durable domains, docs folders, decision logs, or recurring note/report folders
- a final report listing created indexes, skipped folders, and remaining gaps

Do not index everything. Skip dependency folders, build outputs, generated exports, hidden internals, caches, temporary folders, and archives unless the user explicitly includes them.

## Report Format

When this skill is used for discovery, tracing, or synthesis, include a compact source note:

```markdown
Read indexes: `CONTEXT.md`, `docs/INDEX.md`
Read full files: `docs/architecture.md`
Not expanded: `archive/`, unrelated app docs
Gaps: `docs/decisions/` has no `INDEX.md`
```

For tiny tasks, use a sentence instead of a block.

## Guardrails

- Do not recursively read all Markdown files as the first move.
- Do not treat a file listing as an index unless no index exists.
- Do not build embeddings, a vector store, a database, or a custom search tool for the first pass.
- Do not open every related document merely because it is nearby.
- Do not cite "the docs" vaguely; name the indexes and full files you actually read.
- Do not convert temporary search results into authority. Authority comes from indexes or documents those indexes point to.

## Creating Indexes

When asked to create or review indexes, read `references/index-template.md`. A durable index should explain:

- what the scope covers
- what is outside the scope
- where authority sources live
- how common tasks should route
- what not to read first
- how the index should be maintained

## Reference Routing

| Need | Read |
|---|---|
| Bootstrap a new index system | `references/bootstrap-workflow.md` and `references/index-template.md` |
| Create or review an index | `references/index-template.md` |
| Validate reading behavior during a task | `references/navigation-checklist.md` |
| Keep an indexed workspace healthy over time | `references/maintenance-rules.md` |

## Adjacent Patterns

- RAG and embeddings retrieve chunks; Context Navigator decides what source path the agent should follow.
- Codebase scanners generate maps; Context Navigator teaches the agent how to use and maintain maps.
- Obsidian links connect notes; Context Navigator defines what an AI should read first.
- `AGENTS.md` gives agent instructions; Context Navigator gives documentation navigation discipline.
