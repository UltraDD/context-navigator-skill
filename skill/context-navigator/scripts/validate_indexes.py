#!/usr/bin/env python3
from __future__ import annotations

import argparse
import os
import re
import sys
from dataclasses import dataclass
from pathlib import Path


INDEX_FILENAMES = {"CONTEXT.md", "INDEX.md"}
SCHEMA_VERSION = "context-navigator/v1"
REQUIRED_FRONTMATTER = ("index_schema", "updated", "scope", "kind")
REQUIRED_SECTIONS = ("Read First", "Authority Sources", "Task Routing", "Maintenance Rules")
VALID_KINDS = {"root", "domain", "project", "docs", "decisions", "notes", "research", "archive"}
SKIP_DIRS = {
    ".git",
    ".hg",
    ".svn",
    ".next",
    ".cache",
    ".venv",
    "__pycache__",
    "node_modules",
    "vendor",
    "dist",
    "build",
    "coverage",
    "tmp",
    "temp",
}

DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
HEADING_RE = re.compile(r"^##\s+(.+?)\s*$", re.MULTILINE)
MARKDOWN_LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
CODE_SPAN_RE = re.compile(r"`([^`\n]+)`")
URL_SCHEME_RE = re.compile(r"^[a-zA-Z][a-zA-Z0-9+.-]*:")


@dataclass(frozen=True)
class Issue:
    path: Path
    message: str


def iter_index_files(root: Path) -> list[Path]:
    result: list[Path] = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [
            name
            for name in dirnames
            if name not in SKIP_DIRS and not name.startswith(".")
        ]
        current = Path(dirpath)
        for filename in filenames:
            if filename in INDEX_FILENAMES:
                result.append(current / filename)
    return sorted(result)


def read_utf8(path: Path) -> str:
    return path.read_text(encoding="utf-8").replace("\r\n", "\n")


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    if not text.startswith("---\n"):
        return {}, text

    end = text.find("\n---\n", 4)
    if end == -1:
        return {}, text

    block = text[4:end]
    body = text[end + len("\n---\n") :]
    data: dict[str, str] = {}
    for raw_line in block.splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        data[key.strip()] = value.strip().strip("\"'")
    return data, body


def section_names(body: str) -> set[str]:
    return {match.group(1).strip().rstrip("#").strip() for match in HEADING_RE.finditer(body)}


def strip_fenced_blocks(text: str) -> str:
    kept: list[str] = []
    in_fence = False
    for line in text.splitlines():
        if line.strip().startswith("```"):
            in_fence = not in_fence
            kept.append("")
            continue
        kept.append("" if in_fence else line)
    return "\n".join(kept)


def is_external_or_virtual_ref(ref: str) -> bool:
    clean = ref.strip().strip("<>").split("#", 1)[0]
    if not clean:
        return True
    if clean.startswith("#"):
        return True
    if URL_SCHEME_RE.match(clean):
        return True
    if clean.startswith("{") or "{" in clean or "}" in clean:
        return True
    if "*" in clean:
        return True
    if clean.startswith("context-navigator/"):
        return True
    return False


def is_pathlike_code_span(ref: str, line: str) -> bool:
    clean = ref.strip()
    lower_line = line.lower()
    if is_external_or_virtual_ref(clean):
        return False
    if "future" in lower_line or "if created" in lower_line or "later" in lower_line:
        return False
    if " " in clean:
        return False
    return "/" in clean or "\\" in clean or "." in Path(clean).name


def normalize_ref(ref: str) -> str:
    return ref.strip().strip("<>").split("#", 1)[0].rstrip(".,;:")


def validate_local_ref(root: Path, index_path: Path, ref: str, issues: list[Issue]) -> None:
    clean = normalize_ref(ref)
    if is_external_or_virtual_ref(clean):
        return

    relative_target = (index_path.parent / clean).resolve()
    root_target = (root / clean).resolve()
    if not relative_target.exists() and not root_target.exists():
        issues.append(Issue(index_path, f"local path does not exist: {ref}"))


def validate_frontmatter(index_path: Path, frontmatter: dict[str, str], issues: list[Issue]) -> None:
    if not frontmatter:
        issues.append(Issue(index_path, "missing context-navigator/v1 frontmatter"))
        return

    for key in REQUIRED_FRONTMATTER:
        if not frontmatter.get(key):
            issues.append(Issue(index_path, f"missing frontmatter field: {key}"))

    schema = frontmatter.get("index_schema")
    if schema and schema != SCHEMA_VERSION:
        issues.append(Issue(index_path, f"index_schema must be {SCHEMA_VERSION}, got {schema}"))

    updated = frontmatter.get("updated")
    if updated and not DATE_RE.match(updated):
        issues.append(Issue(index_path, f"updated must use YYYY-MM-DD, got {updated}"))

    kind = frontmatter.get("kind")
    if kind and kind not in VALID_KINDS:
        issues.append(Issue(index_path, f"kind must be one of {sorted(VALID_KINDS)}, got {kind}"))


def validate_sections(index_path: Path, body: str, issues: list[Issue]) -> None:
    headings = section_names(body)
    for heading in REQUIRED_SECTIONS:
        if heading not in headings:
            issues.append(Issue(index_path, f"missing required section: ## {heading}"))


def validate_links(root: Path, index_path: Path, body: str, issues: list[Issue]) -> None:
    text = strip_fenced_blocks(body)
    for match in MARKDOWN_LINK_RE.finditer(text):
        validate_local_ref(root, index_path, match.group(1), issues)

    current_section = ""
    for line in text.splitlines():
        heading = re.match(r"^##\s+(.+?)\s*$", line)
        if heading:
            current_section = heading.group(1).strip().rstrip("#").strip()
            continue
        if current_section in {"Current Gaps", "Maintenance Rules"}:
            continue
        for match in CODE_SPAN_RE.finditer(line):
            ref = match.group(1)
            if is_pathlike_code_span(ref, line):
                validate_local_ref(root, index_path, ref, issues)


def validate_index(root: Path, index_path: Path) -> list[Issue]:
    issues: list[Issue] = []
    text = read_utf8(index_path)
    frontmatter, body = parse_frontmatter(text)
    validate_frontmatter(index_path, frontmatter, issues)
    validate_sections(index_path, body, issues)
    validate_links(root, index_path, body, issues)
    return issues


def validate_workspace(root: Path) -> tuple[list[Path], list[Issue]]:
    index_files = iter_index_files(root)
    issues: list[Issue] = []
    for index_path in index_files:
        issues.extend(validate_index(root, index_path))
    return index_files, issues


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Validate Context Navigator index files.")
    parser.add_argument(
        "root",
        nargs="?",
        default=".",
        help="Workspace root to validate. Defaults to the current directory.",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(sys.argv[1:] if argv is None else argv)
    root = Path(args.root).resolve()
    if not root.exists():
        print(f"[ERROR] root does not exist: {root}", file=sys.stderr)
        return 2

    index_files, issues = validate_workspace(root)
    if not index_files:
        print(f"No CONTEXT.md or INDEX.md files found under {root}")
        return 0

    if issues:
        print(f"Validation failed for {len(index_files)} index file(s):")
        for issue in issues:
            rel = issue.path.relative_to(root) if issue.path.is_relative_to(root) else issue.path
            print(f"- {rel}: {issue.message}")
        return 1

    print(f"Validated {len(index_files)} index file(s) under {root}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
