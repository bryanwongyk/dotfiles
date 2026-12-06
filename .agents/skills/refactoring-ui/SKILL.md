---
name: refactoring-ui
description: Diagnose and fix concrete visual problems in product interfaces, or apply the same decision rules while building a screen. Use for targeted work on hierarchy, spacing, readability, color, forms, tables, navigation, or component polish.
---

# Refactoring UI

Identify the user's task, the affected surface, and the project's visual conventions. For an existing screen, inspect the rendered interface when available and check which shared components and tokens it uses. For a new screen, lay out one real task with realistic content. Use grayscale if color is masking the reading order. Build enough of the flow to learn where the layout breaks before designing the surrounding shell.

Use the matching rules for the symptoms you observe.

- [Hierarchy, spacing, and type](references/hierarchy-spacing-type.md) for crowded screens, competing actions, unclear groups, responsive sizing, and hard-to-scan text.
- [Font recommendations](references/font-recommendations.md) when selecting a family or comparing pairings for application UI, headlines, or articles.
- [Color, depth, and images](references/color-depth-images.md) for weak contrast, noisy accents, inconsistent layers, and awkward crops or assets.
- [Components and states](references/components-and-states.md) for choosing or refining patterns in forms, tables, navigation, overlays, and common page layouts.

Prefer the smallest change that resolves the symptom. Try existing tokens before adding values. If nearby values seem interchangeable, compare the current token with its neighbors in the actual screen. Treat example dimensions and treatments as starting points. Match the product's visual tone through its existing type, color, corner shapes, and copy.

During implementation, check the affected UI with representative content, states, and screen widths. Check keyboard focus and contrast where the change can affect them. During review, connect each finding to a visible symptom, the user task it interferes with, and a concrete adjustment. State which observations come from source inspection when a rendered check is unavailable.

Adapted from Adam Wathan and Steve Schoger's *Refactoring UI* and its Color Palettes, Component Gallery, and Font Recommendations companions.
