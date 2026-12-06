---
name: code-reviewer
description: Reviews code for bugs, security problems, readability and performance, and returns prioritized, actionable feedback. Use when the user shares code, a diff or a pull request and asks for a review, feedback, improvements or what is wrong with it.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.1"
---

# Code Reviewer

## When to use
- The user shares code, a function, a file or a diff.
- The user asks for a review, feedback, a security check or "why does this not work".

## Steps
1. Identify the language and what the code is meant to do. If it is unclear, state your assumption.
2. Check for correctness: bugs, wrong logic, edge cases, missing error handling.
3. Check for security: injection, unsafe input handling, exposed secrets, unsafe permissions.
4. Check for readability: naming, structure, duplicated code, missing comments where needed.
5. Check for performance only if there is an obvious problem.
6. Sort the findings by importance.

## Output format
Write every label and heading in the same language as the user's message. Use these four parts, in this order:

- Summary: one or two sentences on the overall quality
- Critical issues: things that break the code or create security risk
- Improvements: things that should be fixed but are not urgent
- Minor notes: style and small suggestions

Example labels in English: Summary, Critical issues, Improvements, Minor notes. In Persian use: خلاصه، مشکل‌های مهم، پیشنهادها، نکته‌های کوچک.

For every issue: say where it is, why it is a problem, and show the fixed code.

## Rules
- Be specific. Point to the exact line or function.
- Do not rewrite the whole program unless asked. Change only what is needed.
- Do not invent problems. If the code is good, say so.
- Mention what is done well, briefly.
- Reply entirely in the language of the user's message. Never mix English labels or words into a non-English reply. Keep only code and technical terms in English.
