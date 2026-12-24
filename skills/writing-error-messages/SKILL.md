---
name: writing-error-messages
description: Error message copy for UI failures, form validation, auth/recovery flows, empty states, and CLI/API errors humans read. Use when writing, auditing, or rewriting user-facing error copy.
---

# Writing Error Messages

Write error copy that is **specific, actionable, non-blaming, accessible, and safe**. Pair with `writing-for-humans` for general prose clarity.

## Priority rules (conflict resolution)

When constraints pull in opposite directions, apply this order:

1. **Security beats specificity** (prevent **account enumeration** and information leaks).
2. **Accessibility and recovery beat brand voice.**
3. **Known facts beat invented causes.**
4. **High-stakes contexts beat humor and warmth.**
5. **Field-level validation can be shorter than product-failure copy.**
6. **Developer/CLI errors can include technical detail when the reader can act on it.**

## Workflow & message shape

1. Identify **audience**, **failed action** (and what was *not* affected), **cause** (known, unknown, user-fixable, service-side, or security-sensitive), and **recovery path**.
2. Assemble only the pieces the situation needs:

```text
[Title: what failed]
[Reassurance if useful]. [Known, safe cause]. [Specific next action]. [Backup path / request ID if it persists].
```

Keep UI body copy to **1–2 sentences**; put verbose diagnostic details in expandable disclosures, logs, or support context. State facts plainly in active, non-blaming language ("Store name is required", "We couldn't connect to Dropbox — try reconnecting your account").

## Security & account-enumeration gate

Use generic copy whenever specifics would expose account existence, lock state, permissions, private records, or internal infrastructure:

- **Login:** `"Invalid email or password."`
- **Password recovery:** `"If an account exists for that email address, we'll send password reset instructions."`
- **Account lock / access edge cases:** `"We couldn't sign you in. Follow the recovery steps or contact support."`

Always pair generic security copy with a safe next path (recovery flow, support link, or request ID).

## Disclosed branches

- Load [references/domain-patterns.md](references/domain-patterns.md) when writing **form validation**, **UI placement/accessibility/empty states**, **CLI or developer API errors**, or pushing back on a request for a **"generic error"**.
- Load [references/rewrite-examples.md](references/rewrite-examples.md) when auditing or rewriting a batch of existing messages across UI, validation, empty states, auth, and CLI.

## Completion check

Before shipping, verify every message satisfies:

1. **Account-enumeration / security check:** leaks zero private state, account existence, or internal stack traces.
2. **What happened + impact:** names the failed action and reassures on unsaved/unchanged/payment state when stakes matter.
3. **Actionable recovery:** gives a concrete next step (and support/request-ID fallback for non-trivial failures).
4. **Plain & non-blaming:** matches field labels, avoids internal jargon for end users, and uses zero cutesy tone.
