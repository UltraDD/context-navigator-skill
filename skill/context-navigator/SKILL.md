---
name: context-navigator
description: Navigate large Markdown workspaces through hierarchical indexes and progressive disclosure. Use when Codex needs to understand a repository, Obsidian vault, docs folder, decision log, personal knowledge base, or project workspace without recursively reading every Markdown file; when a user asks what materials exist for a topic; when tracing architecture or historical decisions; when creating or reviewing workspace/domain INDEX.md files; or when an indexed documentation system is missing, stale, or growing messy.
---

# Context Navigator

Context Navigator is a reading discipline for Markdown workspaces. Read the map first, follow the nearest index, then open only the full documents needed to answer the user's task.

The core promise: leave a traceable reading path while protecting the context window.

## Workflow

1. Classify the request.
2. Locate the smallest relevant entry point.
3. Read indexes before body documents.
4. Open 1-3 relevant full documents.
5. Expand only when the evidence is insufficient.
6. Report what was read and what was intentionally left unread.

## Request Types

| Scenario | Action |
|---|---|
| User names one exact file | Read that file directly |
| User asks about a topic, directory, project, or knowledge area | Start from the nearest workspace or domain index |
| User asks why something was decided | Start from the decision index, then read the linked decision record |
| No index exists | List only the current directory one level deep, choose the most relevant 1-3 files, and report the index gap |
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
| Create or review an index | `references/index-template.md` |
| Validate reading behavior during a task | `references/navigation-checklist.md` |
| Keep an indexed workspace healthy over time | `references/maintenance-rules.md` |

## Adjacent Patterns

- RAG and embeddings retrieve chunks; Context Navigator decides what source path the agent should follow.
- Codebase scanners generate maps; Context Navigator teaches the agent how to use and maintain maps.
- Obsidian links connect notes; Context Navigator defines what an AI should read first.
- `AGENTS.md` gives agent instructions; Context Navigator gives documentation navigation discipline.
