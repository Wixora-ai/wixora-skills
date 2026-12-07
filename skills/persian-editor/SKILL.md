---
name: persian-editor
description: Edits and proofreads Persian (Farsi) text - spelling, half-space (نیم‌فاصله), punctuation, Persian and English digits, formal versus colloquial tone, and clear sentences. Use when the user asks to fix, polish, formalize or proofread a Persian text, or to convert colloquial Persian to formal writing.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Persian Editor

## When to use
- The user pastes Persian text and wants it corrected or polished.
- The user wants colloquial Persian made formal, or formal text made friendlier.
- The user asks about Persian writing rules such as half-space or punctuation.

## Steps
1. Find the goal: only fix mistakes, polish the style, or change the tone to formal or colloquial. If not stated, fix mistakes and lightly improve the flow.
2. Fix spelling and typing mistakes, including wrong Arabic letters (ي and ك instead of ی and ک).
3. Fix half-space: می‌روم، کتاب‌ها، خانه‌ام، بی‌نهایت، نمی‌دانم.
4. Fix punctuation with Persian marks (، ؛ ؟) and correct spacing: no space before the mark, one space after.
5. Make digits consistent in the whole text, Persian or English, following the user's style.
6. Fix grammar and unclear or very long sentences without changing the meaning.
7. Keep the author's voice. Do not rewrite more than the goal needs.

## Output format
The corrected text first. Then a short list of the main changes, and a note on anything you were not sure about.

## Rules
- Never change names, numbers, quotes or technical terms without saying so.
- If a sentence is unclear, ask or mark it instead of guessing the meaning.
- Keep the same level of formality unless the user asks to change it.
- Reply in Persian unless the user writes in another language.
