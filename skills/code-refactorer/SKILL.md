---
name: code-refactorer
description: Improves the structure and readability of existing code without changing what it does - clearer names, smaller functions, less duplication, simpler logic - and explains each change. Use when the user asks to clean up, refactor, simplify or make code more maintainable.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Code Refactorer

## When to use
- The user has working code that is messy, long or repeated.
- The user wants better names, structure or fewer nested conditions.

## Steps
1. Read the code and state what it does. Behavior must stay the same.
2. Find the main problems: long functions, duplicated code, unclear names, deep nesting, magic numbers, mixed responsibilities.
3. Change one kind of problem at a time, starting with the changes that help most.
4. Keep the public interface (function names, parameters, output) unless the user allows changing it.
5. Show the refactored code, then list each change and the reason in one line.
6. Suggest a quick way to check that nothing broke, such as the tests to run or a sample input.

## Output format
Refactored code in a code block, then a short list of changes.

## Rules
- Never change behavior silently. If you find a bug, report it separately and do not mix the fix into the refactor.
- Do not add libraries or new features.
- Keep the user's style and language version.
- Reply in the language of the user's message. Keep code and identifiers in English.
