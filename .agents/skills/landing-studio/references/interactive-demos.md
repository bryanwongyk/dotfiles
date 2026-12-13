# Interactive demonstrations

Use a demo when a visitor learns something by doing that they would struggle to infer from a still. Prefer an annotated capture for a simple visual fact, a short sequence for a change over time, or a worked example for a service. A decorative fake control undermines trust.

## Specify a small, honest experience

Write one sentence before coding.

> Starting from [recognisable state], the visitor can [one meaningful action], see [observable consequence] and understand [why this matters].

Use [product fidelity](product-fidelity.md) to choose between a live sandbox, a faithful reconstruction, a recorded walkthrough and an explicitly labelled illustration. State the limits beside the experience when they affect interpretation. A preset comparison should not imply arbitrary live processing. Label fictional inputs and outputs when they could be mistaken for real results.

## Design the states

| State | Visitor experience |
|---|---|
| Before input | Safe example content, a useful first impression and an obvious affordance |
| Action | A descriptive label or familiar control, reachable by touch and keyboard |
| Pending | Visible progress when needed, prevent accidental duplicate actions, support cancellation when practical |
| Result | Keep enough of the initial state visible to tell what changed. Preserve relevant choices. |
| Empty or failure | Explain limits near the input. Offer an example, retry or reset without losing unrelated work. |
| Repeat or exit | Undo, replay, reset or return with focus restored. Preserve the path to the real offer. |

Match the demonstrated sequence to the source. If a real workflow requires several views, use labelled steps or real transitions. Never create an impossible combined screen to fit the hero. If the interaction exists only on the marketing page, make its explanatory purpose clear.

Use local fixtures when possible. Avoid soliciting personal uploads for a sample. Do not send data, issue requests with side effects or require a live account to demonstrate a fictitious outcome. Stop or pause competing media. Keep audio user initiated. Provide a static or text equivalent.

## Test the mechanism

Try the primary task, an alternative valid choice, an unmatched input, rapid changes and return or reset. Check touch, keyboard, focus, announced changes and a failed asset. Check that scrolling past the demo remains easy. Verify a primary action outside the demo still works after exploration. Where appropriate add a project-level regression test for the most misleading failure.
