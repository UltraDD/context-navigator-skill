# Cursor Adapter

> Date: 2026-05-08. Cursor rule bridge for Context Navigator.

Cursor's stable project customization surface is rules and custom modes. Use this adapter as a bridge when a standard skill folder is not available.

## Project Rule Install

Copy:

```text
adapters/cursor/context-navigator.mdc
```

to the target repository:

```text
.cursor/rules/context-navigator.mdc
```

## Recommended Use

Ask Cursor:

```text
Use the Context Navigator rule to propose an index plan for this Markdown workspace.
```

For file-changing work, the rule asks Cursor to plan first and wait for confirmation.

## Scope

Use the adapter for:

- docs folders
- Obsidian vaults
- decision logs
- research notes
- Markdown-heavy project workspaces

Do not use it as the main source-code navigation strategy for ordinary code changes.
