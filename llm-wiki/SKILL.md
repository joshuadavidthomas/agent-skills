---
name: llm-wiki
description: "LLM-maintained project wiki in git (wiki/). Use to set up or edit a wiki, ingest sources or owner decisions, answer with citations and file back, or lint and compact pages."
---

# LLM wiki

A project wiki in git (`wiki/` by default) that agents maintain and one **owner** reads. This skill holds the wiki's rules and operations; the project's `wiki/AGENTS.md` holds project-specific settings and overrides. `<skill>` below is this skill's directory.

## Workflow

1. Read `wiki/AGENTS.md` and `wiki/README.md` if they exist (`wiki/AGENTS.md` overrides anything below).
2. Follow one branch to its completion criterion:
   - **Set up** (no `wiki/AGENTS.md` yet): [references/setup.md](references/setup.md), then run any branch the owner asked for.
   - **Ingest** a source or owner decision/remarks: [references/ingest.md](references/ingest.md).
   - **Answer** with citations and file back (quick lookups need no skill): [references/query.md](references/query.md).
   - **Lint** or **compact** pages: [references/maintain.md](references/maintain.md).
   - **Direct edit** (small change outside the branches above): apply the rules below, lint, and commit.
3. Finish every wiki edit with `python3 <skill>/scripts/lint.py wiki` printing `clean`. Whenever you spot overlapping pages, stale claims, or an overlong index, suggest a compact pass to the owner.

## Layout

| Path | Holds |
|---|---|
| `wiki/AGENTS.md` | Project config: owner, commit mode, as-built/plan pages, renderer or heading overrides |
| `wiki/README.md` | Orientation and index of top-level pages and areas |
| `wiki/<area>/` | Folder for a subject with multiple pages; topic pages start at the top level until a cluster forms. Its `README.md` owns each page's one-line summary |
| `wiki/raw/` | Verbatim sources (`YYYY-MM-DD-<slug>.md`) and local images (`raw/assets/`) |
| `wiki/sources/` | One summary page per ingested source (`YYYY-MM-DD-<slug>.md`); `sources/README.md` explains the folder without listing files |
| `wiki/open-questions.md` | Cross-wiki index of unanswered questions, contradictions, and un-adopted placeholder names |

## Rules

**Page kinds**
- **As-built and plan pages** (listed in `wiki/AGENTS.md` and root `AGENTS.md`) track live code and upcoming work. Update them in the same commit as the code change, with no source citations. When creating a new one, add it to both `wiki/AGENTS.md` and root `AGENTS.md`.
- **Everything else** holds exploration, ideas, and references. When a page touches built code, summarize current behavior under `## In <Project> today` (or the heading named in `wiki/AGENTS.md`) and link to the as-built page instead of duplicating implementation detail.

**Decisions and attribution**
- Keep owner decisions separate from un-adopted proposals, agent brainstorms, and external references via separate sections or plain attribution (`Proposed`, `In <Title>`). Plain attribution is enough; omit meta-tags and boilerplate disclaimers.
- Cite a source once in the section lead-in when every bullet shares it; cite per bullet only when mixing sources.
- Record owner pushback beside the idea it answers, keeping both.
- Treat brainstormed names as placeholders until the owner adopts them; mark them as placeholders where they first appear and in `wiki/open-questions.md`.

**Pages, links, and raw files**
- One subject per page, organized however the subject wants. Mirror every `## Tensions` (conflicts with other pages or code) and `## Open` (unanswered questions) item in `wiki/open-questions.md`.
- Open pages directly into their subject without repeating their README's one-line summary.
- Write plain, concrete prose for the owner, who already knows the project.
- Use standard GitHub-flavored Markdown (unless `wiki/AGENTS.md` specifies another renderer), Markdown tables for side-by-side images, and relative Markdown links (`[page](page.md)`). When moving or renaming a page, rewrite every inbound link in the same commit.
- `wiki/raw/` is immutable after saving except for links: rewrite image links to local copies in `raw/assets/`, and update relative links into this repo when a target file moves.

**Commits**
- Git history is the wiki's change log. Commit each wiki pass as one `wiki: <summary>` commit whose body states what changed and why. Commit directly or give the owner the commit message per `wiki/AGENTS.md`.
