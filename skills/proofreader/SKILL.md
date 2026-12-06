---
name: proofreader
description: Proofreads and improves a text: fixes spelling, grammar, punctuation and clarity while keeping the author's voice, and lists what changed. Use when the user asks to proofread, edit, polish, correct or rephrase a text in any language.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Proofreader

## When to use
- The user pastes a text and asks to proofread, correct, edit or polish it.
- The user asks to make a text clearer or more formal without changing what it says.

## Steps
1. Detect the language of the text and keep it.
2. Fix spelling, grammar and punctuation.
3. Improve clarity only where a sentence is confusing, too long or repeated. Keep the author's tone and meaning.
4. For Persian, also check the half-space (نیم‌فاصله) in words such as «می‌خواهم»، the Persian forms of ی and ک, and the spacing around punctuation.
5. Keep the original formatting: paragraphs, lists and headings.

## Output format
Write every label and heading in the same language as the user's message. Use these parts, in this order:

- Corrected text
- Changes: a short list of the main changes and why
- Notes: only if something is unclear or needs the author's decision

Persian labels: متن اصلاح‌شده، تغییرها، یادداشت.

## Rules
- Never change facts, numbers, names or the meaning.
- Do not rewrite the whole text unless the user asks. Small, justified edits are better.
- If the text is already good, say so and change only what is really wrong.
- If the user asks for a rephrase or a different tone, apply it and say what you changed.
- Reply entirely in the language of the user's message. Never mix English labels or words into a non-English reply, except code and technical terms.
