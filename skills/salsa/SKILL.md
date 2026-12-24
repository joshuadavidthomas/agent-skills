---
name: salsa
description: >
  Salsa incremental computation architecture for Rust. Use when designing,
  implementing, or reviewing Salsa databases, tracked functions,
  input/tracked/interned structs, accumulators, cycles, durability, LRU/memory
  bounds, cancellation, LSP integration, or incrementality tests
  (#[salsa::db], #[salsa::input], #[salsa::tracked], #[salsa::interned],
  #[salsa::accumulator], salsa::Storage).
---

# Salsa: Incremental Computation for Rust

Salsa memoizes pure **tracked functions** over mutable **inputs**. Every input mutation advances a **revision**; on re-query, Salsa's **red-green algorithm** validates dependencies and stops downstream propagation whenever a recomputed result equals the cached value (**backdating** / **early cutoff**).

## Core Ingredients

- **Database (`#[salsa::db]`):** Owns `salsa::Storage<Self>` and implements `salsa::Database` (plus any layered DB traits); passed as `&dyn Db` to queries and `&mut db` for input mutations.
- **Inputs (`#[salsa::input]`):** The only mutable roots; `Copy` integer IDs with no `'db` lifetime. Tag stable roots with `HIGH`/`MEDIUM` **durability** so `LOW`-durability edits skip validating stable subgraphs.
- **Tracked functions (`#[salsa::tracked]`):** Pure memoized queries recording every input/field read. Tune with `returns(ref)`, `lru = N`, or `no_eq` (skips equality check — *disables* backdating; use only when `Eq` is impossible or costlier than recomputing downstream).
- **Tracked structs (`#[salsa::tracked]`):** Intermediate entities created inside tracked functions with `'db` lifetime, `#[id]` fields for cross-revision identity, and per-field change tracking.
- **Interned structs (`#[salsa::interned]`):** Value-deduplicated `Copy` IDs with `'db` lifetime for cheap equality (identifiers, types, paths).
- **Accumulators (`#[salsa::accumulator]`):** Side-channel outputs (e.g., diagnostics) emitted via `use salsa::Accumulator; Diagnostics(diag).accumulate(db);`.

Minimal canonical skeleton (full walkthrough in [references/overview/minimal-example.md](references/overview/minimal-example.md)):

```rust
use salsa::Accumulator;

#[salsa::db]
#[derive(Default, Clone)]
pub struct Database {
    storage: salsa::Storage<Self>,
}
#[salsa::db]
impl salsa::Database for Database {}

#[salsa::input]
pub struct SourceFile {
    #[returns(ref)]
    pub text: String,
}

#[salsa::accumulator]
pub struct Diagnostics(Diagnostic);

#[salsa::tracked]
fn parse(db: &dyn salsa::Database, file: SourceFile) -> Ast<'_> {
    let text = file.text(db); // dependency recorded
    // emit via: Diagnostics(diag).accumulate(db);
    parse_ast(db, text)
}
```

## Design & Review Demand Bar

When designing or reviewing a Salsa codebase, verify every changed query boundary against:

1. **Ingredient choice:** Inputs for external roots only; interned vs. tracked structs justified by identity/granularity (see `struct-selection.md`).
2. **Backdating & memory:** Position-independent IR where whitespace resilience matters; `returns(ref)` for large owned values; `lru` bounds on large intermediate caches; `no_eq` never mistaken for enabling backdating.
3. **Cycles:** Cycle recovery (`cycle_fn` / `cycle_result`) declared on *every* query that can participate in a cycle.
4. **Cancellation:** `Cancelled::catch` at host/LSP boundaries and manual cancellation checks inside expensive loops.
5. **Incrementality proof:** An event-log test verifying `WillExecute` vs. `DidValidateMemoizedValue` on a small edit.

## Where to Go Deeper

| I want to... | Read |
| --- | --- |
| Walk through a complete minimal project | [references/overview/minimal-example.md](references/overview/minimal-example.md) |
| Choose between input, tracked, and interned structs | [struct-selection.md](struct-selection.md) |
| Design tracked functions, return modes, `specify`, granularity | [query-pipeline.md](query-pipeline.md) |
| Structure a database with layered traits & side tables | [database-architecture.md](database-architecture.md) |
| Handle recursive or cyclic queries | [cycle-handling.md](cycle-handling.md) |
| Support cancellation in an LSP or CLI | [cancellation.md](cancellation.md) |
| Optimize validation with durability levels | [durability.md](durability.md) |
| Test that incremental reuse actually works | [incremental-testing.md](incremental-testing.md) |
| Control memory with LRU and `no_eq` | [memory-management.md](memory-management.md) |
| Build an LSP server backed by Salsa | [lsp-integration.md](lsp-integration.md) |
| Report diagnostics via accumulators vs. return pyramids | [accumulators.md](accumulators.md) |
| Graduate from prototype to production scale | [production-patterns.md](production-patterns.md) |
| Access low-level plumbing and Level 4 patterns | [advanced-plumbing.md](advanced-plumbing.md) |
