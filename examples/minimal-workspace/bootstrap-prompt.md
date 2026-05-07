# Bootstrap Prompt Example

Use this prompt from the parent folder of a Markdown workspace:

```text
Use $context-navigator to bootstrap an index system for this workspace.
Create the smallest useful set of index files, skip generated/dependency folders, and report what you created.
```

Expected behavior:

- inspect the root one level deep
- read existing entry files if present
- create or update a root `CONTEXT.md`
- create `INDEX.md` files only for important long-term folders
- skip generated, dependency, temporary, cache, and archive folders by default
- finish with created indexes, skipped folders, and remaining gaps
