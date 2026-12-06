# Immersive editorial

## Reference patterns

- **Stripe Press** stages its catalog as a bookshelf. Book spines and covers introduce the titles, and opening a book lets visitors inspect the pages. The featured object carries the art direction and gives visitors a concrete way to explore. [Stripe Press](https://stripe.press/) · [Designer’s launch notes](https://xitter.cf/devinjacoviello/status/2122725822704623925)
- **Shopify Winter ’26** uses a scroll-driven gallery of Renaissance-inspired scenes to frame a large release. Gallery transitions provide pacing, while named categories give readers a way into specific updates. [Shopify Winter ’26](https://www.shopify.com/editions/winter2026) · [Shopify Design case study](https://rgd.ca/hiring-designers/award-winners/2026-in-house-award-winners/the-renaissance-edition)

## Build

- **Choose an organizing idea from the material.** State what visitors explore and map it to sections and actions. A collection can use repeatable object cards with inspectable details. A release can use themed chapters with a category index. Reuse that logic through the page.
- **Design the reading order and the direct route.** The entry should establish the subject and offer a clear next action. Give chapters descriptive headings and stable links when visitors may arrive at or share a particular section. Provide a visible index for a long page. Keep essential actions such as reading details, viewing an item, or buying within clear reach.
- **Give each section a focal asset.** Let an original image, object, or useful demo carry the composition. Define its crop, placement, and relationship to text at wide and narrow widths. Use a display face or larger type scale for editorial headings, and a readable text measure for descriptions. Give captions, links, and controls consistent treatment across chapters.
- **Use motion for a specific job.** Consider revealing an object surface, showing how an item opens, or marking a chapter transition. Keep native scrolling and let visitors move at their own pace. Provide explicit controls for essential interactions that would otherwise rely on hover, drag, or scroll position.
- **Build the readable page first.** Render headings, copy, destinations, and meaningful static imagery independently of effects. Reserve layout space for media and defer heavy assets outside the first view. Add motion or 3D where depth or manipulation communicates something useful, with a still image and equivalent links or controls for reduced motion, slow connections, or failed rendering.

## Check

- Given a first visit, when the entry view loads, the visitor can name the subject and find where to start. As they scroll, each section has a clear focal point and readable text.
- Given a visitor looking for a known item or update, when they use the index or open a direct link, they reach the intended content without waiting through the presentation. Check that sticky navigation leaves the target heading visible.
- Given a narrow touch viewport or keyboard-only navigation, when the visitor explores the page, all essential content and actions are reachable. Check cropping, focus visibility, text contrast over imagery, and alternate controls for custom gestures.
- Given reduced motion or a failed effect, when the page loads, the content, navigation, and primary action work. On a representative mobile viewport with a throttled connection, verify that media does not block reading or cause large layout shifts.
