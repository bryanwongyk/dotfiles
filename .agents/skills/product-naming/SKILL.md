---
name: product-naming
description: Generate, screen and rank names for products, apps, companies and brands. Use for naming or renaming, spoken recall and spelling tests, App Store and Google discoverability, brand fit and matching domain research. Excludes naming code identifiers.
---

# Product naming

Aim for a name someone can hear once, type from memory, find in the right store and recognise on the product.

## Establish the brief

Use the conversation, product and existing visual identity. Identify the audience, emotional promise, likely future scope, discovery channels, languages, markets and acceptable domains. Separate hard constraints from preferences. Ask only about gaps that would change the decision.

Track reactions as reasons. If someone likes the warmth of a crowded dictionary word but dislikes a forced pairing, carry the warmth into a new direction. Retire rejected sounds and associations. When the user has chosen, respect the choice and focus on the requested next step.

## Explore before narrowing

For an open search, generate dozens privately across at least four genuinely different directions. For a review of supplied names, start with those.

- Find a concrete object or ritual with the right feeling, such as a locket for preservation.
- Name the action, sensation or outcome in everyday language.
- Borrow a metaphor from a different field, animal behaviour or material.
- Coin a word from familiar sounds. Try a short blend, a natural compound or an abstract word with an obvious spelling.
- Try a deliberate departure from the expected category tone. Keep it if it makes sense to the intended audience.

Keep the strongest example from each direction before expanding any one family. Ten suffixes on one stem count as one direction. If a round fails, change the metaphor or sound pattern. Avoid forcing unrelated words together or dropping vowels just to find an open domain.

## Run the podcast test

1. Put each name in a natural spoken sentence such as “I saved it in ___.” Say it at conversational speed in the target accent. Prefer short names with a clear first spelling. Two syllables and ordinary sounds are useful starting points.
2. Predict what a listener would type. Include spaces, doubled letters, homophones, voice transcription, accidental words and awkward associations across the word boundary. Reverse the test by asking how a reader would pronounce it.
3. For close calls, offer a blind test. Hide the names, randomise short clips with the same carrier phrase, collect guesses before revealing spellings and check recall later. A synthetic voice is a rehearsal. Label predictions separately from actual listener responses.
4. Search the plausible guesses too. A second spelling is costly when it leads straight to a competitor. A name that needs “with a K” every time should rarely win.

## Verify the finalists live

Use current evidence when recommending names. For an explicitly offline brainstorm, label checks outstanding. Record the date, market, platform, exact queries and links. Only send public candidate strings to search services. Keep confidential product details out of queries.

### App stores

Check relevant stores and locales. For an Australian Mac app with planned mobile support, compare Australian and US Mac and iPhone results separately. Include Google Play when relevant. From this skill directory run the bundled Python 3 helper with the candidate and likely spoken variants.

```sh
python3 scripts/screen.py apple --countries au,us --entities macSoftware,software ExampleName "example name"
```

Read the first titles, exact matches, close spellings, subtitles and category overlap. The helper lists punctuation-insensitive title substrings for review. Inspect the actual store listing for serious conflicts. A single direct rival can outweigh dozens of unrelated hits. Prefer a quiet search, ideally single digits when discoverability matters. Compare variants side by side. Apple's Search API is a proxy for the storefront. Counts are returned rows, capped at 100, and cannot guarantee rank or name availability.

### Google and the wider web

Search quoted and unquoted names, the name plus “app” and category terms, likely misspellings and spaced variants. Check what dominates the first page, autocorrections and established meanings in target languages. Inspect actual product pages, browser extensions and adjacent tools. Cite concrete conflicts. Identify the search provider used if Google itself was unavailable.

Separate branded search from category SEO. A distinctive name can help someone find you again. Use descriptive subtitles and landing pages for category queries. Avoid invented SEO scores and ranking promises.

### Domains

Check exact domains first, usually .com and .app for apps. Consider a natural alternative extension or short modifier only if it reads well aloud. Try a real public link such as name.app/alex/type. A different extension does little to resolve a competing product with the same name.

```sh
python3 scripts/screen.py domains examplename.com examplename.app
```

The helper uses IANA's registry directory and RDAP. “No registry record” means apparently unregistered. Confirm sale availability, premium status and renewal pricing with a registrar before reporting a purchasable price. A blank website or missing DNS record proves nothing. Treat rate limits, unsupported registries and failures as unknown. Never count a failed lookup as zero hits. Flag relevant trademark checks separately. Naming research alone provides no legal clearance or authority to buy or publish.

## Make a decision

Try finalists in the same real surfaces, such as a menu command, a small app icon, a search result and a shared board URL. Describe a distinctive visual or motion idea that follows from the name. Check whether the name still works when the product expands beyond its first feature.

Rank a small shortlist against the same criteria. Lead with a favourite, why it wins and its biggest drawback. Show comparable evidence for spelling, store competition, web collisions, domains and brand fit. Include one revealing rejection if useful. If no name clears the brief, say which constraint failed and explore another direction. Stop when extra variations no longer improve the choice.

For a blind listening exercise, put the test before spoilers. Otherwise put the recommendation first. Keep the exhaustive candidate list and raw lookup output out of the response unless requested.
