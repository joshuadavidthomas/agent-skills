---
name: step-back
description: Mid-session circuit breaker to spot accidental complexity, XY problems, speculative generality, and uncalibrated caution — with an optional cold read from a fresh frontier model.
disable-model-invocation: true
---

# Step Back

Stop. Don't change anything, and don't apologize.

Diagnose where we are from first principles:
- **Real goal & blast radius:** Zoom out past the current task or PR to what we're actually trying to ship — check whether this work is even on the critical path to it, and separate load-bearing obligations from in-flight work.
- **Accidental complexity:** Call out any XY problem, sunk-cost momentum, speculative generality (YAGNI), vestigial compatibility, unverified constraints, or tautological checks.
- **Chesterton's Fence:** Understand why a fence stands before tearing it down, tear down any whose reason is gone, and notice when you're building one across an empty road.
- **Direct path:** Name the simplest solution from today's facts and what actually breaks if we drop the rest.

Rank by impact and wait for my call.

If invoked with `outside`, `fresh`, or a model name, have a fresh read-only frontier model do a cold read of this session and the relevant files directly (without your framing) using these same checks, and relay its take unfiltered.
