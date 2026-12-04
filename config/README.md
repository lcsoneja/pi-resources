# Config copies (reference, not drop-in)

| File | Origin | Contains secrets? |
| --- | --- | --- |
| `settings.live.json` | `~/.pi/agent/settings.json` | No — package list, permissions, theme, thinking defaults |
| `AGENTS.user.md` | `~/.pi/agent/AGENTS.md` | No — user-level instructions |
| `fabric.example.json` | template only — no live `~/.pi/agent/fabric.json` existed | No — engine/executor settings |

**Never added:** `auth.json`, `models.json`, `models-store.json`, `trust.json`, `vision.json`, `web-search.json`, `.jsonl` logs.

To adopt on a new machine, prefer the installer scripts (they merge and back up) over copying these files over an existing setup.
