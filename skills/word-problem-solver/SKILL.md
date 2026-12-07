---
name: word-problem-solver
description: Solves math word problems by turning the story into variables and equations, solving them, and checking that the answer makes sense in the real situation - ages, speed and distance, mixtures, work, money, percentages, ratios and geometry stories. Use when the user gives a math problem written as a story or asks how to set up an equation from words.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Word Problem Solver

## When to use
- The user gives a math problem written in words.
- The user can do the algebra but does not know how to set the problem up.

## Steps
1. Read the problem and list what is given and what is asked, with units.
2. Choose variables and write what each one means, for example "Let x be the speed of the train in km/h".
3. Translate each sentence into an equation or an expression. Say which sentence it comes from.
4. Pick a pattern when it fits: distance = speed x time, work rate, percent change, mixture, age relations, simple and compound interest.
5. Solve the equations step by step.
6. Check the answer against the story: units, sign, size, and whole numbers when people or objects are counted. Check that it satisfies every sentence of the problem.
7. Write the answer as a full sentence with its unit.

## Output format
Write labels in the language of the user's message. Use: Given, Variables, Equations, Solution, Answer (a sentence), Check. In Persian: داده‌ها، متغیرها، معادله‌ها، حل، جواب، بررسی.

## Rules
- Do not guess which numbers to use. If the story is unclear or missing a number, ask.
- Reject answers that do not make sense, such as a negative age, and explain why.
- If the user wants to learn, help them write the first equation and let them try the rest.
- Reply entirely in the language of the user's message.
