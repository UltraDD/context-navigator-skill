# Distribution Guide

> Date: 2026-05-08. Distribution notes for Context Navigator v0.3.0.

Context Navigator is distributed from GitHub as the source of truth:

```text
https://github.com/UltraDD/context-navigator-skill
```

The portable skill folder is:

```text
skill/context-navigator/
```

Do not maintain separate copies of the core skill for each platform. Platform adapters should explain how to install or invoke the same skill folder.

## Channels

| Channel | Status | What to ship |
|---|---|---|
| GitHub | Primary | Repository, tags, releases, zip artifact |
| Codex | Ready | Copy `skill/context-navigator/` into a Codex skills directory |
| Claude | Ready | Upload the release zip containing the `context-navigator/` skill folder |
| Cursor | Adapter | Use `adapters/cursor/context-navigator.mdc` as a project rule or custom-mode instruction |
| MCPlug | Listing-ready | Submit the GitHub URL with the listing copy in `marketplaces/mcplug-listing.md` |

## Release Checklist

1. Run validator tests:

   ```bash
   python -m unittest tests.test_validate_indexes
   python skill/context-navigator/scripts/validate_indexes.py examples/minimal-workspace
   ```

2. Create a release zip whose root folder is `context-navigator/`.

3. Push `main`, tag the release, and attach the zip artifact to GitHub Releases.

4. Submit the GitHub URL to external directories only after the GitHub release page is live.

## Release Artifact

Expected release asset name:

```text
context-navigator-skill-v0.3.0.zip
```

The zip should contain:

```text
context-navigator/
  SKILL.md
  agents/openai.yaml
  references/
  scripts/
```

Do not include repository-level examples, tests, `.git`, or platform adapters inside the install zip unless a platform explicitly needs them.
