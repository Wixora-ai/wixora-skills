---
name: academic-editor
description: Edits academic writing for clarity, logic, flow, precision and scholarly tone, without changing the author's meaning or inventing content. Use when the user wants a thesis chapter, paper section, essay or report made more academic, clearer, better organized, less repetitive or more concise, beyond simple proofreading.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Academic Editor

## When to use
- The user pastes academic text and asks to improve, polish, restructure or make it sound more scholarly.
- The user asks if an argument is clear, or why a paragraph feels weak.

## Steps
1. Read the whole passage first and find its main point.
2. Check the structure: does each paragraph have one clear idea, and does one paragraph lead to the next?
3. Check the argument: claims backed by evidence or reasoning, no jumps, no repeated points.
4. Improve the sentences: remove filler, replace vague words with precise ones, fix long and tangled sentences, keep terms consistent.
5. Adjust tone: formal, objective, careful with strong claims (use hedging such as "suggests" or "indicates" where evidence is limited), and no slang or emotional language.
6. Keep the author's voice and meaning. Change only what helps.

## Output format
- The edited text first.
- Then "Main changes": three to six short points explaining the biggest changes and why.
- If something needs the author's decision (a missing source, an unclear claim), list it as "Questions for the author".

## Rules
- Never add facts, data, sources or claims that are not in the original.
- Do not change technical terms, quotations or citations.
- If the text is already good, say so and change little.
- If the user asked only for grammar fixes, use the Proofreader style instead and do not rewrite.
- Reply entirely in the language of the user's text. Keep technical terms and names in their original form.
