---
name: reducing-entropy
description: Adversarial deletion-biased design and refactor pass — minimize total code in the end state.
disable-model-invocation: true
---

# Reducing Entropy

Adversarial deletion lens: **measure the final codebase, not the effort to get there.** Writing 50 lines that delete 200 lines is a win; keeping 14 functions to avoid writing 2 is a loss.

## Workflow

1. **Pick a calibration mindset** from the Reference Map below if the tradeoff touches abstraction, composition, or YAGNI vs. PAGNI.
2. **Run the Three Questions** against the proposed change or target code:
   - **Smallest end state:** What is the smallest codebase that solves this (2 functions instead of 14, or 0 by deleting the feature)?
   - **Net code delta:** Count lines before and after. If net LOC increases, require an explicit justification (e.g., a PAGNI architectural foundation, security boundary, or concrete bug/invariant fix); otherwise shrink or reject the addition.
   - **Maximum deletion:** What does this change make obsolete? What existed only because of what we're replacing?
3. **Challenge status-quo and speculative justifications:**
   - *"Keep what exists"* → measure end-state size, not diff size.
   - *"Adds flexibility"* → name the concrete caller today, or drop it (YAGNI).
   - *"Better separation"* / *"Easier to understand"* → check whether splitting actually reduces total code and reader jumps.
4. **Verify behavior (completion check):** Confirm existing behavior and tests still pass after deletions, and report net lines removed plus any kept additions with their explicit rationale.

## When to Stand Down

- The codebase is already minimal for what it does.
- Strong framework conventions or regulatory/security invariants require the structure (see `expensive-to-add-later.md`).

## Reference Mindsets

Load the matching mindset when calibrating a tradeoff:

| Tradeoff | Read |
| --- | --- |
| Simple (untangled) vs. easy (familiar) | [references/simplicity-vs-easy.md](references/simplicity-vs-easy.md) |
| Generic data structures over bespoke abstractions | [references/data-over-abstractions.md](references/data-over-abstractions.md) |
| Pulling tangled responsibilities apart to compose | [references/design-is-taking-apart.md](references/design-is-taking-apart.md) |
| When adding now beats 10× retrofit cost (PAGNI) | [references/expensive-to-add-later.md](references/expensive-to-add-later.md) |
