#!/bin/sh
# Printed text is added to the agent's context on every prompt.
echo "Before acting, match this request against the Skills table in AGENTS.md and read every matching SKILL.md. A feature or behaviour change starts with clarify-first: no edits before the user approves."

if ! problems=$("$(dirname "$0")/../check-skills.sh" 2>&1); then
  echo "Skills are out of sync. Tell the user, then link them and add them to the Skills table:"
  echo "$problems" | head -10
fi
