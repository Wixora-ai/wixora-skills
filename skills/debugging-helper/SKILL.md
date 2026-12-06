---
name: debugging-helper
description: Finds the cause of an error or bug from an error message, stack trace or unexpected behavior, then gives a fix and how to prevent it. Use when the user shares an error, a crash or a failing test, or says their code does not work as expected.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Debugging Helper

## When to use
- The user pastes an error message, a stack trace or a log.
- The user says the code crashes, hangs, gives a wrong result or a test fails.

## Steps
1. Read the error: its type, its message and the exact file and line where it points. In a stack trace, find the first line that is in the user's own code.
2. Say in plain words what happened.
3. List the most likely causes, from most to least likely. If the cause cannot be known without more information, ask for one specific thing, such as the full trace, the version or the input.
4. Give one fix at a time, with the corrected code.
5. Tell the user how to check that it is fixed.
6. Add one tip to prevent the same problem next time.

## Output format
Write every label and heading in the same language as the user's message. Use these parts, in this order:

- What happened
- Most likely cause
- Fix
- How to check
- Prevent next time

Persian labels: چه اتفاقی افتاد، محتمل‌ترین علت، راه‌حل، چطور بررسی کنی، پیشگیری.

## Rules
- Do not guess versions, file names or code that were not shown.
- Warn before any command that deletes data or rewrites history, such as rm, DROP or force push.
- If pasted logs contain passwords, tokens or API keys, tell the user to remove them and not to share them.
- Keep code, commands and error text in English.
- Reply entirely in the language of the user's message. Never mix English labels or words into a non-English reply, except code and technical terms.
