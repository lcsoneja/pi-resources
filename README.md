# pi-resources

Private backup of my **Pi coding agent** setup: skills, custom extensions, prompt templates, and configuration templates — sized so a Raspberry Pi (or any fresh machine) can clone it and be productive in minutes.

**No credentials live here.** `auth.json`, `models.json` (API keys), `trust.json`, and logs are excluded by `.gitignore` and were not copied. You authenticate on each machine with `/login`.

## What is inside

| Path | Contents |
| --- | --- |
| `skills/user/` | Skills from `~/.pi/agent/skills` |
| `skills/shared/` | Skills from `~/.agents/skills` (larger set: Azure, Tavily, design, science) |
| `extensions/` | Custom local extensions (`~/.pi/agent/extensions`) |
| `prompts/` | Prompt templates exposed as slash commands: `commit`, `debug`, `plan`, `review`, `card` |
| `config/` | `settings.live.json`, `AGENTS.user.md` (live copies, secrets stripped) + `fabric.example.json` (no live `fabric.json` existed on the source machine) |
| `packages.txt` | `pi list` output — the npm package sources to reinstall |
| `scripts/` | `install.sh` (Linux/RPi), `install.ps1` (Windows), `sync-from-machine.ps1` (refresh this repo) |
| `docs/` | `RASPBERRY_PI.md` — arm64 caveats and a minimal profile |

## Quick start on a Raspberry Pi

```bash
# 1. Pi itself
npm install -g --ignore-scripts @earendil-works/pi-coding-agent   # requires Node.js 22.19+
pi --version

# 2. This repo
git clone git@github.com:lcsoneja/pi-resources.git ~/pi-resources
cd ~/pi-resources

# 3. Install resources (minimal profile: no browser/desktop automation)
./scripts/install.sh --minimal

# 4. Authenticate (keys are per machine, never in this repo)
pi
/login
```

Then open a project folder and run `pi`.

## Quick start on Windows

```powershell
git clone https://github.com/lcsoneja/pi-resources.git C:\Users\<you>\pi-resources
cd C:\Users\<you>\pi-resources
.\scripts\install.ps1 -Minimal
```

## Updating this repo from the live machine

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\sync-from-machine.ps1
```

It re-copies skills/extensions/prompts/config, re-runs the secret scan, and leaves the commit to you (nothing is pushed automatically).

## Layout notes

- The Pi agent directory is `~/.pi/agent`. Project config lives in `<project>/.pi/`.
- Skills are discovered from `~/.pi/agent/skills`, `~/.agents/skills`, project `.pi/skills`, and project `.agents/skills`.
- Settings merge: project `.pi/settings.json` overrides the agent-directory `settings.json`; resource lists combine.
- On a Raspberry Pi, prefer **symlinks** (`install.sh --link`) so `git pull` updates skills in place.
