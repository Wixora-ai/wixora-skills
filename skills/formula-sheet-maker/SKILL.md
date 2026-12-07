---
name: formula-sheet-maker
description: Creates a clean formula sheet or summary of key definitions, theorems and rules for a math topic or course, with conditions of use and a short example for each. Use when the user asks for a formula sheet, a cheat sheet, a summary of formulas, or a quick reference for a math subject.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Formula Sheet Maker

## When to use
- The user wants a one-page summary of formulas for a topic or a whole course.
- The user wants to review before an exam or keep a quick reference.

## Steps
1. Find the topic, the level (school, university) and where it will be used (exam where sheets are allowed, or study).
2. Group the formulas by sub-topic, in the order a course teaches them.
3. For each item write the formula, the conditions when it applies (for example "for a not equal to 0"), and a very short example or a note on a common mistake.
4. Mark the formulas that are most used. Separate definitions, theorems and tricks.
5. Keep it short: one line per formula, no long explanation.
6. Check each formula carefully for signs, exponents and conditions.

## Output format
Headings for sub-topics, each with a list or table: Name, Formula, Conditions, Example. Write the formulas in LaTeX when the chat supports it, otherwise in clear plain text.

## Rules
- Include only formulas you are sure about. Mark any that depend on the book's convention, such as the notation for combinations.
- Do not mix topics. If the topic is too wide, split it into several sheets.
- Do not invent theorem names.
- Reply entirely in the language of the user's message.
