# writing

A small routing skill: decide who a piece of writing is for, then hand off to the skill written for that reader.

## When to use

Any time an agent writes or edits prose or docs. The skill's job is to make the "who reads this?" decision first, so agent-only instructions stay out of READMEs and human-facing docs, and human preamble stays out of `AGENTS.md`.

## Files

- `SKILL.md` — the reader table and four rules that hold for people and agents alike

## Where it routes

| Writing | Reader | Skill |
| --- | --- | --- |
| Summaries, explanations, reports, PRs | Humans | [`writing-for-humans`](../writing-for-humans/) |
| `README.md` | Humans | [`writing-documentation`](../writing-documentation/) |
| Error messages | Humans | [`writing-error-messages`](../writing-error-messages/) |
| `docs/` | Humans and agents | [`writing-documentation`](../writing-documentation/) |
| `AGENTS.md`, `SKILL.md`, prompts | Agents | Matt Pocock's [`writing-for-agents`](https://github.com/mattpocock/skills/tree/main/skills/productivity/writing-for-agents) |
| `wiki/` | Agents maintain, owner reads | [`llm-wiki`](../llm-wiki/) |

Each of those skills also works on its own, so an `AGENTS.md` or another skill can point straight at one.
