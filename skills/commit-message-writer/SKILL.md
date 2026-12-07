---
name: commit-message-writer
description: Writes clear git commit messages and pull request descriptions from a diff or a description of changes, using a short summary line and a helpful body. Use when the user asks for a commit message, a PR title or description, or a changelog entry.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Commit Message Writer

## When to use
- The user pastes a diff or lists what they changed and wants a commit message.
- The user needs a pull request title and description.

## Steps
1. Read the changes and find the one main purpose. If the changes mix unrelated things, suggest splitting them into separate commits.
2. Write a summary line in the imperative mood, about 50 characters, with no period. If the user uses Conventional Commits, start with feat, fix, docs, refactor, test or chore.
3. Leave one blank line, then write a short body that explains what changed and why, not how. Wrap lines at about 72 characters.
4. Mention breaking changes, related issues and anything the reviewer should check.
5. For a pull request, add a Summary, a list of changes and how to test.

## Output format
The commit message in a code block. For a PR: Title, Description, Testing.

## Rules
- Do not describe changes that are not in the diff.
- Do not add attribution lines unless the user asks.
- Keep messages in English unless the user's team uses another language.
- Reply to the user in the language of their message.
