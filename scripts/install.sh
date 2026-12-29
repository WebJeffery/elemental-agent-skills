#!/usr/bin/env bash
# Install the three elemental skills into an agent's skills directory.
# Usage:
#   ./scripts/install.sh claude|codex|agents [--project /path/to/project]
set -euo pipefail

target="${1:-}"
project=""

if [[ "${2:-}" == "--project" ]]; then
  project="${3:?--project needs a path}"
fi

case "$target" in
  claude) rel=".claude/skills" ;;
  codex)  rel=".codex/skills" ;;
  agents) rel=".agents/skills" ;;
  *)
    echo "Usage: $0 claude|codex|agents [--project /path/to/project]" >&2
    exit 1
    ;;
esac

if [[ -n "$project" ]]; then
  dest="$project/$rel"
else
  dest="$HOME/$rel"
fi

src="$(cd "$(dirname "$0")/.." && pwd)/skills"

mkdir -p "$dest"
for skill in design-principles project-goals empirical-research; do
  rm -rf "$dest/$skill"
  cp -R "$src/$skill" "$dest/$skill"
  echo "installed $skill -> $dest/$skill"
done

echo "Done. Restart your agent session to pick up the new skills."
