# Set up a wiki

Creates `wiki/` (or the directory the owner names) inside the project's git repository, with its conventions, indexes and empty `raw/` and `sources/`, and points the project's root agent file at it.

## Steps

1. **Settle the facts the templates need.** Read the project's root `README.md` and `AGENTS.md`/`CLAUDE.md`, then fill these from what you find and ask the owner only for what's missing:
   - **Project and owner:** the project's name (`<Project>`), the noun that pages use for it (`<the project>`: "the app", "the game"), and the owner, the person whose decisions the wiki records, by the name pages will use (`<Owner>`: "Ana decided…").
   - **As-built pages:** existing docs that describe the code as it stands (a design doc, an architecture doc), and the plan page (a roadmap or `TODO`). Move existing ones into the wiki with `git mv`, so history follows them: into the area they belong to, or the top level for the plan and anything spanning the project. If there are none, delete the as-built sentences from the `AGENTS.md` and `README.md` templates; pages join the list once they track code.
   - **Areas:** `raw/` and `sources/` always get their own folders, but topic pages start at the top level. Create an area folder at setup only for a subject that already has two or more pages' worth of material.
   - **Where the owner reads it:** GitHub, an editor, Obsidian. The `AGENTS.md` template allows GitHub-flavored Markdown; name the renderer's extensions there if it supports more.

   Done when every `<placeholder>` in the templates has a value, or you know which sentence to delete.

2. **Write the skeleton** from [`templates/`](../templates/), which mirrors the wiki's layout:
   - `AGENTS.md`, `README.md` and `sources/README.md` to the same paths under `wiki/`
   - `open-questions.md` to `wiki/open-questions.md`, keeping only the intro until there are questions
   - `wiki/raw/assets/.gitkeep`
   - one `README.md` per area: a heading, one line on what the area covers, and its page list

   Leave `templates/sources/source-page.md` behind; ingest uses it.

   Rewrite every inbound link to any doc you moved. Done when `grep -rnE '<[A-Za-z][^>]*>' wiki/AGENTS.md wiki/README.md wiki/sources/README.md wiki/open-questions.md` finds no unfilled `<placeholder>` (ignoring any intentional URLs/HTML) and `python3 <skill>/scripts/lint.py wiki` prints `clean`.

3. **Point the root agent file at the wiki.** The wiki's own `AGENTS.md` loads only when an agent works inside `wiki/`, but the rule that as-built pages change with the code must fire during ordinary code changes. Add lines like these to the root `AGENTS.md` (or `CLAUDE.md`), replacing these example paths with the real pages:

   ```markdown
   - **Design and architecture:** read [wiki/design/system.md](wiki/design/system.md) and [wiki/tech/architecture.md](wiki/tech/architecture.md) before adding a system or changing how one works. Update them in the same commit when the change alters what they describe.
   - **What to build next:** read [wiki/roadmap.md](wiki/roadmap.md) when picking up planned work. Tick items off there when they ship.
   - **Project wiki:** [wiki/](wiki/README.md), an LLM-maintained wiki with its own rules in [wiki/AGENTS.md](wiki/AGENTS.md). Read them before ingesting a source, answering a question about the project's intent, or filing an idea.
   ```

   Done when every as-built page and the plan page are named in a root line that says when to read it and when to update it, and the wiki line is there even if there are none yet.

4. **Commit** the setup as one commit (if the owner commits by hand, give them the message): subject `wiki: set up the project wiki`, with a body listing the areas, the as-built pages and any docs moved in. If the owner handed you a first source, ingest it next, in its own commit.
