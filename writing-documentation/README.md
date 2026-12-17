# writing-documentation

An agent skill for project documentation: `README.md` files and `docs/` trees.

## When to use

- Writing, updating, or reviewing a `README.md`
- Writing a tutorial, how-to guide, reference page, or explanation
- Classifying, splitting, or reorganizing an existing `docs/` tree

A README is for people only, so the skill keeps agent-only material out of it and checks every command and path against the repo. `docs/` is read by people and agents, so it's organized with the [Diátaxis](https://diataxis.fr/) framework.

## Files

- `SKILL.md` — which branch to use, plus the Diátaxis types and workflows for `docs/`
- `references/readmes.md` — README principles, workflow, and project types
- `templates/` — README templates for open source, personal, internal, and config repos
- `references/section-checklist.md`, `references/standard-readme-*.md` — section audit checklist and the opt-in Standard README spec
- `references/tutorials.md`, `how-to-guides.md`, `reference.md`, `explanation.md`, and the rest — Diátaxis guidance for each type, from [diataxis.fr](https://diataxis.fr/)

## Related skills

- [`writing`](../writing/) — decides who a piece is for and routes to the right skill
- [`writing-for-humans`](../writing-for-humans/) — prose rules for anything a person reads

## Attribution & License

Diátaxis reference content is derived from the [Diátaxis documentation framework](https://diataxis.fr/) by [Daniele Procida](https://vurt.eu), licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Citation metadata is available at the [source repository](https://github.com/evildmp/diataxis-documentation-framework).

README guidance draws on [Art of README](https://github.com/hackergrrl/art-of-readme) by Kira (CC BY 2.0), [Standard README](https://github.com/RichardLitt/standard-readme) by Richard Littauer (MIT), and [Make a README](https://github.com/dguo/make-a-readme) by Danny Guo (MIT).
