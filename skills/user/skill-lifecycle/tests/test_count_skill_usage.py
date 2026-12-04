import json
import tempfile
import unittest
from datetime import UTC, datetime, timedelta
from pathlib import Path

from scripts.count_skill_usage import count_usage


def entry(kind, **fields):
    return {"type": kind, **fields}


def message(ts, role, content):
    return entry("message", id=f"{role}-{ts}", parentId=None, timestamp=ts.isoformat(),
                 message={"role": role, "content": content, "timestamp": int(ts.timestamp() * 1000)})


class CountSkillUsageTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.sessions = self.root / "sessions"
        self.skills = self.root / "skills"
        self.sessions.mkdir()
        self.skill_file = self.skills / "alpha" / "SKILL.md"
        self.skill_file.parent.mkdir(parents=True)
        self.skill_file.write_text("---\nname: alpha\ndescription: Alpha skill.\n---\nInstructions.\n", encoding="utf-8")

    def tearDown(self):
        self.temp.cleanup()

    def write_session(self, session_id, entries):
        path = self.sessions / f"{session_id}.jsonl"
        header = {"type": "session", "version": 3, "id": session_id,
                  "timestamp": datetime.now(UTC).isoformat(), "cwd": str(self.root)}
        with path.open("w", encoding="utf-8") as stream:
            stream.write(json.dumps(header) + "\n")
            for item in entries:
                stream.write(json.dumps(item) + "\n")
        return path

    def test_counts_explicit_use_and_skill_file_load_but_not_mentions_or_other_reads(self):
        now = datetime.now(UTC)
        assistant_content = [
            {"type": "toolCall", "id": "call1", "name": "read", "arguments": {"path": str(self.skill_file)}},
            {"type": "toolCall", "id": "call2", "name": "read", "arguments": {"path": str(self.root / "README.md")}},
        ]
        self.write_session("one", [
            message(now, "user", "/skill:alpha show the workflow"),
            message(now + timedelta(seconds=1), "assistant", assistant_content),
            message(now + timedelta(seconds=2), "user", "Please explain /skill:alpha in plain words."),
        ])

        result = count_usage(self.sessions, [self.skills])
        alpha = result["skills"]["alpha"]
        self.assertEqual(alpha["explicit_invocations"], 1)
        self.assertEqual(alpha["skill_file_reads"], 1)
        self.assertEqual(alpha["session_count"], 1)
        self.assertNotIn("show the workflow", json.dumps(result))

    def test_since_cutoff_excludes_old_events_and_excluded_sessions(self):
        now = datetime.now(UTC)
        self.write_session("old", [message(now - timedelta(days=40), "user", "/skill:alpha old")])
        self.write_session("new", [message(now, "user", "/skill:alpha current")])

        recent = count_usage(self.sessions, [self.skills], since=now - timedelta(days=7))
        self.assertEqual(recent["skills"]["alpha"]["explicit_invocations"], 1)
        excluded = count_usage(self.sessions, [self.skills], exclude_sessions={"new"})
        self.assertEqual(excluded["skills"]["alpha"]["explicit_invocations"], 1)

    def test_malformed_jsonl_is_skipped_and_reported(self):
        path = self.sessions / "bad.jsonl"
        with path.open("w", encoding="utf-8") as stream:
            stream.write("{not json}\n")
            stream.write(json.dumps(message(datetime.now(UTC), "user", "/skill:alpha")) + "\n")

        result = count_usage(self.sessions, [self.skills])
        self.assertEqual(result["malformed_lines"], 1)
        self.assertEqual(result["skills"]["alpha"]["explicit_invocations"], 1)


if __name__ == "__main__":
    unittest.main()
