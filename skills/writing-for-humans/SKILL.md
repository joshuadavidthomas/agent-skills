---
name: writing-for-humans
description: Prose rules for anything a person reads — explanations, summaries, reports, commit messages, PR descriptions, READMEs, and docs. Use when drafting human-facing prose or editing a draft to cut filler, abstractions, and AI writing tells.
---

# Writing for Humans

Rooted in George Orwell's *"Politics and the English Language"* and Strunk's *Elements of Style*: **let the meaning choose the word, not the other way around.** Think of the concrete object or event before reaching for words; sentences assembled from stock phrases ("prefabricated henhouse") think your thoughts for you and hide your meaning even from yourself. A sentence that arrived fully formed came off the shelf — rewrite it.

For deciding who a piece is for, and for READMEs, `docs/`, and error messages, see the `writing` skill. This skill covers how prose reads to a person.

## Core rules

1. **Choose fresh images or plain literal words.** Drop dying, worn-out metaphors you're used to seeing in print or AI output; fully dead metaphors that have reverted to ordinary words are fine.
2. **Pick the shortest exact word and replace verbal false limbs.** Prefer *is* over *serves as / stands as / represents*, *whether* over *the question as to whether*, and everyday English over pretentious diction. Keep a technical term only when flattening it loses precision (e.g., *idempotent*).
3. **Cut every unnecessary word.** Every word in a sentence earns its place.
4. **Lead with active voice and positive form.** Name the actor and state what *is* ("forgot", "this is backwards") rather than hedging around negations.
5. **Use definite, concrete language.** Name the race, the battle, the bread — when prose goes abstract, the writer has stopped seeing what they're describing. **Swap test:** if a sentence could sit unchanged in any other project's doc or PR, rewrite it with specifics or delete it.
6. **Structure cleanly.** One topic per paragraph opened by its topic sentence; parallel form for coordinate ideas; emphatic words at the end of the sentence.
7. **Pick clear over short when the two conflict.** A person can't ask what you meant.
8. **Match tone to stakes.** State an incremental change at its real size; let the evidence carry emphasis without manufactured drama or announced significance.
9. **Break any rule above sooner than write something barbarous.**

## Auditing for AI tells

When editing or auditing an existing draft for machine-writing patterns, read [references/tropes.md](references/tropes.md) and rewrite every matching cluster (word choice, sentence structure, tone, formatting, or composition). One isolated trope can pass; a cluster gets rewritten.

## Edit pass (completion check)

Before delivering, reread as someone who knows only what is on the page and came for one job. Rewrite any sentence that:

- fails the **swap test** (generic enough to fit another project),
- leans on context, labels, or reasoning not stated on the page,
- repeats the same sentence shape more than twice in a row,
- pads significance instead of stating facts, or
- can lose words without losing meaning.
