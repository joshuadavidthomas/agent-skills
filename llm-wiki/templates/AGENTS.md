# <Project> wiki

<Project>'s wiki: <one line on what it covers>. <Owner> reads it on <GitHub, in an editor, …>.

## Two kinds of pages

- **As-built and plan:** <list each as-built page and the plan page, linked> track the live code and what gets built next. Update them in the same commit as the code change; they carry no source citations.
- **Everything else** holds exploration, ideas and references. When a page touches something already built, summarize what exists under **In <the project> today** and link to the as-built page instead of repeating implementation detail.

## Keeping ideas distinct from decisions

- Keep what <Owner> has decided apart from un-adopted proposals, agent brainstorms and external references, with separate sections or plain attribution such as "Proposed" or "In" followed by the reference's title. Plain attribution is enough; omit meta-tags and boilerplate disclaimers.
- Cite a source once in the section lead-in when every bullet shares it; cite per bullet only when mixing sources.
- When <Owner> pushes back on an idea, record the pushback beside the idea, and keep both.
- Names invented in brainstorms are placeholders until <Owner> adopts them; say so where they first appear and in [open questions](open-questions.md).

## Structure and style

- Read [README.md](README.md) first to orient.
- Each area's `README.md` owns the one-line summary of every page in it. Pages open however their subject needs, without repeating that line.
- `sources/` holds one summary page per ingested source; `sources/README.md` describes the folder rather than listing files.
- `raw/` holds immutable source material. The only edit after saving is rewriting image links to local copies in `raw/assets/`. Files too large for git stay external, with a stub `.md` in `raw/` and sampled images (~800 px) in `raw/assets/`.
- One subject per page, organized however the subject wants. Common sections: **In <the project> today**, **Tensions** (conflicts with other pages or the code) and **Open** (unanswered questions); Tensions and Open are mirrored in [open questions](open-questions.md).
- Plain, concrete prose. Write for <Owner>, who knows the project.
- Use only Markdown that renders where <Owner> reads the wiki: standard GitHub-flavored Markdown. Put side-by-side images in a Markdown table.
- Link with relative Markdown links, `[page](page.md)`, so links work on GitHub and in any editor. When you move or rename a page, fix every inbound link in the same change.
- The git log is the wiki's change log: commit each ingest, filed answer or maintenance pass as one `wiki: …` commit whose body says what changed and why. `git log --follow -p` on a page shows its history. Commit mode: <agents commit directly | <Owner> commits by hand — give them the commit message>.

## Operations

Load the `llm-wiki` skill to ingest a source, file an answer back, or lint, merge or compact pages.
