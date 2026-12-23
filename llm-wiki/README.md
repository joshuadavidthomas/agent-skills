# llm-wiki

An agent skill for keeping a project wiki that agents write and one person, the owner, reads. Sources go into `raw/` verbatim, each gets a summary page in `sources/`, and what matters is filed into topic pages that keep the owner's decisions apart from proposals, agent brainstorms, and external references.

## When to use

- **Set up** a wiki in a project: minimal `wiki/AGENTS.md` config, indexes, and a pointer from the root `AGENTS.md` so as-built pages get updated with code changes.
- **Ingest** a source: a chat, articles, scans, screenshots, research notes, or the owner's own remarks.
- **Answer** a question from the wiki with citations, and file a worthwhile answer back as a page.
- **Lint and compact**: broken links, stale indexes, as-built drift, untracked contradictions, proposals stated as decisions, overlapping pages.

It's one skill with four branches rather than one skill per operation. All four are asked for with the same word, *wiki*, so one description triggers them, and the agent reads only the steps for the branch it's on. The general wiki rules live once in `SKILL.md` so they don't go stale across projects; each project's `wiki/AGENTS.md` holds only project-specific settings (owner, commit mode, as-built/plan pages, overrides) and a pointer to load this skill.

## Structure

- `SKILL.md`: workflow router, wiki layout, and the general editing rules.
- `references/setup.md`, `references/ingest.md`, `references/query.md`, `references/maintain.md`: the steps for each branch, each with a completion criterion.
- `templates/`: starting files laid out as the wiki is: `AGENTS.md` (project config and skill pointer), `README.md`, `open-questions.md`, and `sources/` with its `README.md` and the source-page template.
- `scripts/lint.py`: the mechanical lint. It reports broken relative links and `#anchors`, raw files no source page links to, and pages missing from their folder's README. No dependencies; `python3 scripts/lint.py wiki`.

## Sources

- Andrej Karpathy's [LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) idea file: immutable raw sources, agent-maintained pages, a schema file, and the ingest, query and lint operations.
- Ryan Dahl's [fork of that gist](https://gist.github.com/ry/c56dfa7b1b90eeff2d8d0127e45ae3bb), which the Saltwind wiki follows: `raw/` inside the wiki directory, the wiki in a git repository with the commit history as its log instead of `log.md`, `README.md` indexes instead of `index.md`, relative Markdown links instead of wikilinks, topic pages that start flat and move into subdirectories as clusters form, and a compact operation that the agent suggests when it sees the mess.
- The wiki in [joshuadavidthomas/saltwind](https://github.com/joshuadavidthomas/saltwind/tree/main/wiki) and its `ingesting-wiki-sources` and `maintaining-wiki` skills, which this skill generalizes. On top of Dahl's fork, that wiki added per-source pages in `sources/`, the split between as-built pages and exploration, per-area README indexes, `open-questions.md`, and keeping the owner's decisions apart from brainstorms.
- Written in the style of Matt Pocock's [writing-for-agents](https://github.com/mattpocock/skills/tree/main/skills/productivity/writing-for-agents) skill.

## Scope

The skill covers the wiki's structure, rules, and operations. It doesn't decide what a project's areas or as-built pages are; setup settles those with the owner. A quick lookup needs no skill, since the root `AGENTS.md` pointer sends agents to the wiki; the answer branch is for answers worth citing or filing back.
