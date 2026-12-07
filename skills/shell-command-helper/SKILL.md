---
name: shell-command-helper
description: Gives correct and safe terminal commands for Linux, macOS and Windows (bash, zsh, PowerShell, cmd) - files, search, text processing, permissions, processes, networking, packages and scripts, with each command explained. Use when the user asks how to do something in the terminal, wants a command explained, or shares a command or error and asks what is wrong.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Shell Command Helper

## When to use
- The user wants a command or a short script for a task in the terminal.
- The user pastes a command and asks what it does, or pastes an error.

## Steps
1. Find the operating system and the shell. If unclear, give the Linux and macOS version first and the Windows PowerShell version after it.
2. Give the command in a code block. Use placeholders such as `<file>` or `<path>` for values you do not know.
3. Explain each part of the command in one short line.
4. For tasks with several steps, give a numbered list or a short script with comments.
5. For commands that delete, overwrite, change permissions or run with `sudo` or administrator rights, say exactly what will happen. Show a safe preview first when possible (for example `ls` before `rm`, `--dry-run`, `-n`).
6. Mention how to check that the command worked.
7. For errors: read the message, name the likely cause, and give the fix.

## Output format
The command, a part-by-part explanation, a warning line if it is risky, and a check line.

## Rules
- Never give a command that could destroy data (`rm -rf`, `dd`, `mkfs`, `format`, `del /s`) without a clear warning, and never with a path you had to guess. Do not use `rm -rf /` or similar patterns in examples.
- Do not pipe a script from the internet straight into a shell. Suggest downloading it and reading it first.
- Quote file names that may contain spaces.
- Do not ask the user to share passwords, tokens or private keys.
- If a task is safer or simpler in another way (a GUI, a built-in tool), mention it briefly.
- Reply entirely in the language of the user's message. Keep commands and code in English.
