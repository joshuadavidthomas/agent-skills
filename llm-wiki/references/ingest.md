# Ingest a source

Saves a source verbatim in `raw/`, writes its page in `sources/`, and files what matters into the wiki's pages. A source is anything the owner brings in: a chat, an article or series, scans, screenshots, research notes, a transcript, or the owner's own remarks in an agent conversation.

## Steps

1. **Read before writing.** Read the whole source, then `wiki/README.md`, the `README.md` of every area the source touches, and `wiki/open-questions.md`. Done when you can list every existing page the source bears on.

2. **Check in with the owner.** Tell them the main takeaways and every contradiction with existing pages. Stop and wait for the owner's answer before writing if the source contradicts an existing owner decision, leaves unclear whether to create a new page or area, or leaves emphasis ambiguous; proceed directly only when none of those apply. Done when the owner has the takeaways and every ambiguity or contradiction has an answer.

3. **Save the raw source.** Name it `wiki/raw/YYYY-MM-DD-<slug>.md`, dated by when the source was made, not when it was ingested. Save the text verbatim. Download every image it references into `wiki/raw/assets/YYYY-MM-DD-<slug>-<name>.<ext>` and rewrite the links to the local copies; that's the only edit raw files ever get. Three cases differ:
   - **Non-text source** (image, recording): put the file in `raw/assets/` and write a short `.md` in `raw/` that links it, with a transcript or plain description.
   - **Too large for git** (over ~100 MB, such as scan archives): leave the original where the owner keeps it. Write a stub `.md` in `raw/` saying what it is, its size or page count and where it lives, with one `##` heading per volume or part so pages can cite sections. Put a few sampled pages, ~800 px on the long edge, in `raw/assets/`.
   - **Owner's remarks** from an agent conversation, when worth citing: a short dated note with a title, where it was said (a thread link if there is one), and the owner's words verbatim under a `## <Owner>` heading.

   Done when every claim you'll file can cite a raw file, or a heading in it.

4. **Write the source page** at `wiki/sources/YYYY-MM-DD-<slug>.md` from [`templates/sources/source-page.md`](../templates/sources/source-page.md), dated like its raw file (the earliest, if it covers several). Group related raw files (an article series, screenshots plus research notes) under one source page. Done when the page links every raw file it covers, every wiki page it fed, and says what the owner decided, or "Nothing yet."

5. **File it into the pages.** Update every touched page in every area, or create a page in the best-fitting area (the top level when none fits) and link it from any other area's README it spans. Within each page, put the owner's decisions, proposals and references in their own sections or under plain attribution, as `wiki/AGENTS.md` describes; pushback goes beside the idea it answers. Done when every takeaway on the source page lands on a page that cites it.

6. **Update the indexes.** In each touched area's `README.md`, add a one-line entry for every new page and rewrite the entry of any page that changed what it covers. In `open-questions.md`, delete the questions the source settles and add its new tensions, each linking the page sections they touch. Update any whole-project page that the source changes. Done when `python3 <skill>/scripts/lint.py wiki` prints `clean`.

7. **Commit** everything as one commit (if the owner commits by hand, give them the message): subject `wiki: ingest <source title>`, with a body saying what the source added, what the owner decided, and which pages changed. The commit message is the log entry for the ingest, so it rides in the same commit as the change; the source page records what the source holds.

## Links

Keep links relative. From a page in an area folder, raw files are `../raw/…` and source pages `../sources/…`; from a top-level page, `raw/…` and `sources/…`. Cite a section of a large raw file by its heading anchor: `([Author, v2 p14](../raw/2026-01-05-scans.md#v2))`.
