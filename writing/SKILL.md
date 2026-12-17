---
name: writing
description: Decide who a piece of writing is for, then route to the skill for that reader. Use when creating or editing prose or docs of any kind — summaries, PR descriptions, READMEs, docs/, error messages, AGENTS.md, SKILL.md, prompts, or wiki pages.
---

# Writing

Decide who reads it before you write. The reader sets the standard: writing for the wrong one is how agent instructions end up in a README and human preamble ends up in an `AGENTS.md`.

## Who reads it

| Writing | Reader | Skill |
| --- | --- | --- |
| Summaries, explanations, reports, commit messages, PR descriptions | Humans | `writing-for-humans` |
| `README.md` | Humans | `writing-documentation`, plus `writing-for-humans` |
| Error messages (UI, form, auth, CLI, API) | Humans | `writing-error-messages` |
| `docs/` (tutorials, how-tos, reference, explanation) | Humans and agents | `writing-documentation` |
| `AGENTS.md`, `CLAUDE.md`, `SKILL.md`, prompts, specs | Agents | `writing-for-agents` |
| `wiki/` (LLM-maintained project wiki) | Agents maintain, owner reads | `llm-wiki` |

If the skill for a row isn't installed, follow the rules below and write for that row's reader.

## Rules for any reader

1. **Keep each reader's material in its own place.** Agent-only material (conventions, build gotchas, tool instructions, maintenance notes) goes in `AGENTS.md` or `wiki/`. `README.md` and `docs/` hold what a person needs.
2. **Write for a reader who only sees the page.** Neither a person nor a fresh agent saw your session. Define terms you coined, restate reasoning they didn't see, and say what "this" and "the fix" refer to.
3. **Give each document one job.** Decide whether the reader came to act or to understand, and link to the other instead of blending them.
4. **Check what you state against the repo.** Commands, paths, flags, and names must match the code as it is now.
