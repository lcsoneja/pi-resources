# Raspberry Pi notes

## What works well
- All **skills** and **prompt templates** — they are plain Markdown; zero runtime cost until a skill loads.
- **Memory, planning, web access, subagents, `pi-fabric`** — pure TypeScript/Node, arm64 fine.
- Editing and refactoring work on any Pi model route you authenticate with.

## What to skip on a Pi
| Component | Why |
| --- | --- |
| `@onkernel/browser-loop` | Needs a desktop Chrome build; heavy on arm64. |
| `@injaneity/pi-computer-use` | Desktop UI automation (macOS/Windows oriented). |
| `pi-browser-harness` | Same class of dependency; only if you attach a real Chrome. |
| Local model serving | A Pi 4/5 cannot host a useful coding model; use an API route or a remote server. |

`./scripts/install.sh --minimal` skips all of the above and installs only the portable core.

## Power and thermals
- A Pi 5 with an NVMe hat is the comfortable baseline; a Pi 4 works but git operations and `npm` installs are slow.
- Use a heatsink + fan case; long `npm` installs will thermally throttle without one.
- If you run the Pi headless over SSH, keep `pi` sessions short — long sessions on 1 GB–8 GB of RAM are the real limit, not CPU.

## Suggested Pi-side profile
```bash
./scripts/install.sh --minimal --link    # symlink skills so `git pull` updates them
sudo apt install -y git nodejs npm       # if `pi` is not installed yet
pi --version && pi auth status
```

## Keeping it in sync
```bash
cd ~/pi-resources && git pull      # if installed with --link
./scripts/install.sh --minimal --force   # if installed by copy
```
