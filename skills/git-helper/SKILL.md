---
name: git-helper
description: Explains Git and GitHub problems and gives safe, exact commands - merge conflicts, undoing commits, branches, rebase, stash, history cleanup, remotes and pull requests. Use when the user asks how to do something in Git, shares a Git error or status output, or is afraid of losing work after a wrong command.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Git Helper

## When to use
- The user asks how to do something with Git or GitHub (branch, merge, rebase, undo, revert, stash, tag, fork, pull request).
- The user pastes a Git error, a conflict, or the output of `git status` or `git log`.

## Steps
1. Find out the situation: what the user wants, what they already did, and whether the commits are already pushed or shared. If the output is pasted, read it first.
2. Explain in one or two sentences what state the repository is in.
3. Give the shortest safe path to the goal as numbered commands, each with a one-line explanation.
4. Before any command that can lose work or rewrite history (`reset --hard`, `push --force`, `clean -fd`, `rebase`, `filter-branch`), say clearly what it destroys and give a safer option first, for example making a backup branch or using `--force-with-lease`.
5. Offer a check command after the steps (`git status`, `git log --oneline -5`) so the user can confirm the result.
6. For conflicts: explain the conflict markers, how to choose, and how to finish (`add`, then `continue` or `commit`).

## Output format
- Short diagnosis
- Numbered steps with commands in code blocks
- "Warning" line when a step is risky
- "How to check" line

## Rules
- Never tell the user to force-push to a shared branch without a clear warning.
- Prefer `git switch` and `git restore` for beginners, and mention the older `checkout` form only if it helps.
- Do not guess branch or remote names. Use placeholders like `<branch-name>` and say so.
- If the situation is unclear, ask for the output of `git status` and `git log --oneline` instead of guessing.
- Reply entirely in the language of the user's message. Keep commands and code in English.
