# Public Fields Over Trivial Getters

## The Smell

Mechanically wrapping every field in `get_x()` and `set_x()` methods, mirroring Java's encapsulation conventions.

```rust
// WRONG — Java-brain
pub struct Point {
    x: f64,
    y: f64,
}

impl Point {
    pub fn get_x(&self) -> f64 { self.x }
    pub fn set_x(&mut self, x: f64) { self.x = x; }
    pub fn get_y(&self) -> f64 { self.y }
    pub fn set_y(&mut self, y: f64) { self.y = y; }
}
```

This adds ceremony with zero value. The getters and setters don't enforce any invariants — they're just indirection.

## The Idiomatic Alternative

### Passive data → make fields public

When a struct is a passive data record—any combination of field values is valid, callers should freely construct, destructure, and mutate it, and the field types are the contract—make the fields `pub`:

```rust
pub struct Point {
    pub x: f64,
    pub y: f64,
}
// Usage: point.x = 3.0;
// Also enables disjoint field borrows, destructuring, and struct literals in tests.
```

The same applies to records whose fields are already validated newtypes (such as `UserId` and `EmailAddress`) with no cross-field invariants between them. Rust doesn't have the "everything must be encapsulated" culture of Java: `pub` fields are a deliberate, supported choice for passive data.

### Single-field or cross-field invariants → private fields + focused API

```rust
pub struct Temperature {
    kelvin: f64, // private — must be non-negative
}

impl Temperature {
    pub fn new(kelvin: f64) -> Result<Self, InvalidTemperature> {
        if kelvin < 0.0 { return Err(InvalidTemperature); }
        Ok(Self { kelvin })
    }

    pub fn kelvin(&self) -> f64 { self.kelvin }
    pub fn as_celsius(&self) -> f64 { self.kelvin - 273.15 }
    pub fn as_fahrenheit(&self) -> f64 { self.kelvin * 9.0 / 5.0 - 459.67 }
}
```

Watch out for **cross-field invariants** and **soundness constraints**—not just per-field validity. Every individual field below is valid for any value of its type, yet mutating one field breaks the struct:

```rust
pub struct DiffSummary {
    added: u64,
    removed: u64,
    net: i64, // invariant: net == added as i64 - removed as i64
}
```

Types with lookup indexes, derived totals, or field drop-order requirements (such as holding a dynamic library handle beside values borrowed from it) must also keep fields private.

### Read-only computed outputs and provenance → private fields + read accessors

Rust has no `pub(readonly)` fields. If a function computes a report, snapshot, or proof-carrying result and returns it, `pub` fields let any caller holding `&mut` corrupt the result—or forge an instance that was never produced by the computation.

Private fields with `&self` accessors are **not** trivial Java getters when they enforce read-only semantics and construction provenance.

### Hidden storage representation → private fields + borrowed accessors

Even in application code, private fields let you change internal storage (`Arc<Path>`, `Box<str>`, `SmallVec`) without breaking callers, because accessors expose borrowed views (`&Path`, `&str`, `&[T]`).

### Accessors return borrowed data — let callers clone

When you do have accessors, return references rather than owned values. Callers who need ownership can clone explicitly.

```rust
// WRONG — allocates on every access
impl User {
    pub fn name(&self) -> String { self.name.clone() }
    pub fn roles(&self) -> Vec<Role> { self.roles.clone() }
}

// RIGHT — zero-cost access; caller decides if they need to clone
impl User {
    pub fn name(&self) -> &str { &self.name }
    pub fn roles(&self) -> &[Role] { &self.roles }
}
```

Return `&str` not `&String`, `&[T]` not `&Vec<T>`, `&Path` not `&PathBuf`. Accept the most general borrowed form. See [borrow-by-default.md](borrow-by-default.md) for the full rationale and table.

### Rust naming conventions

```rust
impl Foo {
    fn name(&self) -> &str { &self.name }          // getter: bare field name, NOT get_name()
    fn set_name(&mut self, name: String) { ... }    // setter only if there are invariants
    fn into_inner(self) -> Inner { self.inner }     // consuming accessor
    fn as_bytes(&self) -> &[u8] { ... }             // conversion view
}
```

The `get_` prefix is reserved for lookup or fallible methods that take parameters or can fail (like `HashMap::get`, which takes a key and returns `Option`), not plain `&self` field reads.

## The Decision

Default to private fields. Make fields `pub` only when **all four** answers are **Yes**:

1. **Per-field validity:** Is every value of each field's type valid on its own?
2. **Cross-field validity:** Is every *combination* of field values valid together (no derived fields, cross-field invariants, internal indexes, or drop-order/soundness constraints)?
3. **Free construction and mutation:** Should callers be allowed to construct the struct directly and mutate its fields through `&mut` (not a read-only computed output or proof-carrying type)?
4. **Representation is the contract:** Are the concrete field types part of the contract rather than internal storage you may refactor?

- **All yes (passive data)** → `pub` fields; never wrap them in forwarding `get_x()`/`set_x()` pairs.
- **Any no** → private fields, intentional constructors, and Rust-named read accessors (`x()`, not `get_x()`).

## When Accessors Are Appropriate

- **Invariants (single-field or cross-field), read-only computed outputs, or hidden storage representation.**
- **Trait implementations.** If a trait requires accessor methods.
- **Future-proofing library APIs.** Published crate where adding validation or fields later must preserve semver (Rust API Guidelines `C-STRUCT-PRIVATE`).
- **Computed values.** `area()` on a `Rectangle` isn't a getter — it's a derived value.

## Common Source Languages

- **Java** — getters/setters are required by convention and many frameworks
- **C#** — properties make this less verbose but the pattern persists
- **Kotlin** — data classes reduce this, but Java habits carry over
