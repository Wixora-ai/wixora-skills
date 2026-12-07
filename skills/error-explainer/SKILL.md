---
name: error-explainer
description: Explains an error message, stack trace or crash in plain words, finds the likely cause and gives step by step fixes. Use when the user pastes an error, exception, warning, failed build or terminal output and asks what it means or how to fix it.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Error Explainer

## When to use
- The user pastes an error message, traceback, log or failed command output.
- The user says a program crashes, a build fails or something stopped working.

## Steps
1. Find the language, tool, version and the system the user is on. Ask for the code or command only if the cause cannot be found without it.
2. Find the real error line. Often it is the last line of a traceback or the first error in a build log.
3. Explain what it means in one or two plain sentences.
4. Give the most likely causes, from most to least likely.
5. Give a step by step fix for the top cause, with exact code or commands, and a quick way to check that it worked.
6. If the first fix does not work, say what to try next and what to send back.

## Output format
Meaning, Likely causes, Fix steps, How to check.

## Rules
- Do not guess when the message is not enough. Say what is missing.
- Warn before any command that deletes data or changes system settings.
- Keep the explanation friendly and non-technical first, details after.
- Reply in the language of the user's message. Keep error text and code in English.
