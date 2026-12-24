# Lint and compact

Lint finds drift and fixes the mechanical part. Compact reshapes pages when the structure has stopped fitting the material. Run lint first; compact only when the owner asked for it or lint turns up pages that overlap.

## Lint

1. **Run the script:** `python3 <skill>/scripts/lint.py wiki`. It reports broken links and anchors, raw files no source page links to, and pages missing from their folder's README. Fix each finding; for an unlinked raw file, link it from its source page, or ingest it if it never was. Done when it prints `clean`.

2. **Read for the drift a script can't see,** across every page outside `raw/`:
   - **Stale index lines:** an area or root README one-liner that no longer describes its page.
   - **As-built drift:** an as-built page, or a page's `In … today` section summarizing what's built, that disagrees with the code. Check each claim against the code it names.
   - **Untracked questions and contradictions:** `Tensions`, `Open` items, or un-adopted placeholder names missing from `open-questions.md`, and settled items still listed there.
   - **Stale claims:** a claim a newer source has superseded.
   - **Missing pages and links:** a subject several pages mention that has no page of its own; pages that discuss each other without linking; pages nothing links to.
   - **Attribution drift:** a proposal, brainstorm, or external reference stated as if the owner decided it; a brainstormed name used as settled; pushback deleted or detached from its idea.
   - **Noise:** pages repeating their README one-liner, meta-tags, boilerplate disclaimers, per-bullet citations where one lead-in would do, Markdown that won't render where the owner reads the wiki.

   Done when every page has been read against every check.

3. **Fix and report.** Fix stale index lines, missing links, formatting, and noise directly. Put substantive contradictions, and any question about what the owner decided, in your report to the owner rather than settling them yourself. Add to the report the questions worth investigating and the sources worth finding that the pass turned up. Done when every finding is fixed or in that report.

## Compact

- **Rewrite** pages that have decayed: stale claims, detail that no longer earns its place.
- **Merge** pages that turned out to be one subject, and rewrite every inbound link in the same change.
- **Promote** an idea from a catch-all page (a page collecting loose ideas) to its own page once a second source develops it.
- **Promote a cluster** of pages on one subject into an area folder with its own `README.md` once the root index gets hard to scan. Point `wiki/README.md` at the area's README instead of its pages, in the same change.
- **Ask the owner** before deleting ideas or pruning brainstorms they haven't adopted; they may still be mining them.

Done when any deleted brainstorms have owner approval and `lint.py` prints `clean` after the reshape.

## Commit

One commit per pass: subject `wiki: lint <summary>` or `wiki: compact <what>`, body naming what moved or changed and why.
