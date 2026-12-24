# Ingest a source

Saves a source verbatim in `raw/`, writes its page in `sources/`, and files what matters into the wiki's pages. A source is anything the owner brings in: a chat, an article or series, scans, screenshots, research notes, a transcript, or the owner's own remarks in an agent conversation.

## Steps

1. **Read before writing.** Read the whole source, then `wiki/README.md`, the `README.md` of every area the source touches, and `wiki/open-questions.md`. Done when you can list every existing page the source bears on.

2. **Check in with the owner.** Tell them the main takeaways and every contradiction with existing pages. Stop and wait for the owner's answer before writing if the source contradicts an existing owner decision, leaves unclear whether to create a new page or area, or leaves emphasis ambiguous; proceed directly only when none of those apply. Done when the owner has the takeaways and every ambiguity or contradiction has an answer.

3. **Save the raw source.** Name it `wiki/raw/YYYY-MM-DD-<slug>.md`, dated by when the source was made, not when it was ingested. Save the text verbatim. Download referenced images into `wiki/raw/assets/YYYY-MM-DD-<slug>-<name>.<ext>` and rewrite their links to the local copies. Three cases differ:
   - **Non-text source** (image, recording): put the file in `raw/assets/` and write a short `.md` in `raw/` that links it, with a transcript or plain description.
   - **Too large for git** (over ~100 MB, such as scan archives): leave the original where the owner keeps it. Write a stub `.md` in `raw/` saying what it is, its size or page count, and where it lives, with one `##` heading per volume or part so pages can cite sections by anchor, e.g. `([Author, v2 p14](../raw/2026-01-05-scans.md#v2))`. Put a few sampled pages (~800 px on the long edge) in `raw/assets/`.
   - **Owner's remarks** from an agent conversation, when worth citing: a short dated note with a title, where it was said (a thread link if there is one), and the owner's words verbatim under a `## <Owner>` heading.

   Done when every claim you'll file can cite a raw file, or a heading in it.

4. **Write the source page** at `wiki/sources/YYYY-MM-DD-<slug>.md` from [`templates/sources/source-page.md`](../templates/sources/source-page.md), dated like its raw file (the earliest, if it covers several). Group related raw files (an article series, screenshots plus research notes) under one source page. Done when the page links every raw file it covers, every wiki page it fed, and says what the owner decided, or "Nothing yet."

5. **File it into the pages.** Update every touched page, or create a page in the best-fitting area (top level when none fits) and link it from any other area's README it spans. Follow the attribution, citation, and section rules in `SKILL.md` (with any overrides in `wiki/AGENTS.md`). Done when every takeaway on the source page lands on a page that cites it.

6. **Update the indexes.** In each touched area's `README.md` (and `wiki/README.md` for top-level pages), add a one-line entry for every new page and rewrite any entry whose page changed scope. In `wiki/open-questions.md`, delete questions the source settles and mirror new `Tensions`, `Open` items, and un-adopted placeholder names, each linked to its page section. Update any whole-project page the source changes. Done when `python3 <skill>/scripts/lint.py wiki` prints `clean`.

7. **Commit** as one commit: subject `wiki: ingest <source title>`, body stating what the source added, what the owner decided, and which pages changed.
