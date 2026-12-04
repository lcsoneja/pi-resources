#!/usr/bin/env python3
"""Compare an EGM design document against the current tree.

Reports:
  missing   paths the document references that no longer exist  (always a failure)
  touched   files modified after the document was written       (informational; failure with --strict)

Usage:
    python drift_check.py docs/designs/2026-01-01-feature.md
    python drift_check.py docs/designs/2026-01-01-feature.md --root . --strict --json

Exit codes: 0 clean, 1 drift found, 2 usage error.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

EXTENSIONS = {
    "py", "pyi", "js", "mjs", "cjs", "ts", "tsx", "jsx", "json", "jsonc", "md", "markdown",
    "yaml", "yml", "toml", "ini", "cfg", "conf", "sh", "bash", "zsh", "ps1", "psm1", "bat", "cmd",
    "c", "h", "cc", "cpp", "hpp", "cs", "java", "kt", "kts", "go", "rs", "rb", "php", "swift",
    "m", "mm", "sql", "proto", "tf", "tfvars", "gradle", "lock", "txt", "csv", "tsv", "html",
    "css", "scss", "sass", "less", "vue", "svelte", "xml", "svg", "ipynb", "r", "jl", "dart",
    "lua", "pl", "ex", "exs", "erl", "hs", "dockerfile", "makefile", "cmake",
}
SPECIAL_NAMES = {
    "dockerfile", "makefile", "jenkinsfile", "procfile", "cmakelists.txt", "go.mod", "go.sum",
    "requirements.txt", "cargo.toml", "package.json", "pyproject.toml", "gemfile", ".gitignore",
    ".dockerignore", "docker-compose.yml", "compose.yaml",
}
SCHEMES = ("http://", "https://", "mailto:", "ftp://", "file://")
STRIP_CHARS = "\"'`.,;:!?)]}>"
LINE_SUFFIX = re.compile(r":\d+(?::\d+)?$")
CODE_SPAN = re.compile(r"`([^`\n]+)`")
LINK = re.compile(r"\]\(([^)\s]+)\)")
UNAMBIGUOUS = re.compile(r"[*?<>|{}$()\s]")


def is_path_token(token: str) -> bool:
    token = token.strip().strip(STRIP_CHARS)
    if not token or token.startswith(("#", "-")):
        return False
    if token.lower().startswith(SCHEMES):
        return False
    if UNAMBIGUOUS.search(token):
        return False
    name = token.rstrip("/").split("/")[-1].lower()
    if "/" in token or "\\" in token:
        return True
    if name in SPECIAL_NAMES:
        return True
    return "." in name and name.rsplit(".", 1)[-1] in EXTENSIONS


def extract_tokens(text: str) -> list[str]:
    seen: dict[str, None] = {}
    for match in CODE_SPAN.finditer(text):
        seen.setdefault(match.group(1), None)
    for match in LINK.finditer(text):
        seen.setdefault(match.group(1), None)
    ordered = []
    for token in seen:
        cleaned = LINE_SUFFIX.sub("", token.strip().strip(STRIP_CHARS)).rstrip("/")
        if is_path_token(cleaned) and cleaned not in ordered:
            ordered.append(cleaned)
    return ordered


def resolve(token: str, root: Path) -> Path:
    candidate = Path(token).expanduser()
    return candidate if candidate.is_absolute() else (root / candidate)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check a design document for drift against the tree.")
    parser.add_argument("document", nargs="?", help="design document (markdown)")
    parser.add_argument("--root", default=".", help="repository root for relative paths (default: .)")
    parser.add_argument("--strict", action="store_true", help="also fail when a referenced file changed after the document")
    parser.add_argument("--json", action="store_true", help="emit machine-readable JSON")
    args = parser.parse_args(argv)

    if not args.document:
        parser.error("a design document path is required")

    document = Path(args.document).expanduser()
    if not document.is_file():
        print(f"error: design document not found: {document}", file=sys.stderr)
        return 2

    root = Path(args.root).expanduser()
    document_mtime = document.stat().st_mtime
    tokens = extract_tokens(document.read_text(encoding="utf-8", errors="replace"))

    missing, touched, ok = [], [], []
    for token in tokens:
        target = resolve(token, root)
        if not target.exists():
            missing.append(token)
            continue
        if target.is_file() and target.stat().st_mtime > document_mtime:
            touched.append(token)
        else:
            ok.append(token)

    drifted = bool(missing) or (args.strict and bool(touched))
    if args.json:
        print(json.dumps({
            "document": str(document), "root": str(root), "referenced": len(tokens),
            "missing": missing, "touched": touched, "unchanged": ok, "drift": drifted,
        }, indent=2))
    else:
        print(f"drift check: {document}")
        print(f"  referenced paths : {len(tokens)}")
        print(f"  missing          : {len(missing)}")
        for token in missing:
            print(f"      - {token}")
        print(f"  touched since doc: {len(touched)}" + ("" if args.strict else " (informational; use --strict to fail)"))
        for token in touched:
            print(f"      ~ {token}")
        if not tokens:
            print("  note: no file paths detected - name files explicitly in the design document")
        verdict = "DRIFT" if drifted else "clean"
        print(f"  verdict          : {verdict}")

    return 1 if drifted else 0


if __name__ == "__main__":
    raise SystemExit(main())
