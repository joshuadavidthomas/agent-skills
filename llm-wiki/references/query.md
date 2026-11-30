# Answer from the wiki

Answers a question from the wiki's pages, and files an answer worth keeping back into the wiki so it doesn't vanish into chat history.

## Steps

1. **Find the pages.** Read `wiki/README.md`, then the `README.md` of each area the question touches, then the pages themselves, following links into `sources/` and `raw/` where a claim needs its source. Done when you've read every page whose index line bears on the question.

2. **Answer with citations.** Link the page, or the heading in a raw file, behind each claim. Say which parts are the owner's decisions, which are proposals or references, and which the wiki doesn't cover. Done when every claim cites a page or raw file, or is marked as outside the wiki; offer to add a gap worth closing to `open-questions.md`.

3. **Offer to file it.** When the answer is worth keeping (a comparison, an analysis, a connection between pages), offer to file it. On a yes, write it as a page in the best-fitting area or as a section of an existing page, under plain attribution ("An agent's comparison, not adopted") rather than as the owner's decision. If the owner decides something in reply to the answer, save their words as a raw note and ingest it ([ingest.md](ingest.md)). Done when the filed answer has its index line, any question it raised is in `open-questions.md`, and `python3 <skill>/scripts/lint.py wiki` prints `clean`.

4. **Commit** a filed answer as one commit: subject `wiki: file <what>`, with a body naming the question and the pages it touched. If the owner commits by hand, give them the message.
