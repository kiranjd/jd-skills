#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SKILLS_DIR="$REPO_ROOT/skills"
AGENT_DIRS=(
  "$HOME/.claude/skills"
  "$HOME/.codex/skills"
  "$HOME/.gemini/config/skills"
  "$HOME/.gemini/skills"
)

python3 "$REPO_ROOT/scripts/validate-skills.py" "$SKILLS_DIR"

# Prune dangling symlinks pointing into this repo
for dir in "${AGENT_DIRS[@]}"; do
  [ -d "$dir" ] || continue
  for link in "$dir"/*; do
    [ -L "$link" ] || continue
    target="$(readlink "$link")"
    if [[ "$target" == "$SKILLS_DIR/"* ]] && [ ! -e "$link" ]; then
      rm -f "$link"
    fi
  done
done

# Link every skill into each agent harness
for entry in "$SKILLS_DIR"/*; do
  [ -f "$entry/SKILL.md" ] || continue
  name="$(basename "$entry")"
  for dir in "${AGENT_DIRS[@]}"; do
    mkdir -p "$dir"
    ln -sfn "$entry" "$dir/$name"
  done
done

count="$(find "$SKILLS_DIR" -mindepth 1 -maxdepth 1 -type d | wc -l | tr -d ' ')"
echo "Synced $count skills from $SKILLS_DIR to Claude, Codex, Antigravity, and Gemini."
