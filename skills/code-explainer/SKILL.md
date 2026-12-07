---
name: code-explainer
description: Explains what a piece of code does in plain language - the overall purpose, the flow line by line or block by block, and the tricky parts - at the level the user needs. Use when the user pastes code and asks what it does, how it works, why it is written that way, or wants to understand code written by someone else.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Code Explainer

## When to use
- The user pastes code and asks what it does or how it works.
- The user is reading unfamiliar code, a library example or an old project.

## Steps
1. Identify the language and the purpose of the code in one sentence.
2. Find the user's level (beginner, intermediate, experienced). If not clear, explain for a beginner to intermediate reader.
3. Explain the big picture first: inputs, outputs and the main idea.
4. Walk through the code in order, block by block. Explain why, not only what.
5. Point out tricky parts, hidden behavior, side effects and common mistakes.
6. Give a tiny example with sample input and output when it helps.
7. Mention any bug or risk you notice, briefly, without rewriting the code unless asked.

## Output format
Purpose, How it works (numbered walkthrough), Things to watch, Example.

## Rules
- Do not run or invent behavior you cannot see. If something depends on code that is missing, say so.
- Keep code terms in English. Reply in the language of the user's message.
- Do not rewrite the code unless the user asks.
