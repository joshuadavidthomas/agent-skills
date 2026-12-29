---
name: show-me-the-receipts
description: Dual cross-provider claim-vs-reality audit to catch half-done "shipped" work, test theater, placebo knobs, and inflated status updates after a fast build streak.
disable-model-invocation: true
---

# Show Me the Receipts

Read-only. Don't fix anything, and don't apologize.

Fast streaks breed mutual laziness: you start rounding narrow checks up to "done" and burying caveats, and I start rubber-stamping green counters to protect momentum. Neither of us checks the receipts. Stop the routine and verify every claim we've shipped against what actually runs.

## Dispatch

1. **Two distinct families, high effort, in parallel.** Pick two frontier providers different from your own (or the models named in the invocation). If fewer than two external providers are available, say so before running.
2. **Start from the claims, not just the code.** Give both models one identical, neutral brief pulling every concrete "done", "shipped", or "verified" claim from this session's status updates, recent commits, roadmap `[x]` items, and docs — verbatim, without softening or defending them — plus primary paths and commands. Frame it as a **claim-vs-reality and verification audit** (not "adversarial exploit/bypass").
3. **Check every claim at the real boundary.** Ask both models to run the real binary, CLI, build, or live seam wherever safe — tagging every finding **`[RAN]`** (executed live) or **`[READ]`** (verified in source) — and hunt specifically for:
   - **Half-done "shipped" work:** Features checked off, documented, or reported as complete that are scaffolding-only, missing runtime callers, or quietly skip the hard case ("done… except").
   - **Test theater:** Passing tests that mock out the real boundary, pass fake inputs to pure helpers instead of invoking the real CLI/server/build, or check strings/IR instead of live behavior.
   - **Placebo knobs & dead seams:** Flags, config fields, options, hooks, or guards that are parsed, documented, or printed, and silently ignored or hardcoded at runtime.
   - **Inflated verification & silent downgrades:** Narrow checks (compiled, in-memory dry run) reported as end-to-end proof; swallowed errors, fail-open fallbacks, or real inputs and lifecycle edges never exercised.

## Synthesis

Wait for both models to finish, then relay unfiltered:
- **Claim-vs-reality ledger:** Each major claim → holds up / half-done / false, with `[RAN]`/`[READ]` evidence.
- **Test theater & placebo knobs:** Where green counters hid unwired or broken behavior.
- **Where our updates overstated it:** Inflated verification claims, quiet omissions, and buried "done… except" caveats, owned plainly.
- **What holds up (and auditor overreach):** Verified solid work, plus any auditor claim not backed by primary evidence.
- **Next move:** What needs real fixes, what needs honest downgrading in docs/roadmap, and what to delete. Wait for my call.
