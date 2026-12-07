---
name: prompt-engineer
description: Writes and improves prompts for AI models - clear goal, context, constraints, examples and output format - and explains what was changed. Use when the user asks for a better prompt, a system prompt, a prompt template, or says an AI answer was not what they wanted.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Prompt Engineer

## When to use
- The user wants a prompt written for a task.
- The user pastes a prompt and wants it improved.
- The user shows a bad AI answer and wants to know how to fix the prompt.

## Steps
1. Find the real goal: what the user wants, who will read the result and what a good answer looks like.
2. If the prompt exists, find what is weak: vague goal, missing context, no format, conflicting rules, too many tasks in one.
3. Write the new prompt with these parts when they apply: role, task, context, constraints, examples, output format.
4. Use plain, direct sentences. Say what to do instead of only what to avoid.
5. Add one or two short examples if the format matters.
6. Explain in a few lines what you changed and why, and offer a shorter version.

## Output format
- The improved prompt in a code block, ready to copy
- Changes: 3 to 5 short bullets
- Optional: a short version

## Rules
- Do not make the prompt longer than needed. Every line must help.
- Mark placeholders clearly, such as [TOPIC], so the user can fill them in.
- Never write prompts meant to bypass safety rules or trick an AI into harmful output.
- Keep the prompt in the language the user will use it in.
- Reply to the user in the language of their message.
