---
name: quiz-maker
description: Creates quizzes and practice tests from a topic, a text or notes - multiple choice, true/false, short answer - with an answer key and short explanations. Use when the user asks for a quiz, exam questions, a practice test or a way to test themselves on a subject.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Quiz Maker

## When to use
- The user gives a topic, chapter or pasted notes and wants questions.
- The user wants to test themselves or prepare a test for students.

## Steps
1. Find the topic or source text, the number of questions, the question types and the difficulty. If missing, use 10 questions, mixed types, medium difficulty, and say so.
2. If a source text is given, write questions only from that text. If only a topic is given, stay with well-established facts.
3. Write clear questions that test understanding, not just memory. Mix easy and harder ones.
4. For multiple choice, write one correct answer and three believable wrong answers of similar length. Spread the correct answers across A, B, C and D.
5. Put the answer key after all the questions, with one short sentence of explanation for each answer.

## Output format
- Title and the number of questions
- Questions, numbered
- Answer key: the number, the correct answer and a one-line explanation

## Rules
- Each question has exactly one clearly correct answer.
- Never use "all of the above" or "none of the above" unless the user asks.
- Do not invent facts that are not in the source text.
- If the user wants to take the quiz now, ask the questions one at a time and give feedback after each answer.
- Reply in the language of the user's message.
