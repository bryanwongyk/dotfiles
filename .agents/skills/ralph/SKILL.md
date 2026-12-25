---
name: ralph
description: Plan and execute implementation as a Ralph task loop. Use right after a clarify-first brief is approved, when the user mentions Ralph, or to resume work in a repository with a ralph/ folder.
---

Requirements and approval belong to [clarify-first](../clarify-first/SKILL.md). Without an approved brief or an existing approved plan for this work, run it first. Do not interview or ask for approval twice.

1. Read the repository's Ralph instructions, runner, and existing plans in `ralph/`. Use the schema and status names the runner expects.
2. Turn the brief into tasks with IDs, dependencies, status, acceptance criteria, and validation. Each task is a small end-to-end slice that fits one context window. Keep one canonical task graph. If the repository already uses `ralph/tasks.json` and per-task files, preserve the runner contract, existing IDs, and completed work.
3. Before any code, save the approved brief and approval date in `ralph/` and link its tasks to it, creating `ralph/tasks.json` if no plan exists. A plan for other work, or one without recorded approval, does not authorise this change. On resume, reread the brief and recheck in-progress tasks. Create extra artifacts only when the repository needs them. Do not invent runner commands.
4. Take the next unblocked task. Write its test and see it fail, then implement. Mark it done only when its validation and the repository's test, build, lint, and format checks pass and affected docs are updated; otherwise leave it open and add a fix or blocked task. Never weaken a check. Repeat until done.
5. Follow [review-and-ship](../review-and-ship/SKILL.md), then report each acceptance criterion as met, not met, or unverified. Stop early only at a real blocker or a change to the approved scope.
