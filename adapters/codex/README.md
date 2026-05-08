# Codex Adapter

> Date: 2026-05-08. Install notes for Codex.

Codex can use the portable skill folder directly.

## Install From GitHub Release

1. Download `context-navigator-skill-v0.3.0.zip` from the GitHub release.
2. Extract it so the folder is named `context-navigator`.
3. Copy it into your Codex skills directory:

   ```text
   ~/.codex/skills/context-navigator/
   ```

4. Restart or refresh Codex skills if needed.
5. Invoke it with:

   ```text
   $context-navigator Propose a plan to bootstrap an index system for this Markdown workspace.
   ```

## Install From Repository Checkout

Copy this folder:

```text
skill/context-navigator/
```

to:

```text
~/.codex/skills/context-navigator/
```

## Expected Behavior

- Read-only Navigate tasks can run immediately.
- File-changing Bootstrap or Maintain tasks should first produce a concise plan and wait for confirmation.
- Validation uses `scripts/validate_indexes.py`.
