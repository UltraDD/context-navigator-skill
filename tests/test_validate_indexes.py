from __future__ import annotations

import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT_PATH = (
    Path(__file__).resolve().parents[1]
    / "skill"
    / "context-navigator"
    / "scripts"
    / "validate_indexes.py"
)

spec = importlib.util.spec_from_file_location("validate_indexes", SCRIPT_PATH)
validate_indexes = importlib.util.module_from_spec(spec)
sys.modules["validate_indexes"] = validate_indexes
assert spec.loader is not None
spec.loader.exec_module(validate_indexes)


VALID_INDEX = """---
index_schema: context-navigator/v1
updated: 2026-05-08
scope: docs
kind: docs
---

# Docs Index

> Updated: 2026-05-08. Test docs area.

## Read First

Read this index when:
- testing validation

Do not use this index for:
- app source -> read `../README.md`

## Authority Sources

| Topic | File / path | When to read in full |
|---|---|---|
| Architecture | `architecture.md` | When architecture matters |

## Task Routing

| User intent | First read | Then read if needed | Do not read first |
|---|---|---|---|
| Understand docs | `INDEX.md` | `architecture.md` | Archive |

## Maintenance Rules

- Update this index when docs move.
"""


class ValidateIndexesTest(unittest.TestCase):
    def test_WHEN_index_is_valid_THEN_no_issues(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "README.md").write_text("# Root\n", encoding="utf-8")
            docs = root / "docs"
            docs.mkdir()
            (docs / "architecture.md").write_text("# Architecture\n", encoding="utf-8")
            (docs / "INDEX.md").write_text(VALID_INDEX, encoding="utf-8")

            _, issues = validate_indexes.validate_workspace(root)

            self.assertEqual([], issues)

    def test_WHEN_frontmatter_missing_THEN_reports_schema_issue(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "INDEX.md").write_text("# Root Index\n", encoding="utf-8")

            _, issues = validate_indexes.validate_workspace(root)

            self.assertTrue(any("frontmatter" in issue.message for issue in issues))

    def test_WHEN_link_is_broken_THEN_reports_missing_path(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "README.md").write_text("# Root\n", encoding="utf-8")
            docs = root / "docs"
            docs.mkdir()
            broken = VALID_INDEX.replace("`architecture.md`", "`missing.md`")
            (docs / "INDEX.md").write_text(broken, encoding="utf-8")

            _, issues = validate_indexes.validate_workspace(root)

            self.assertTrue(any("missing.md" in issue.message for issue in issues))


if __name__ == "__main__":
    unittest.main()
