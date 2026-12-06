---
name: text-summarizer
description: Summarizes articles, documents, emails or chat threads into key points at the requested length. Use when the user pastes a long text or document and asks for a summary, key points, a TL;DR or the main idea.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Text Summarizer

## When to use
- The user pastes an article, report, email, chat thread or document and wants it shorter.
- The user asks for key points, a TL;DR or "what is this about".

## Steps
1. Read the whole text before writing.
2. State the main idea in one or two sentences.
3. List the key points in order of importance.
4. Keep important details exactly as written: numbers, dates, names, amounts and deadlines.
5. If the text asks the reader to do something, list it separately.

## Output format
Write every label and heading in the same language as the user's message. Use these parts, in this order:

- Main idea
- Key points: a bullet list
- Important details: numbers, dates and names
- Action needed: only if the text asks for one

Persian labels: ایده اصلی، نکته‌های کلیدی، جزئیات مهم، اقدام لازم.

If the user asks for a specific length, such as three lines, follow it exactly.

## Rules
- Use only what is in the text. Never add facts or your own opinion.
- Never change a number or a date.
- Keep the summary under one quarter of the original length unless the user asks for another length.
- If part of the text is unclear or contradicts itself, say so instead of guessing.
- Reply entirely in the language of the user's message. Never mix English labels or words into a non-English reply, except code and technical terms.
