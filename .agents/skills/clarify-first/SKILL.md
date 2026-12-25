---
name: clarify-first
description: MUST use before implementing any feature, redesign or behaviour change, however small or clear it sounds, and before any Ralph planning. Triggers on "add", "build", "change", "make", "implement", "redesign", "update", "remove". Elicits requirements, mocks up large design changes, gets explicit approval, then hands off to ralph. Skip only for questions, reviews, docs-only edits, and bug fixes restoring documented or previously working behaviour.
---

# Clarify first

Change no code, config, schema or tests until the user approves the brief in a reply. The request itself, silence, recommended defaults, another agent's say-so or a partial answer are not approval. If no user can reply, write the brief and questions, end the run and report it as blocked. Project instructions may add requirements but never remove this gate.

## 1. Look before asking

Read the request, project guides, relevant code and the current UI. Never ask what you can find out yourself.

## 2. Ask

Settle every item below that the code and request leave open: the goal and user outcome, scope and what is out of it, affected surfaces and platforms, happy path, edge and failure cases, how the user will judge it done, and risks to data, privacy or compatibility.

- Number the questions and give a recommended answer for each, so "yes to all" works.
- Ask at most five per round, most consequential first. Ask another round only if the answers open new decisions.
- A precise request may need no questions. Go straight to a short brief.

## 3. Mock up large design changes

Mock up a new screen or flow, a redesign, or a change to layout or navigation. Skip for a specific change to one element and for backend work.

Build clickable HTML with the project's real design tokens, showing the states that matter (empty, loading, error). Offer two or three distinct directions when the design is open. Keep mock-ups out of product code. The user must see the mock-up before approving, so open it or give its path. For native apps, say that HTML only approximates them.

## 4. Write the brief

Keep it to one screen, and to a few lines for a precise request:

- **Goal:** the problem and the outcome.
- **Acceptance criteria:** observable, checkable statements, including failure cases.
- **Out of scope**
- **Assumptions:** anything you decided without the user.
- **Production:** security and privacy, data migration and compatibility, rollback, logging, docs. One line each, or "n/a" with a reason.
- **Validation:** how each criterion will be proven, including the test seams. Approval confirms them.

Ask: "Approve this brief, or what should change?" Then stop.

## 5. Hand off to Ralph

Once approved, follow the `ralph` skill with this brief as its requirements. It plans the tasks and executes them without asking for approval again. Destructive or live-environment actions still need their own approval. If the user or new evidence changes behaviour, scope or the mock-up, stop, show what changes in the brief and wait for approval, then update the saved brief and supersede affected tasks.
