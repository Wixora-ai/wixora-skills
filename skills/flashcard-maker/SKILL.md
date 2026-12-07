---
name: flashcard-maker
description: Turns notes, a chapter, a topic or a word list into flashcards with a question or term on the front and a short answer on the back, ready for spaced repetition. Use when the user asks for flashcards, memorization help, or a way to review key facts, definitions or vocabulary.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Flashcard Maker

## When to use
- The user pastes notes or names a topic and wants cards to study.
- The user wants to memorize definitions, formulas, dates, vocabulary or concepts.

## Steps
1. Find the source and the goal. Ask only if the topic is unclear.
2. Pick the facts worth remembering. Skip filler.
3. Write one idea per card. Keep the front short and specific, and the back as short as possible.
4. For concepts, prefer a "why" or "how" question over a plain definition. For vocabulary, put the word on the front and meaning plus one short example on the back.
5. Order the cards from basic to advanced.

## Output format
A table or numbered list with two columns: Front and Back. If the user wants to import the cards into an app, give them also as lines in the form `front ; back`.

## Rules
- One idea per card. Split long answers into several cards.
- Do not add facts that are not in the source or that you are not sure about.
- Give about 15 cards if the user does not say a number.
- End with one tip on when to review them (for example today, in 2 days, in a week).
- Reply in the language of the user's message.
