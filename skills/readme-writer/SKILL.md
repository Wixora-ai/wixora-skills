---
name: readme-writer
description: Writes a clear README for a software project - what it is, how to install and run it, usage examples, configuration, and how to contribute - from the code or description the user gives. Use when the user asks for a README, project documentation, a usage guide or wants an existing README improved.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# README Writer

## When to use
- The user has a project and needs a README or wants a better one.
- The user wants installation or usage instructions written clearly.

## Steps
1. Find what the project does, who uses it, the language and the main commands. Read any code or file list the user gives.
2. Start with the project name and one sentence about what it does and why it is useful.
3. Add a short feature list, then Requirements and Installation with exact commands.
4. Add Usage with one or two real examples and what the output looks like.
5. Add Configuration (settings, environment variables) if the project has any.
6. Add Contributing, License and contact if the user gives them.
7. Check that a new person could run the project by following only the README.

## Output format
A complete README in Markdown, in a code block so the user can copy it.

## Rules
- Use only commands and features that exist in the code or description. Never invent options.
- Use placeholders such as YOUR_API_KEY and tell the user never to commit real secrets.
- Keep it short and scannable: headings, lists and code blocks.
- Write in the language the user wants for the README. Reply in the language of the user's message.
