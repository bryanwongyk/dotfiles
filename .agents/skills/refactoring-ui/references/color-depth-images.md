# Color, depth, and images

## Color

| When you see | Try | Check |
| --- | --- | --- |
| The screen has many nearly identical shades | Build reusable ramps and assign roles. Use neutrals for most text, surfaces, and boundaries, primary color for key actions and selection, and supporting colors for status or differentiation. | Components share meaningful roles across the product. |
| A ramp looks good in isolation but has no usable endpoints | Pick a middle shade in context, such as on a primary button. Pick a light shade for a tint or surface and a dark shade for text, then fill the useful gaps. For neutrals, start from the light surface and dark text. | Try the ramp on buttons, text, borders, and tinted surfaces. Measure the combinations you actually use. |
| Tints or shades look washed out | When working in HSL, adjust saturation as lightness changes and test a modest hue shift if needed. Give neutrals a subtle warm or cool tint if it suits the product. | The shades still read as one family. HSL lightness values alone cannot establish contrast. |
| Muted text on a colored surface looks ashy or disabled | Use an opaque foreground related to the surface hue, tuned for both hierarchy and contrast. | Secondary text reads comfortably without taking over. |
| A badge or alert needs such a dark fill for white text that it dominates the page | Try a pale tinted surface with a dark foreground from the same color family. Save a solid high-emphasis treatment for a status that needs to interrupt or demand action. | Status stays clear at the intended priority. |
| A chart or status indicator depends on hue | Add words, arrows, direct labels, markers, or line patterns. Use visible lightness differences where they help distinguish series. | Meaning survives grayscale and the actual foreground/background colors retain sufficient contrast. |

The Color Palettes companion gives three useful patterns to try when starting from scratch.

- **One brand ramp.** Palette 1 pairs Cyan with Blue Grey neutrals and keeps supporting colors available for accents and states.
- **Two distinct brand ramps.** Palette 2 pairs Blue and Vivid Yellow with Blue Grey neutrals. Give each primary ramp a recognizable job so they stay distinct.
- **Neutral-led UI.** Palette 5 uses Blue Grey for the interface and its higher-contrast shades for primary actions. Use supporting ramps where a status or category needs distinction.

The final swatch section (PDF pp. 145–152) compares regular and vivid versions of several hue families and shows Blue Grey, Cool Grey, Grey, and Warm Grey together. Compare neutral temperature on large surfaces and compare hue intensity in small accents before assigning either to tokens.

## Depth and separation

| When you see | Try | Check |
| --- | --- | --- |
| Every container has a border and a shadow | Start with spacing or a surface change. Use a boundary where users need to identify a control, compare dense data, or distinguish adjacent regions. | Grouping, controls, and focus indicators remain clear. |
| Buttons, menus, and dialogs all appear equally elevated | Reuse a small set of elevation levels. A near-surface shadow can mark a raised control, a stronger shadow can lift a menu, and a dialog can use a more prominent layer and backdrop. | Depth makes it clear which surface sits in front. |
| A shadow looks heavy or muddy | Pair a broad, soft shadow with a tighter contact shadow where edges need definition. Fade the contact shadow at higher elevations. | The edge stays clear and the surface reads at the intended depth. |
| A flat layout needs a foreground layer | Try a subtle surface tone change, a crisp offset shadow, or deliberate overlap. Give overlapping images a small gap in the background color when edges collide. | The layer relationship holds at narrow widths without covering content. |
| A clear screen still feels visually flat | Style a detail already doing a job, such as an active navigation marker, a list icon, or an alert edge. A low-contrast background treatment can distinguish a section. | The accent supports the reading order. |

## Images and icons

| When you see | Try | Check |
| --- | --- | --- |
| Hero text is readable over some crops and illegible over others | Use a controlled overlay, reduce image contrast, move the text to a quieter area, or place the text on a solid surface. Use representative final photography when evaluating the composition. | Check the worst area behind the text at each relevant crop. |
| A large icon looks chunky, or a small logo becomes a blur | Use artwork designed for the target size. Give a small icon a larger container if the composition needs more presence. Simplify small logos or favicons at their rendered size. | The silhouette and stroke weight read at the actual size. |
| A whole-app screenshot becomes illegible when scaled down | Crop to the relevant detail, capture a narrower layout, or make a simplified representation when only the overall structure matters. | Viewers can see the part that supports the surrounding claim. |
| User uploads distort cards or disappear into the surface | Use a stable aspect-ratio container, a deliberate crop, and a fallback. Try a subtle inset edge for images that blend into the background. Preserve the full image when cropping would remove necessary information. | Try portrait, landscape, edge-colored, and missing images. |
