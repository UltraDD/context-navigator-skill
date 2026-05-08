# Bootstrap Prompt Example

Use this prompt from the parent folder of a Markdown workspace:

```text
Use $context-navigator to bootstrap an index system for this workspace.
First propose the scope and target indexes. After I confirm, create the smallest useful set of index files, skip generated/dependency folders, validate the result, and report what you created.
```

Expected behavior:

- inspect the root one level deep
- read existing entry files if present
- create or update a root `CONTEXT.md`
- create `INDEX.md` files only for important long-term folders
- skip generated, dependency, temporary, cache, and archive folders by default
- wait for confirmation before file edits when explicitly using the skill
- run the validator after creating or updating schema-based indexes
- finish with created indexes, skipped folders, and remaining gaps
