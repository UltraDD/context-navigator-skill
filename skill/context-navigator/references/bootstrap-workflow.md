# Bootstrap Workflow

> Date: 2026-05-07

Use this workflow when the user asks the agent to create an index system for a Markdown workspace, repository, docs folder, Obsidian vault, or personal knowledge base.

The goal is not to index every folder. The goal is to create the smallest useful map that lets future agents start in the right place.

## Success Criteria

A bootstrap pass is successful when it creates or updates:

- one root entry map, usually `CONTEXT.md`
- `INDEX.md` files for the most important long-term folders
- clear routing for common tasks
- explicit skip rules for low-value folders
- a final report of created files, skipped folders, and remaining gaps

## Step 1: Define Scope

Confirm the filesystem scope from the user's request or current workspace. Do not expand above that scope.

Examples:

| User request | Scope |
|---|---|
| "Bootstrap this repo" | repository root |
| "Index my docs folder" | docs folder only |
| "Make this Obsidian vault AI-readable" | vault root |

If the scope is ambiguous, pick the current working directory and say so.

## Step 2: Inventory One Level

List the root directory one level deep. Identify likely long-term surfaces by name and contents.

Prefer folders such as:

- `apps/`, `projects/`, `packages/`
- `docs/`, `knowledge/`, `notes/`
- `decisions/`, `adr/`, `architecture/`
- `research/`, `reports/`, `reviews/`
- domain folders with several Markdown files

Skip by default:

- `.git/`, `.github/` unless CI/workflow docs are the topic
- `node_modules/`, `vendor/`, dependency folders
- `dist/`, `build/`, `.next/`, `coverage/`, generated outputs
- `.cache/`, `tmp/`, `temp/`, logs
- binary asset folders unless they contain durable documentation
- archives unless the user asks for historical tracing

## Step 3: Read Existing Entries

Before writing, read existing root entry candidates if present:

- `CONTEXT.md`
- `README.md`
- `INDEX.md`
- `AGENTS.md`
- `CLAUDE.md`

For candidate domain folders, read existing `README.md` or `INDEX.md` first. If none exists, inspect only one level of filenames and at most 1-3 representative Markdown files.

## Step 4: Choose Index Targets

Create indexes for folders that meet at least one condition:

- They are a major workspace domain or project group.
- They contain several durable Markdown files.
- They mix authority, notes, reports, and archive material.
- Future agents would not know which file is current.
- The user explicitly named the folder as important.

Do not create indexes for folders that are empty, generated, purely dependency-related, or unlikely to be read by an agent.

## Step 5: Write Root Map

Create or update the root map. Prefer `CONTEXT.md` for a workspace-level AI navigation map. Use root `README.md` when the repository already treats README as the public entry and the user wants that.

Root map should include:

- what the workspace contains
- major domains and their entry files
- authority sources
- task routing
- default skip rules
- current gaps
- maintenance rules

Use `index-template.md` as the structural base, but adapt section names to the workspace.

## Step 6: Write Domain Indexes

For each chosen target folder, create `INDEX.md` unless `README.md` is already the established entry.

Each domain index should include:

- when to read it
- what is out of scope
- authority sources
- directory layout
- task routing
- current gaps
- maintenance rules

Keep each index short. Link to detailed documents instead of summarizing everything.

## Step 7: Final Report

End with a concise bootstrap report:

```markdown
Created indexes:
- `CONTEXT.md`
- `docs/INDEX.md`
- `decisions/INDEX.md`

Updated indexes:
- `README.md`

Skipped:
- `node_modules/` generated dependency folder
- `dist/` build output
- `archive/` historical material, not needed for current routing

Remaining gaps:
- `research/` has enough files to deserve an index, but names are ambiguous; review later.
```

## Safety Rules

- Do not overwrite a substantial existing README or INDEX without preserving its content.
- Do not move user files during bootstrap unless explicitly asked.
- Do not add frontmatter to every Markdown file.
- Do not build search databases, embeddings, or generated catalogs.
- Do not create empty folders to make a layout look complete.
- Do not index credentials, local environment files, or personal exports.

## Common Failure Modes

| Failure | Fix |
|---|---|
| Indexes list every file | Convert to task routing and authority sources |
| Too many indexes created | Keep only durable surfaces and recurring doc areas |
| Archive becomes default reading path | Mark archive as historical and skipped by default |
| Root map duplicates child indexes | Root should route; child index should explain local details |
| Agent reads all docs before writing indexes | Return to one-level inventory plus representative samples |
