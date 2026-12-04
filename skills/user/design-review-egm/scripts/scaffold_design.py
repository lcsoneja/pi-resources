#!/usr/bin/env python3
"""Scaffold an EGM design document from the bundled template.

Usage:
    python scaffold_design.py "Voice command routing"                  -> docs/designs/<today>-voice-command-routing.md
    python scaffold_design.py "Voice command routing" --dir docs/designs
    python scaffold_design.py --list

Exit codes: 0 ok, 2 template/usage error, 3 target exists (use --force).
"""
from __future__ import annotations

import argparse
import datetime as _dt
import os
import re
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
TEMPLATE = SCRIPT_DIR.parent / "references" / "design-document-template.md"
SLUG_RE = re.compile(r"[^a-z0-9]+")
VALID_SLUG = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
FRONT_STATUS = re.compile(r"^\|\s*Status\s*\|\s*`([^`]+)`", re.MULTILINE)
EXIT_OK, EXIT_ERROR, EXIT_EXISTS = 0, 2, 3


def slugify(text: str) -> str:
    slug = SLUG_RE.sub("-", text.strip().lower()).strip("-")
    return re.sub(r"-{2,}", "-", slug)


def default_owner() -> str:
    return os.environ.get("USER") or os.environ.get("USERNAME") or "unassigned"


def render(template: str, mapping: dict[str, str]) -> str:
    text = template
    for key, value in mapping.items():
        text = text.replace("{{" + key + "}}", value)
    return text


def list_designs(directory: Path) -> int:
    if not directory.is_dir():
        print(f"no design directory at {directory}")
        return EXIT_OK
    documents = sorted(directory.glob("*.md"))
    if not documents:
        print(f"no design documents in {directory}")
        return EXIT_OK
    print(f"{len(documents)} design document(s) in {directory}:")
    for document in documents:
        head = document.read_text(encoding="utf-8", errors="replace")[:2000]
        match = FRONT_STATUS.search(head)
        status = match.group(1).strip() if match else "unknown"
        print(f"  {document.name}  [{status}]")
    return EXIT_OK


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Scaffold an EGM design document.")
    parser.add_argument("title", nargs="?", help="feature or decision title")
    parser.add_argument("--dir", default="docs/designs", help="output directory (default: docs/designs)")
    parser.add_argument("--date", default=_dt.date.today().isoformat(), help="document date (YYYY-MM-DD)")
    parser.add_argument("--owner", default=default_owner(), help="author name")
    parser.add_argument("--status", default="draft", help="initial status (default: draft)")
    parser.add_argument("--slug", help="override the generated slug")
    parser.add_argument("--force", action="store_true", help="overwrite an existing document")
    parser.add_argument("--list", action="store_true", help="list existing design documents and exit")
    args = parser.parse_args(argv)

    directory = Path(args.dir).expanduser()
    if args.list:
        return list_designs(directory)

    if not args.title:
        parser.error("a title is required (or use --list)")

    try:
        _dt.date.fromisoformat(args.date)
    except ValueError:
        print(f"error: --date must be YYYY-MM-DD, got {args.date!r}", file=sys.stderr)
        return EXIT_ERROR

    if not TEMPLATE.is_file():
        print(f"error: template not found at {TEMPLATE}", file=sys.stderr)
        return EXIT_ERROR

    slug = args.slug or slugify(args.title)
    if not slug:
        print("error: could not derive a slug from the title; pass --slug", file=sys.stderr)
        return EXIT_ERROR
    if not VALID_SLUG.match(slug):
        print(f"error: invalid slug {slug!r}: use lowercase letters, digits and single hyphens", file=sys.stderr)
        return EXIT_ERROR

    directory = directory.resolve()
    target = (directory / f"{args.date}-{slug}.md").resolve()
    if target.parent != directory:
        print(f"error: refusing to write outside {directory}", file=sys.stderr)
        return EXIT_ERROR
    if target.exists() and not args.force:
        print(f"error: {target} already exists (use --force to overwrite)", file=sys.stderr)
        return EXIT_EXISTS

    template = TEMPLATE.read_text(encoding="utf-8")
    document = render(template, {
        "TITLE": args.title.strip(),
        "SLUG": slug,
        "DATE": args.date,
        "OWNER": args.owner,
        "STATUS": args.status,
    })

    directory.mkdir(parents=True, exist_ok=True)
    target.write_text(document, encoding="utf-8")
    print(f"created {target}")
    print("next: grow the Elephant (no code), then run the Goldfish Protocol: "
          "comprehension, adversarial review, implementation readiness")
    return EXIT_OK


if __name__ == "__main__":
    raise SystemExit(main())
