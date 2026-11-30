---
name: llm-wiki
description: "Project wiki that agents maintain: verbatim sources in raw/, one page per source in sources/, and topic pages that keep the owner's decisions apart from proposals. Use to set up a wiki in a project, ingest a source into it, answer from it, or lint and compact it."
---

# LLM wiki

A wiki in the project repository (`wiki/` by default) that agents write and the **owner** reads. The owner is the person whose decisions the wiki records. Its rules live in the project's `wiki/AGENTS.md`; this skill holds the operations that apply them.

| Path | Holds |
|---|---|
| `wiki/AGENTS.md` | The project's wiki conventions: who the owner is, which pages are as-built, house style |
| `wiki/README.md` | Orientation, and the index of whole-project pages (top-level pages that span every subject) and areas |
| `wiki/<area>/` | An area: a folder of pages on one subject (design, tech, research). Topic pages start at the top level, and a cluster on one subject becomes an area; `raw/` and `sources/` are folders from the start. Its `README.md` owns each page's one-line summary |
| `wiki/raw/` | Sources saved verbatim, named `YYYY-MM-DD-slug.md`; images in `raw/assets/` |
| `wiki/sources/` | One page per ingested source: what it holds, what it fed, what the owner decided |
| `wiki/open-questions.md` | Every unanswered question and contradiction, grouped by area, linked to the pages they touch |

Pages come in two kinds. **As-built** pages describe the code as it stands, and the **plan** page (a roadmap) says what to build next; both change in the same commit as the code. **Everything else** holds exploration and references, with the owner's decisions kept apart from proposals and agent brainstorms, and the owner's pushback recorded beside the idea it answers. The wiki lives in git, and the git log is its change log: each change is one commit, and the commit message is the log entry.

`<skill>` below means this skill's directory; [`templates/`](templates/) holds the starting files setup copies.

## Pick the branch

1. Read `wiki/AGENTS.md` and `wiki/README.md` if they exist. They override anything general in this skill.
2. Follow one branch to its last step:
   - **Set up**, when `wiki/AGENTS.md` doesn't exist: [references/setup.md](references/setup.md). Then take the branch the owner asked for, if any.
   - **Ingest** a new source: [references/ingest.md](references/ingest.md).
   - **Answer** a question from the wiki, and file the answer back: [references/query.md](references/query.md).
   - **Lint**, audit, merge or compact pages: [references/maintain.md](references/maintain.md).

Every branch that edits the wiki finishes with `python3 <skill>/scripts/lint.py wiki` printing `clean`. Whatever the branch, when you notice pages overlapping, a page gone stale or an index too long to scan, suggest a compact pass to the owner: they often aren't looking at the wiki, so the agent sees the mess first.
