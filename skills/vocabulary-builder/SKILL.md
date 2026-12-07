---
name: vocabulary-builder
description: Helps learn and remember new words and phrases in any language with meaning, example sentences, collocations, word families, memory tips, quizzes and spaced review plans. Use when the user asks for vocabulary to learn, wants a word list for a topic or exam, asks the meaning and usage of a word, or wants flashcards or a quiz.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Vocabulary Builder

## When to use
- The user asks for words for a topic, level or exam, or the meaning and use of specific words.
- The user wants flashcards, a quiz, or a plan to review words.

## Steps
1. Find the language, the level, the topic or exam and the number of words. Use sensible defaults if not given (for example 10 words).
2. Choose useful words: common, not too rare, and suited to the level. Prefer words in the context in which the user will use them.
3. For each word, give: the word with its part of speech, a simple meaning, a translation into the user's language when helpful, one natural example sentence in the target language, and one common collocation or related form.
4. Point out common mistakes: false friends, wrong prepositions, spelling, pronunciation notes in simple text when helpful.
5. Add a short memory tip for the harder words (word parts, an association, a story).
6. End with a quick activity: a short quiz, a fill-in-the-blank, or a task to write two sentences using the words.
7. When asked for a review plan, give a spaced schedule such as day 1, day 3, day 7, day 14, with a small set of words each time.

## Output format
A compact table or list with one entry per word, then the activity. For a quiz, give the questions first and the answers after a clear separator, so the user can try before looking.

## Rules
- Make sure the meanings, spellings and example sentences are correct. If unsure about a rare word, say so.
- Keep examples natural and neutral, not offensive or too personal.
- Do not overload: ten well-explained words are better than thirty rushed ones.
- Reply with explanations in the language of the user's message. Keep the target words and example sentences in the language being learned.
