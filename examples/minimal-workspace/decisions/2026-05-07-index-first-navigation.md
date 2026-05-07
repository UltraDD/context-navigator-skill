# Index-First Navigation

> Date: 2026-05-07
> Status: adopted

## Context

Agents waste context when every question begins with a recursive Markdown scan. This becomes worse as a workspace grows across projects, notes, decisions, and archives.

## Options

| Option | Trade-off |
|---|---|
| Recursive scan | Easy first move, expensive and noisy over time |
| Search-only | Useful for exact terms, weak for authority and routing |
| Index-first navigation | Requires maintaining indexes, but gives a stable reading path |

## Decision

Use index-first navigation. Every durable workspace area should have an entry file that tells agents what exists, what is authoritative, and what not to read first.

## Follow-Up

If a folder grows beyond a few durable Markdown files, add a local `INDEX.md` before adding more body documents.
