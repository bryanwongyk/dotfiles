#!/bin/sh
# Fails when a skill is copied, unlinked or missing from the table in AGENTS.md.
repo=$(cd "$(dirname "$0")" && pwd -P)
skills="$repo/.agents/skills"
status=0

fail() { echo "$1"; status=1; }

for dir in "$skills"/*/; do
  name=$(basename "$dir")
  grep -qF "\`$name\`" "$repo/AGENTS.md" || fail "not in AGENTS.md table: $name"
  for target in "$HOME/.agents/skills" "$HOME/.claude/skills"; do
    [ "$target/$name" -ef "$skills/$name" ] && [ -e "$target/$name" ] || fail "not linked: $target/$name"
  done
done

for target in "$HOME/.agents/skills" "$HOME/.claude/skills"; do
  for entry in "$target"/*; do
    [ -d "$skills/$(basename "$entry")" ] || fail "not in dotfiles: $entry"
    [ -L "$entry" ] || [ -L "$target" ] || fail "not a symlink: $entry"
  done
done

[ "$status" -eq 0 ] && echo "All skills are linked and listed."
exit "$status"
