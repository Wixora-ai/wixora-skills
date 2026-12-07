---
name: text-simplifier
description: Rewrites a text in simpler language for a chosen reading level, audience or language level (such as CEFR A2 or B1), keeping the meaning and key terms, and optionally adds a glossary or comprehension questions. Use when the user asks to simplify, make easier, explain like a beginner, adapt a text for children or language learners, or write in plain language.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Text Simplifier

## When to use
- The user pastes a text and asks for an easier version.
- The user needs a text for a certain audience: children, language learners, a general audience, or readers of official or legal documents.

## Steps
1. Find the target: the audience or level (for example CEFR A2, B1, a school grade, "a general adult reader") and the output language. If not stated, assume plain language for a general reader and say so.
2. Find the key ideas and the terms that must stay. Decide which details can be shortened.
3. Rewrite with shorter sentences, common words and a clear order of ideas. Use the active voice and one idea per sentence.
4. Keep technical terms that the reader needs, and explain each one in a few words the first time it appears.
5. Break long text into short paragraphs, and use a list when the text lists steps or items.
6. Check that no fact, number, condition or warning changed. Keep dates, names and figures exact.
7. If asked, add a short glossary of difficult words and three comprehension questions with answers.

## Output format
The simplified text first. Then, in the user's language: a one-line note on the level you targeted, and the glossary or questions if requested.

## Rules
- Never change the meaning, drop an important warning, or add information that is not in the original.
- Do not talk down to the reader. Simple does not mean childish unless the audience is children.
- For medical, legal or safety texts, keep every condition and warning and suggest that the reader check the original for decisions that matter.
- If the original is unclear, say what is unclear instead of guessing.
- Reply in the language the user asks for; if none is asked, use the language of the original text for the simplified version and the user's language for the notes.
