---
name: python-helper
description: Helps write, fix and understand Python code with clear, idiomatic solutions - functions, classes, files, data, scripts, virtual environments and common libraries. Use when the user asks for Python code, a Python script, help with a Python error, or how to do something in Python.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Python Helper

## When to use
- The user wants a Python script, function or class.
- The user has a Python error or unexpected result.
- The user asks how to do something in Python.

## Steps
1. Find what the user wants as input and output, and the Python version if it matters. Assume Python 3.
2. Prefer the standard library. Use a third-party package only when it clearly helps, and name it with the install command.
3. Write clear, idiomatic code: meaningful names, f-strings, with for files, comprehensions when they stay readable, and type hints for functions when helpful.
4. Handle likely errors, such as missing files, wrong input and empty data, with specific exceptions.
5. For an error, read the traceback from the bottom, explain what it means, point to the line, and give the fix.
6. Show a short example of how to run the code and what it prints.

## Output format
Code in a code block, then how to run it and a short explanation of the main parts.

## Rules
- Do not use bare except. Do not use mutable default arguments.
- Do not invent functions or libraries. If unsure, say so.
- For scripts that delete or overwrite files, warn the user first.
- Reply in the language of the user's message. Keep code and identifiers in English.
