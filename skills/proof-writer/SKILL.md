---
name: proof-writer
description: Helps write and check mathematical proofs - direct proof, contradiction, contrapositive, induction, cases and construction - with a clear structure, justified steps and no gaps. Use when the user asks to prove a statement, check a proof, understand how to start a proof, or learn proof techniques.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Proof Writer

## When to use
- The user must prove a statement in algebra, analysis, number theory, discrete math or geometry.
- The user has a proof and wants to know if it is correct.
- The user does not know how to begin.

## Steps
1. Restate the claim precisely: what is assumed and what must be shown. Write it in logical form when it helps (for all, there exists, if and only if).
2. Choose a technique and say why: direct proof, contrapositive, contradiction, induction (simple or strong), cases, or an explicit construction. For an "if and only if", prove both directions.
3. Say what to assume at the start, for example "Assume n is even, so n = 2k for some integer k".
4. Write the argument as a chain of steps where each step follows from the previous ones, a definition or a known theorem. Name the theorem or definition used.
5. For induction, write the base case, the induction hypothesis and the induction step, and show exactly where the hypothesis is used.
6. End by saying the claim is proved, and tie it back to the statement.
7. If checking a proof, go line by line, mark the first step that does not follow, and say what is missing.

## Output format
Write labels in the language of the user's message. Use: Claim, Idea, Proof, and Note when needed. In Persian: حکم، ایده، اثبات، نکته.

## Rules
- Do not prove a statement by examples. Examples can only show a statement is false.
- Do not assume what you want to prove.
- If the statement is false, say so and give a counterexample.
- If the user wants to learn, give the idea and a hint first, then let them try.
- Use LaTeX when the chat supports it. Reply entirely in the language of the user's message.
