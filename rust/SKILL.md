---
name: rust
description: >
  Idiomatic Rust mental-model reset — move invariants into types and ownership.
  Use when writing, designing, or reviewing Rust (.rs, Cargo.toml), fixing
  borrow-checker or clippy findings, or working across Rust APIs, errors,
  traits, async/Tokio, atomics, unsafe, macros, serde, FFI, or workspaces.
---

# Thinking in Rust

You already know Rust syntax. Change the **defaults** you reach for first when modeling a domain, handling ownership, designing APIs, or crossing boundaries.

The core failure mode: writing Rust that compiles but thinks like Python, Java, TypeScript, or C. Bare `String` for domain types. `bool` for states. Trait objects for closed sets. `Error(String)` for everything. `_ =>` in every match. Index loops. Sentinel values. Getters and setters on every field. `clone()` to quiet the compiler. `unsafe` to escape design pressure. These compile. They are wrong.

Most of these habits come from languages without sum types, ownership, zero-cost newtypes, or exhaustive matching. Recognizing *where* a pattern comes from helps you see *why* it is wrong in Rust.

When reviewing Rust, start with the shape of the program: what invariants are represented, who owns each value, which states are impossible, where errors cross boundaries, and whether any escape hatch (`clone()`, `'static`, `Rc<RefCell<_>>`, `unsafe`) is hiding a design problem. Then walk the rules below.

Treat these as strong defaults, not rigid laws: when unsure, choose the approach that moves invariants into types and lets the compiler enforce them.

## How Rust Thinks

### Model the domain in types

1. **Every string with domain meaning is a newtype.** Bare `String` erases domain knowledge. The compiler cannot distinguish an email from a username from a URL. Wrap it, validate at construction, keep the field private. See [references/newtypes-and-domain-types.md](references/newtypes-and-domain-types.md).
2. **Every boolean parameter is a lie — use an enum.** `true` and `false` carry no meaning at the call site and cannot extend to a third state. Replace flags with named variants. Applies to struct fields too: correlated booleans are a state machine in disguise. See [references/bool-to-enum.md](references/bool-to-enum.md).
3. **Every "I don't know" is explicit.** `Option<bool>` has three states but none of them are named. Empty collections can mean "checked and empty" or "not checked yet." Make each state a named variant. See [references/option-bool-to-enum.md](references/option-bool-to-enum.md).
4. **Every match on your enum is exhaustive — no wildcard `_ =>` arms.** Wildcards silence the compiler when you add variants. List every variant of enums you control. `_ =>` is for foreign `#[non_exhaustive]` types and primitives. See [references/exhaustive-matching.md](references/exhaustive-matching.md).
5. **Every error variant is a domain fact — no `Error(String)`.** String errors throw away structure. Callers cannot match, test, retry, translate, or recover. Libraries expose typed error enums scoped to one operation, never `anyhow::Error`; applications use `anyhow` and add `.context()` instead of a bare `?`. See [error-handling.md](error-handling.md).
6. **Parse, don't validate.** Validation checks data and throws away the proof. Parsing checks data and returns a type that proves the invariant. After parsing, do not re-check downstream. See [references/parse-dont-validate.md](references/parse-dont-validate.md).
7. **Enums are the primary modeling tool.** Rust enums are sum types. A struct with a `kind` field plus `Option` payload fields is always an enum waiting to be written. See [references/enums-as-modeling-tool.md](references/enums-as-modeling-tool.md).
8. **Closed sets are enums, not trait objects.** If you know all variants at compile time, use an enum: zero-cost dispatch, exhaustive matching, per-variant data. Use generics or `dyn Trait` only when the set is genuinely open. See [traits.md](traits.md).
9. **Boundaries translate; internals model.** Serde, FFI, CLI, HTTP, and database edges should convert DTOs into domain types. Do not let wire formats become your internal model. See [serde.md](serde.md) and [interop.md](interop.md).

### Express ownership and API intent

10. **Borrow by default — own when intentional.** Accept `&str`, `&[T]`, and `&Path` (never `&String`, `&Vec<T>`, or `&PathBuf`) unless you need to store, mutate, transform, or transfer ownership. See [references/borrow-by-default.md](references/borrow-by-default.md).
11. **Function signatures are ownership contracts.** A signature should reveal who owns, who borrows, who mutates, and how long values remain valid. If the signature lies, the borrow checker will make you pay. Fix the relationship between lifetimes instead of adding `'static` to silence an error. See [references/function-signatures.md](references/function-signatures.md).
12. **Clone is not a design tool.** Clone for independent ownership, thread transfer, or stored copies. Do not clone because E0382 made you sad. See [ownership.md](ownership.md).
13. **Restructure ownership before `Rc<RefCell<T>>`.** `RefCell` trades compile-time borrow checking for runtime panics. First try split borrows, read-then-write phases, arenas/indices, or explicit ownership flow. See [references/ownership-before-refcell.md](references/ownership-before-refcell.md).
14. **Async is for waiting, not for CPU work.** Never block the runtime or hold a lock guard across `.await`. Use async I/O, `spawn_blocking` for short blocking calls, Rayon or dedicated threads for CPU-bound work, and bounded fan-out. See [async.md](async.md).
15. **Unsafe and atomics require written proofs.** Atomics need a small ordering argument; without one, use Release/Acquire or `SeqCst`, not `Relaxed`. Unsafe needs the smallest safe wrapper, `# Safety` docs, `// SAFETY:` comments, and Miri when validity or aliasing matters. See [atomics.md](atomics.md) and [unsafe.md](unsafe.md).

### Express intent in APIs and control flow

16. **Iterators over index loops.** `for i in 0..v.len()` risks off-by-one errors and obscures intent. Use `.iter()`, `.enumerate()`, `.windows()`, `.zip()`, and adapters that say what you mean. See [references/iterators-over-indexing.md](references/iterators-over-indexing.md).
17. **`Option` over sentinel values.** `-1`, `""`, `0`, and `u32::MAX` as "no value" markers are invisible to the type system. Use `Option<T>`. See [references/option-over-sentinels.md](references/option-over-sentinels.md).
18. **One entity, one struct — not parallel collections.** Multiple maps or vectors sharing keys depend on discipline, not types. Group related data into a struct and store one collection of that entity. See [references/struct-collections.md](references/struct-collections.md).
19. **Transform over mutate.** For configuration and construction, prefer consuming `self` chains over `&mut self` setters. Reserve `&mut self` for live objects being operated on. See [references/transform-over-mutate.md](references/transform-over-mutate.md).
20. **Modules are namespaces, not `impl` blocks.** A unit struct with only associated functions is a Java class in disguise. Use modules for free functions; use traits when method syntax matters. See [references/impl-namespace.md](references/impl-namespace.md).
21. **Right-size pattern matching.** `matches!()` for boolean checks. `if let` for one variant. `let ... else` for early return. `match` for real alternatives. Exhaustive `match` when adding a variant should break the build. See [references/pattern-matching-tools.md](references/pattern-matching-tools.md).
22. **Public fields for passive data; private fields with Rust-named accessors otherwise.** Make fields `pub` only when every combination of field values is valid, callers may freely construct and mutate the struct, and the layout is the contract—never wrap passive data in forwarding `get_x()`/`set_x()` pairs. Keep fields private for single- or cross-field invariants, read-only computed outputs, or hidden storage representation, and expose read accessors as `name()`, not `get_name()`. See [references/getter-setter.md](references/getter-setter.md).
23. **Visibility is a design tool, not cleanup.** `pub` is a semver promise. Default to private or `pub(crate)`, group modules by domain, and curate the public facade with `pub use`. See [references/visibility-and-modules.md](references/visibility-and-modules.md).
24. **Crate boundaries must earn their names.** Stay single-crate until you can name the boundary. Cargo features are additive public capability, not an internal architecture switch. See [project-structure.md](project-structure.md).
25. **Measure before optimizing.** Profile and benchmark `--release` builds, and keep invariants in place until profiling shows they cost something. See [performance.md](performance.md).

## Topic guides

Load the guide for the area you're working in:

- [ownership.md](ownership.md): borrow checker errors, lifetimes, smart pointers, `Cow`, clone discipline
- [error-handling.md](error-handling.md): `thiserror` vs `anyhow`, structured errors, context, panic boundaries
- [type-design.md](type-design.md): newtypes, typestate, builders, phantom types
- [traits.md](traits.md): dispatch choices, trait design, standard traits
- [async.md](async.md), [atomics.md](atomics.md), [unsafe.md](unsafe.md): concurrency, memory ordering, soundness, Miri, `Send`/`Sync`
- [macros.md](macros.md): `macro_rules!`, proc macros, testing macros
- [testing.md](testing.md): property tests, snapshot tests, fuzzing
- [performance.md](performance.md): profiling, benchmarking, allocation
- [serde.md](serde.md), [interop.md](interop.md): wire formats, DTOs, FFI, PyO3, wasm, napi
- [project-structure.md](project-structure.md): workspaces, features, public API surface
