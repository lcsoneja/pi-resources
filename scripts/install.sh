#!/usr/bin/env bash
# install.sh - install Pi resources from this repo into the local Pi agent directory.
# Usage: ./scripts/install.sh [--minimal] [--link] [--force] [--dry-run] [--no-packages]
set -euo pipefail

REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
AGENT="${PI_CODING_AGENT_DIR:-$HOME/.pi/agent}"
SHARED="$HOME/.agents/skills"
MINIMAL=0; LINK=0; FORCE=0; DRY=0; PKGS=1

for arg in "$@"; do
  case "$arg" in
    --minimal) MINIMAL=1 ;;
    --link) LINK=1 ;;
    --force) FORCE=1 ;;
    --dry-run) DRY=1 ;;
    --no-packages) PKGS=0 ;;
    -h|--help) sed -n '2,4p' "$0"; exit 0 ;;
    *) echo "unknown option: $arg" >&2; exit 2 ;;
  esac
done

run() { if [ "$DRY" = 1 ]; then echo "  [dry] $*"; else eval "$@"; fi; }
say() { printf '\n%s\n' "$*"; }

say "Pi resources installer"
echo "  repo:  $REPO"
echo "  agent: $AGENT"
echo "  mode:  $([ "$MINIMAL" = 1 ] && echo minimal || echo full) / $([ "$LINK" = 1 ] && echo symlink || echo copy)"

mkdir -p "$AGENT/skills" "$AGENT/prompts" "$AGENT/extensions"

# --- skills ---------------------------------------------------------------
say "1/4 skills"
if [ -d "$REPO/skills/user" ]; then
  for d in "$REPO"/skills/user/*/; do
    [ -d "$d" ] || continue
    name="$(basename "$d")"
    target="$AGENT/skills/$name"
    if [ -e "$target" ] && [ "$FORCE" != 1 ] && [ "$LINK" != 1 ]; then echo "  skip (exists): $name"; continue; fi
    run "rm -rf \"$target\""
    if [ "$LINK" = 1 ]; then run "ln -sfn \"$d\" \"$target\""; else run "cp -R \"$d\" \"$target\""; fi
  done
fi

if [ "$MINIMAL" = 0 ] && [ -d "$REPO/skills/shared" ]; then
  mkdir -p "$SHARED"
  for d in "$REPO"/skills/shared/*/; do
    [ -d "$d" ] || continue
    name="$(basename "$d")"
    target="$SHARED/$name"
    if [ -e "$target" ] && [ "$FORCE" != 1 ] && [ "$LINK" != 1 ]; then continue; fi
    run "rm -rf \"$target\""
    if [ "$LINK" = 1 ]; then run "ln -sfn \"$d\" \"$target\""; else run "cp -R \"$d\" \"$target\""; fi
  done
fi

# --- prompts --------------------------------------------------------------
say "2/4 prompts"
if [ -d "$REPO/prompts" ]; then
  for f in "$REPO"/prompts/*; do
    [ -f "$f" ] || continue
    name="$(basename "$f")"
    [ -e "$AGENT/prompts/$name" ] && [ "$FORCE" != 1 ] && continue
    run "cp -f \"$f\" \"$AGENT/prompts/$name\""
  done
fi

# --- extensions -----------------------------------------------------------
say "3/4 extensions"
if [ -d "$REPO/extensions" ]; then
  for f in "$REPO"/extensions/*.ts "$REPO"/extensions/*.js; do
    [ -f "$f" ] || continue
    name="$(basename "$f")"
    run "cp -f \"$f\" \"$AGENT/extensions/$name\""
  done
fi

# --- config (never overwrites silently) ------------------------------------
say "4/4 config"
if [ -f "$AGENT/AGENTS.md" ] && [ "$FORCE" != 1 ]; then
  echo "  AGENTS.md exists — left untouched (use --force to replace; a backup is made)"
else
  if [ -f "$AGENT/AGENTS.md" ]; then run "cp \"$AGENT/AGENTS.md\" \"$AGENT/AGENTS.md.bak-$(date +%Y%m%d%H%M%S)\""; fi
  run "cp -f \"$REPO/config/AGENTS.user.md\" \"$AGENT/AGENTS.md\""
fi
echo "  settings.live.json and fabric.live.json are reference copies: merge by hand (project .pi/ wins)."

# --- packages -------------------------------------------------------------
if [ "$PKGS" = 1 ]; then
  say "packages"
  if [ "$MINIMAL" = 1 ]; then
    CORE="npm:pi-fabric npm:pi-memory npm:pi-t-plan npm:pi-web-access npm:pi-lens npm:pi-subagents"
    for p in $CORE; do run "pi install $p || true"; done
  else
    grep -Eo 'npm:[^ ]+' "$REPO/packages.txt" 2>/dev/null | sort -u | while read -r p; do run "pi install $p || true"; done
  fi
fi

say "done"
echo "Next: run 'pi', then /login (keys are per machine and are NOT in this repo)."
echo "Then /reload in an open session so new skills and prompts appear."
