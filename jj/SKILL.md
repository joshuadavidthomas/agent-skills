---
name: jj
description: "Jujutsu (jj) version control. Activate only when a .jj/ directory is present or jj/jujutsu is explicitly mentioned; use for all VCS, history, bookmark, revset, workspace, and repo-config operations instead of raw git."
compatibility: "Requires a jj-managed repository (.jj/ directory present in project root)"
metadata:
  version: "1.0.0"
  requires-path: ".jj/"
---

# Jujutsu (jj) Version Control

Git-compatible VCS with mutable commits, automatic working-copy snapshots, and a full operation log (`jj undo`, `jj op restore`). **Target version: jj 0.36+.**

A `.jj/` directory means jj repo; both `.jj/` and `.git/` means colocated repo (Git's "detached HEAD" is normal — always inspect with `jj log` and `jj st`).

## Mental Model

- **Working copy (`@`) is a commit.** No staging area. Every file edit is auto-snapshotted on the next `jj` command: describe → code → `jj new` → repeat.
- **Change IDs (letters `k`–`z`, e.g. `tqpwlqmp`) stay stable across rewrites; commit IDs (hex) change.** Always reference commits by change ID.
- **History is mutable.** Editing an older commit auto-rebases descendants; every prior state stays recoverable in `jj op log`.
- **Bookmarks do not auto-advance.** Set or move a bookmark explicitly (`jj bookmark set <name> -r @`) before pushing (`jj git push -b <name>`).
- **Conflicts do not block commits.** Resolve by editing conflict markers directly, then verify with `jj st`.

## Agent Rules (Non-Negotiable)

1. **Pass `-m` on every message-taking command** (`jj new`, `jj describe`, `jj commit`, `jj squash`) so jj never opens an interactive editor.
2. **Use non-interactive workflows** — pass explicit file paths to `jj split <paths>`, use `jj restore --from/--to`, pass `-m` to `jj squash`, and pass `--no-pager` if the terminal lacks a pager. Never run interactive `jj split` (without paths), `jj squash -i`, or `jj resolve`.
3. **Verify every destructive mutation** by running `jj st` after `squash`, `abandon`, `rebase`, or `restore`.
4. **Single-quote revsets** so the shell never expands them: `jj log -r 'mine() & ::@'`. Note `::` is ancestry path while `..` is range.
5. **Check dependency before chaining commits.** If new work does not depend on the current chain, branch off `trunk()` (`jj new trunk() --no-edit -m "..."`) and tell the user you branched off `trunk()`.

## Daily Loop & Essential Commands

| Task | Command |
| --- | --- |
| Status / diff / log | `jj st` / `jj diff` / `jj log` |
| Describe current change | `jj describe -m "message"` |
| Start next change (or branch off trunk) | `jj new -m "msg"` / `jj new trunk() -m "msg"` |
| Switch to / edit an older change | `jj edit <change-id>` |
| Fold `@` into parent / distribute hunks | `jj squash -m "msg"` / `jj absorb` |
| Drop a change | `jj abandon <change-id>` |
| Create or move bookmark & push | `jj bookmark set <name> -r @ && jj git push -b <name>` |
| Fetch from remote | `jj git fetch` |
| Undo / inspect history / restore | `jj undo` / `jj op log` / `jj op restore <op-id>` / `jj evolog -r <id>` |

## Deep Dives (Pick the Branch)

| When you need to... | Read |
| --- | --- |
| Translate Git commands or work at the Git/colocated boundary | [git.md](git.md) · [references/git-to-jj.md](references/git-to-jj.md) |
| Write revset, fileset, or template expressions | [revsets.md](revsets.md) |
| Push, pull, manage bookmarks, or open GitHub/GitLab PRs | [sharing.md](sharing.md) |
| Split, rebase, squash, resolve conflicts, or fix divergent changes | [history.md](history.md) · [references/divergence.md](references/divergence.md) |
| Run parallel agents in sibling workspaces (never nested subdirectories) | [workspaces.md](workspaces.md) |
| Configure jj, aliases, diff/merge tools, or operator `JJ_CONFIG` | [config.md](config.md) (run `jj config list` / `jj help config` for live keys) |
| Check flag semantics, quoting rules, or deprecated flags | [references/command-gotchas.md](references/command-gotchas.md) |
