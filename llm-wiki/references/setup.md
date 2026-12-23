# Set up a wiki

Creates `wiki/` (or the directory the owner names) inside the project's git repository, with its config, indexes, and empty `raw/` and `sources/`, and points the root agent file at it.

## Steps

1. **Settle the facts the templates need.** Read the project's root `README.md` and `AGENTS.md`/`CLAUDE.md`, fill what you find, and ask the owner only for what's missing:
   - **Project and owner:** `<Project>` and `<Owner>` (the name pages use for decisions, e.g., "Ana decided…").
   - **Commit mode:** whether agents commit directly or give the owner the commit message.
   - **As-built and plan pages:** existing docs describing live code (design, architecture) and the plan page (roadmap or `TODO`). Move existing ones into the wiki with `git mv` so history follows them: into their area, or the top level for the plan and whole-project docs. If none exist yet, set `none yet` in `wiki/AGENTS.md` and drop the matching sentence from `wiki/README.md`.
   - **Areas:** `raw/` and `sources/` always get folders; topic pages start at the top level. Create an area folder at setup only for a subject that already has two or more pages' worth of material. If there are none yet, omit `## Areas` from `wiki/README.md`.
   - **Renderer and project overrides:** if the owner reads in standard GitHub-flavored Markdown (GitHub, editor), delete the `Renderer:` line from `wiki/AGENTS.md`; otherwise name the renderer and allowed extensions (e.g., Obsidian). Add extra bullets to `wiki/AGENTS.md` only for genuine project-specific boundaries or overrides (e.g., how `wiki/` relates to `docs/`, or a custom `In … today` heading if `<Project>` reads awkwardly).

   Done when every `<placeholder>` in the templates has a value, or you know which line to delete.

2. **Write the skeleton** from [`templates/`](../templates/):
   - `AGENTS.md`, `README.md`, and `sources/README.md` to the same paths under `wiki/`
   - `open-questions.md` to `wiki/open-questions.md`, keeping only the intro until there are questions
   - `wiki/raw/assets/.gitkeep`
   - one `README.md` per area: a heading, one line on what the area covers, and its page list

   Leave `templates/sources/source-page.md` behind; ingest uses it.

   Rewrite every inbound link to any doc you moved. Done when `grep -rnE '<[A-Za-z][^>]*>' wiki/AGENTS.md wiki/README.md wiki/sources/README.md wiki/open-questions.md` finds no unfilled `<placeholder>` (ignoring any intentional URLs/HTML) and `python3 <skill>/scripts/lint.py wiki` prints `clean`.

3. **Point the root agent file at the wiki.** `wiki/AGENTS.md` loads only when working inside `wiki/`, so the root `AGENTS.md` (or `CLAUDE.md`) must name as-built/plan pages for ordinary code changes and point to the wiki and skill. Add lines like these, replacing the example paths with the real pages:

   ```markdown
   - **Design and architecture:** read [wiki/design/system.md](wiki/design/system.md) and [wiki/tech/architecture.md](wiki/tech/architecture.md) before adding a system or changing how one works. Update them in the same commit when the change alters what they describe.
   - **What to build next:** read [wiki/roadmap.md](wiki/roadmap.md) when picking up planned work. Tick items off there when they ship.
   - **Project wiki:** [wiki/](wiki/README.md) (config in [wiki/AGENTS.md](wiki/AGENTS.md)). Load the `llm-wiki` skill before editing wiki pages, ingesting a source, filing an answer, or linting.
   ```

   Done when every as-built page and the plan page are named with read/update triggers, and the project wiki pointer is present even if there are none yet.

4. **Commit** the setup as one commit: subject `wiki: set up the project wiki`, body listing the areas, as-built/plan pages, and any docs moved in. If the owner handed you a first source, ingest it next in its own commit.
