# Hierarchy, spacing, and type

## Visual priority

| When you see | Try | Check |
| --- | --- | --- |
| A primary action still gets lost after increasing its size or saturation | Reduce emphasis on neighboring buttons, icons, and containers. Use a filled treatment for the main action and quieter treatments for supporting actions. | The intended next action reads first. Secondary actions still look interactive. |
| Supporting text is tiny or thin | Restore a readable size and weight. Use a quieter foreground color to signal its role. | The text remains legible on its actual surface. |
| A solid icon outweighs its label | Soften the icon color or use a lighter icon variant. If a divider looks harsh, try a gentler color with enough weight to stay visible. | The label carries the emphasis and controls remain identifiable. |
| A page or section title crowds out the content | Keep its semantic heading level and style it for its visible role. A section heading can read like a compact label. | The document outline still makes sense and the important content stands out. |
| A block of read-only label/value pairs is slow to scan | Remove labels where the value is self-explanatory, or combine them into phrases such as “3 bedrooms.” Keep labels visible when users scan for the field name, as in specifications. | Every value remains understandable. Form controls retain accessible labels. |
| A low-frequency destructive action dominates the screen | Use a quieter action treatment in the main view. When the user opens a confirmation, explicitly name the consequence and give the destructive decision appropriate emphasis there. | The action is discoverable and its consequence is clear. |

## Spacing and responsive layout

| When you see | Try | Check |
| --- | --- | --- |
| A heading, label, or helper could belong to either neighbor | Tighten the spaces within the group and increase the space between groups. Try spacing before adding separators. | The relationship is obvious with decoration removed. |
| Every component has slightly different padding | Use a finite spacing scale with smaller steps for close relationships and larger steps for sections. Start with generous room and tighten for the density the task needs. | The rhythm is consistent and users can still compare the information they need on screen. |
| A short form is stretched across a wide desktop canvas | Give the form a content-driven maximum width. Move supporting copy into an adjacent column if it improves scanning on wider screens. | Inputs stay comfortable to use at both ends of the supported width range. |
| A sidebar grows too wide on desktop or wraps awkwardly at intermediate widths | Give it a stable or bounded width while the main pane flexes. Change the navigation layout when both panes can no longer fit. | Resize across the transition and check labels and content. |
| A card changes width erratically as grid spans change | Set a useful maximum width and let the card shrink when the available space requires it. | The content determines how much room the card needs. |
| The desktop type ratio or button proportions break on mobile | Tune headline size, body size, and control padding separately. Large display type often needs a bigger adjustment than body text. | The heading wraps well and controls remain usable. |

## Typography

| When you see | Try | Check |
| --- | --- | --- |
| Similar labels use many near-identical sizes or weights | Consolidate into role-based type tokens. Compare regular text and one stronger weight before adding more weights. | The scale still covers body text, labels, and headlines. |
| Mixed-size text in the same row looks misaligned | Align text baselines, especially for headings with adjacent links or values. | The text reads as one row. |
| Prose is hard to track or headings look loosely spaced | Constrain prose independently of nearby media. Roughly 45–75 characters per line is a useful starting point. Give longer or small multiline text more leading and tune large headings more tightly. | Read actual wrapped text at supported widths. |
| Centered paragraphs are tiring or numbers are hard to compare | Align long prose to the start of the reading direction. Right-align numeric columns and consider tabular numerals. | Line starts and comparable digits are easy to find. |
| Dense links are visually overwhelming | Use context, weight, or a quieter treatment for repeated interface links. Preserve clear affordance for links embedded in prose and visible keyboard focus. | Links are recognizable in their resting and focused states. |
| A promising font looks poor in the actual screen | Use the [font recommendations](font-recommendations.md) to compare candidates in the role they need to fill. | The font works at the actual sizes and weights the screen needs. |
| Tight display text or all-caps labels feel uneven | Start from the font's spacing. Test slightly tighter tracking on a large headline or slightly more tracking on short all-caps labels. | Actual words remain easy to read. |
