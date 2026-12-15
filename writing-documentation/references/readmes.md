# Writing a README

A `README.md` is strictly **human-facing orientation**: aggressively trimmed, direct, and verified against the codebase. Keep agent-only conventions, build gotchas, and doc pointers in `AGENTS.md` / `CLAUDE.md`, never in `README.md`.

## Principles

- **Cognitive funneling:** Move broad → specific (what it is → why / how it differs from alternatives → minimal runnable usage → install & prerequisites → deeper links). Someone already familiar with the project should be able to refresh their memory above the fold without scrolling.
- **Optimize for short-circuiting, not selling:** Help evaluators decide fast whether the project fits or to bail. Surface caveats, limitations, non-permissive licenses, and slowed/archived **Project Status** near the top.
- **Keep readers out of the source code:** Document enough of the public interface, runnable examples, and non-obvious prerequisites (OS, runtime versions, external services) that a reader can use the project without reading its internals.
- **Show real usage early:** Include the smallest runnable example inline; for CLIs, show the command and its output (plus before/after when it edits files). Link to longer examples or `docs/` rather than bloating `README.md`.
- **Self-contained, low-noise Markdown:** Link unfamiliar terms and prior art instead of explaining them inline; keep badges minimal and never lock critical information inside external images that can break offline.

## Workflow

1. **Inspect the repo first.** Read existing `README.md` (if any), manifests (`package.json`, `Cargo.toml`, `pyproject.toml`, etc.), entry points, and directory layout to infer both the task (`create`, `add`, `update`, or `review`) and the project type below.
2. **Ask only for what the repo cannot answer** (e.g., audience if ambiguous, unreleased intent, or constraints not visible in code). Do not assume OSS defaults for personal, internal, or config repos.
3. **Draft or edit from the matching template** below. Pair with `writing-for-humans` for prose clarity and cutting AI tells.
4. **Verify against live repo state (completion check).** Done only when every install command, CLI flag, file path, env var, link, and runnable example in `README.md` has been checked against the actual repository — and zero agent-only instructions or exposition dumps remain.

## Project Types & Templates

Every README opens with **Name**, **1–2 sentence Description (what + why)**, and **Usage / quickest path to working**. Load the matching template for type-specific structure:

| Type | Audience | Emphasis | Template |
| --- | --- | --- | --- |
| **Open Source** | External users & contributors | Install, Usage, Contributing, License | [templates/oss.md](../templates/oss.md) |
| **Personal** | Future you, readers | What it does, Tech stack, Notes | [templates/personal.md](../templates/personal.md) |
| **Internal** | Teammates, new hires | Setup, Architecture overview, Runbooks | [templates/internal.md](../templates/internal.md) |
| **Config** | Future you | What's here, Why, How to extend, Gotchas | [templates/xdg-config.md](../templates/xdg-config.md) |

## Disclosed References

- Load [section-checklist.md](section-checklist.md) when auditing which optional sections belong in an existing README.
- Load [standard-readme-spec.md](standard-readme-spec.md) (plus [minimal](standard-readme-example-minimal.md) / [maximal](standard-readme-example-maximal.md) examples) only when Standard README specification compliance is explicitly requested.
