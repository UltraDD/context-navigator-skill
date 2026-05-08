# Claude Adapter

> Date: 2026-05-08. Upload notes for Claude Skills.

Claude custom skills can use the same portable skill folder.

## Upload

1. Download `context-navigator-skill-v0.3.0.zip` from the GitHub release.
2. Open Claude settings and go to Skills.
3. Create or upload a custom skill.
4. Upload the zip.
5. Enable the skill.

## Usage

Ask Claude to use the skill on Markdown-heavy workspaces:

```text
Use Context Navigator to propose an index plan for this docs folder.
```

For tasks that create or edit files, the skill instructs the agent to present a plan first and wait for confirmation.

## Notes

- This skill includes a Python validator script. Claude environments need code execution enabled to run it.
- The skill is designed for docs, decisions, research notes, Obsidian vaults, and documentation-heavy repositories.
- It is not a replacement for ordinary source-code navigation in code-heavy repositories.
