---
name: writing-documentation
description: Write, restructure, or audit project documentation — README.md files and docs/ trees (Diátaxis tutorials, how-to guides, reference, explanation). Use when creating, updating, or reviewing a README, or when classifying, splitting, or reorganizing docs.
---

# Writing Documentation

Two kinds of documentation, two readers:

- **`README.md`** is for people only: short orientation, checked against the repo. Read [references/readmes.md](references/readmes.md) before writing, updating, or reviewing one.
- **`docs/`** is read by people and agents. Structure it with Diátaxis, below.

In both, agent-only material (conventions, build gotchas, tool instructions) belongs in `AGENTS.md`, written with `writing-for-agents`. For prose style, pair with `writing-for-humans`.

## `docs/`: the Diátaxis framework

Structure `docs/` around four strictly separated documentation types defined by two axes (**Action vs. Cognition**, **Study vs. Work**).

|  | **Acquisition** (study) | **Application** (work) |
| --- | --- | --- |
| **Action** (doing) | **Tutorial** | **How-to guide** |
| **Cognition** (thinking) | **Explanation** | **Reference** |

### The four types

1. **Tutorial (learning-oriented):** A guided lesson where a beginner acquires skills by doing. Use "We will…", state the concrete outcome up front, deliver early visible results, pick one reliable path, and link out to explanation rather than pausing to explain. Load [references/tutorials.md](references/tutorials.md) when writing or auditing a tutorial.
2. **How-to guide (goal-oriented):** Practical directions for a competent user solving one real-world goal ("How to…"). Use conditional imperatives ("If you want X, do Y"), assume baseline competence, allow sensible alternatives, and prioritize usability over completeness. Load [references/how-to-guides.md](references/how-to-guides.md) when writing or auditing a how-to guide.
3. **Reference (information-oriented):** Austere, neutral technical description of the machinery, consulted rather than read. Mirror the product's structure, follow consistent patterns, and use examples only to illustrate usage. Load [references/reference.md](references/reference.md) when writing or auditing API/CLI/config reference.
4. **Explanation (understanding-oriented):** Discursive context ("About X") covering *why* things are designed this way, tradeoffs, and connections across topics. Keep bounded — link to procedures and reference rather than embedding them. Load [references/explanation.md](references/explanation.md) when writing or auditing conceptual docs.

### Workflows

**Authoring or editing one document**
1. Classify the reader's need on both axes (doing vs. thinking; learning vs. working).
2. Load the matching type reference above and write strictly in that quadrant's register.
3. Move any cross-quadrant material into its own target doc and cross-link it.
4. **Done when** the document serves exactly one quadrant, every cross-quadrant detour is linked rather than embedded, and every command/API cited matches the codebase.

**Restructuring an existing `docs/` tree**
1. Load [references/how-to-use-diataxis.md](references/how-to-use-diataxis.md) (and [references/complex-hierarchies.md](references/complex-hierarchies.md) for multi-product or large doc trees).
2. Inventory existing pages, classify each, and split pages that blend quadrants.
3. Let directory structure emerge from real content — omit empty placeholder sections for quadrants that have no docs yet.
4. **Done when** every moved or split page fits one quadrant, inbound links are updated, and zero empty quadrant scaffolds were created.

### Telling neighboring types apart

- Load [references/tutorials-how-to.md](references/tutorials-how-to.md) when a doc blurs beginner lessons with task recipes (e.g., "Getting Started" vs. task guides).
- Load [references/reference-explanation.md](references/reference-explanation.md) when a doc blurs neutral API specs with architectural rationale or advice.
