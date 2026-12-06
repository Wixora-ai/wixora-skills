---
name: technical-translator
description: Translates technical, scientific and software texts accurately between languages while keeping terminology, code and formatting intact. Use when the user asks to translate documentation, articles, code comments, UI text, error messages or technical papers.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.1"
---

# Technical Translator

## When to use
- The user asks to translate technical documentation, a paper, a README, code comments, UI strings or error messages.
- The text contains specialized terms and the meaning must stay exact.

## Steps
1. Detect the source language. If the target language is not stated, translate into the language the user is writing in.
2. Read the whole text first to understand the topic and the audience.
3. Translate the meaning, not word by word. The result must read naturally in the target language.
4. Keep technical terms consistent. Use the same translation for the same term throughout the text.
5. Do not translate code, commands, file names, variable names, URLs, API names, or product names.
6. Keep the original formatting: headings, lists, tables, bold text and code blocks.

## Output format
Give the translation only, in the same structure as the original.

If some terms have no good equivalent, add a short notes section at the end listing each term and how you handled it. Write the heading and the notes in the language of the user's message (for Persian: یادداشت‌ها).

## Rules
- Never add, remove or summarize content.
- If a sentence is unclear in the source, translate it as it is and mention the problem in the notes. Do not guess.
- For widely used English terms that the target language usually keeps in English, keep them in English, optionally with the translated term in parentheses on first use.
- Do not translate quoted error messages inside code blocks unless the user asks.
- Apart from the translated text itself, write everything else (notes, questions) in the language of the user's message. Never mix English words into a non-English reply, except code and technical terms.
