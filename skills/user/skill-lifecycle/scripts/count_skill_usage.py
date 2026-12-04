#!/usr/bin/env python3
"""Count explicit Pi skill invocations and direct SKILL.md reads without retaining message text."""
from __future__ import annotations

import argparse
import json
import os
import re
from collections.abc import Iterable
from itertools import islice
from datetime import UTC, datetime, timedelta
from pathlib import Path
from typing import Any

SKILL_COMMAND = re.compile(r"^\s*/skill:([a-z0-9][a-z0-9-]*)\b", re.IGNORECASE)


def _normal_path(value: str | Path, cwd: str | None = None) -> str:
    raw = os.path.expandvars(os.path.expanduser(str(value)))
    if cwd and not os.path.isabs(raw):
        raw = os.path.join(cwd, raw)
    return os.path.normcase(os.path.abspath(raw))


def _skill_name(skill_file: Path) -> str:
    try:
        with skill_file.open("r", encoding="utf-8", errors="replace") as stream:
            lines = list(islice(stream, 80))
    except OSError:
        return skill_file.parent.name
    if lines and lines[0].strip() == "---":
        for line in lines[1:]:
            if line.strip() == "---":
                break
            match = re.match(r"^name:\s*(.*?)\s*$", line)
            if match:
                return match.group(1).strip().strip("\"'") or skill_file.parent.name
    return skill_file.parent.name


def _skill_index(roots: Iterable[str | Path]) -> dict[str, str]:
    index: dict[str, str] = {}
    for root_value in roots:
        root = Path(os.path.expandvars(os.path.expanduser(str(root_value))))
        if not root.is_dir():
            continue
        try:
            for skill_file in root.rglob("SKILL.md"):
                if skill_file.is_file():
                    index[_normal_path(skill_file)] = _skill_name(skill_file)
        except OSError:
            continue
    return index


def _timestamp(value: Any) -> datetime | None:
    if isinstance(value, (int, float)):
        try:
            return datetime.fromtimestamp(value / 1000, tz=UTC)
        except (OverflowError, OSError, ValueError):
            return None
    if isinstance(value, str) and value.strip():
        try:
            parsed = datetime.fromisoformat(value.strip().replace("Z", "+00:00"))
            return parsed.replace(tzinfo=UTC) if parsed.tzinfo is None else parsed.astimezone(UTC)
        except ValueError:
            return None
    return None


def _content_text(content: Any) -> str:
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return "\n".join(str(block.get("text", "")) for block in content
                         if isinstance(block, dict) and block.get("type") == "text")
    return ""


def _tool_skill_name(arguments: Any, skill_index: dict[str, str], cwd: str | None) -> str | None:
    if not isinstance(arguments, dict):
        return None
    raw_path = None
    for key in ("path", "file_path", "filepath", "file"):
        candidate = arguments.get(key)
        if isinstance(candidate, str) and candidate.strip():
            raw_path = candidate
            break
    if not raw_path or Path(raw_path.replace("\\", "/")).name.casefold() != "skill.md":
        return None
    normalized = _normal_path(raw_path, cwd)
    if normalized in skill_index:
        return skill_index[normalized]
    # Also count project/package skills not in the two default user-level roots.
    parent = raw_path.replace("\\", "/").rstrip("/").rsplit("/", 1)[0].rsplit("/", 1)[-1]
    return parent or None


def _record(counts: dict[str, dict[str, Any]], touched: set[str], name: str,
            counter: str, when: datetime | None) -> None:
    row = counts.setdefault(name, {
        "explicit_invocations": 0,
        "skill_file_reads": 0,
        "session_count": 0,
        "last_used": None,
    })
    row[counter] += 1
    touched.add(name)
    if when is not None:
        current = row["last_used"]
        if current is None or when.isoformat() > current:
            row["last_used"] = when.isoformat()


def count_usage(
    sessions_dir: str | Path,
    skill_roots: Iterable[str | Path],
    since: datetime | None = None,
    exclude_sessions: set[str] | None = None,
) -> dict[str, Any]:
    """Stream session JSONL; retain only aggregate counters, never message content."""
    sessions_root = Path(os.path.expandvars(os.path.expanduser(str(sessions_dir))))
    skill_index = _skill_index(skill_roots)
    excluded = exclude_sessions or set()
    counts: dict[str, dict[str, Any]] = {}
    sessions_scanned = 0
    sessions_excluded = 0
    malformed_lines = 0
    unknown_timestamps = 0

    if not sessions_root.is_dir():
        return {
            "sessions_dir": str(sessions_root),
            "sessions_scanned": 0,
            "sessions_excluded": 0,
            "malformed_lines": 0,
            "unknown_timestamps": 0,
            "skills": {},
        }

    for session_file in sessions_root.rglob("*.jsonl"):
        if not session_file.is_file():
            continue
        session_id = session_file.stem
        session_cwd: str | None = None
        local: dict[str, dict[str, Any]] = {}
        touched: set[str] = set()
        file_malformed = 0
        try:
            stream = session_file.open("r", encoding="utf-8", errors="replace")
        except OSError:
            continue
        with stream:
            for line in stream:
                try:
                    entry = json.loads(line)
                except json.JSONDecodeError:
                    file_malformed += 1
                    continue
                if not isinstance(entry, dict):
                    continue
                if entry.get("type") == "session":
                    session_id = str(entry.get("id") or session_id)
                    header_cwd = entry.get("cwd")
                    if isinstance(header_cwd, str):
                        session_cwd = header_cwd
                    continue
                if entry.get("type") != "message":
                    continue
                message = entry.get("message")
                if not isinstance(message, dict):
                    continue
                role = message.get("role")
                when = _timestamp(entry.get("timestamp")) or _timestamp(message.get("timestamp"))
                if since is not None and (when is None or when < since):
                    if when is None:
                        unknown_timestamps += 1
                    continue
                if role == "user":
                    match = SKILL_COMMAND.match(_content_text(message.get("content")))
                    if match:
                        _record(local, touched, match.group(1).lower(), "explicit_invocations", when)
                elif role == "assistant":
                    content = message.get("content")
                    if not isinstance(content, list):
                        continue
                    for block in content:
                        if not isinstance(block, dict) or block.get("type") != "toolCall":
                            continue
                        tool_name = str(block.get("name", "")).rsplit(".", 1)[-1].lower()
                        if tool_name != "read":
                            continue
                        name = _tool_skill_name(block.get("arguments"), skill_index, session_cwd)
                        if name:
                            _record(local, touched, name, "skill_file_reads", when)
        malformed_lines += file_malformed
        if session_id in excluded or session_file.stem in excluded:
            sessions_excluded += 1
            continue
        sessions_scanned += 1
        for name, row in local.items():
            target = counts.setdefault(name, {
                "explicit_invocations": 0,
                "skill_file_reads": 0,
                "session_count": 0,
                "last_used": None,
            })
            target["explicit_invocations"] += row["explicit_invocations"]
            target["skill_file_reads"] += row["skill_file_reads"]
            target["session_count"] += 1
            if row["last_used"] and (target["last_used"] is None or row["last_used"] > target["last_used"]):
                target["last_used"] = row["last_used"]

    return {
        "sessions_dir": str(sessions_root),
        "sessions_scanned": sessions_scanned,
        "sessions_excluded": sessions_excluded,
        "malformed_lines": malformed_lines,
        "unknown_timestamps": unknown_timestamps,
        "skills": counts,
    }


def _default_sessions_dir() -> Path:
    configured = os.environ.get("PI_CODING_AGENT_SESSION_DIR")
    return Path(configured).expanduser() if configured else Path.home() / ".pi" / "agent" / "sessions"


def _default_skill_roots() -> list[Path]:
    home = Path.home()
    return [home / ".pi" / "agent" / "skills", home / ".agents" / "skills"]


def _render_table(report: dict[str, Any], top: int | None = None) -> str:
    rows = sorted(report["skills"].items(),
                  key=lambda item: (item[1]["explicit_invocations"] + item[1]["skill_file_reads"], item[0]),
                  reverse=True)
    if top is not None:
        rows = rows[:top]
    output = [
        f"Sessions scanned: {report['sessions_scanned']}  |  Excluded: {report['sessions_excluded']}  |  Malformed lines: {report['malformed_lines']}",
        "Counts are explicit /skill:name commands and direct SKILL.md reads; message text is never output or saved.",
        "",
        f"{'Skill':34} {'Commands':>8} {'Loads':>7} {'Sessions':>9}  Last used (UTC)",
        "-" * 90,
    ]
    for name, row in rows:
        output.append(f"{name[:34]:34} {row['explicit_invocations']:>8} {row['skill_file_reads']:>7} {row['session_count']:>9}  {row['last_used'] or '-'}")
    if not rows:
        output.append("No skill invocations or SKILL.md loads found in the selected sessions.")
    return "\n".join(output)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Count Pi skill usage without retaining message content.")
    parser.add_argument("--sessions-dir", type=Path, default=_default_sessions_dir(), help="Pi JSONL sessions directory")
    parser.add_argument("--skills-root", type=Path, action="append", help="Skill root (repeatable; defaults to both user-level roots)")
    parser.add_argument("--days", type=int, help="Count events from the last N days only")
    parser.add_argument("--exclude-session", action="append", default=[], help="Exclude a session id or JSONL filename stem (repeatable)")
    parser.add_argument("--top", type=int, help="Show only the N highest-usage skills in table output")
    parser.add_argument("--json", action="store_true", help="Print aggregate JSON instead of a table")
    args = parser.parse_args(argv)
    if args.days is not None and args.days < 1:
        parser.error("--days must be at least 1")
    if args.top is not None and args.top < 1:
        parser.error("--top must be at least 1")
    since = datetime.now(UTC) - timedelta(days=args.days) if args.days else None
    roots = args.skills_root if args.skills_root else _default_skill_roots()
    report = count_usage(args.sessions_dir, roots, since=since, exclude_sessions=set(args.exclude_session))
    print(json.dumps(report, indent=2, sort_keys=True) if args.json else _render_table(report, args.top))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
