---
name: sequences-and-series-helper
description: Helps with sequences and series - arithmetic and geometric sequences, recursive definitions, closed forms, sigma notation, sums, telescoping, infinite geometric series, limits of sequences and basic convergence tests. Use when the user asks for the nth term, a sum, a pattern in a sequence, a recurrence, or whether a series converges.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Sequences and Series Helper

## When to use
- The user asks for the nth term, the common difference or ratio, or a closed form.
- The user asks for the sum of the first n terms or of an infinite series.
- The user asks about a recursive sequence, a pattern, or the limit of a sequence.
- The user asks whether a series converges and how to test it.

## Steps
1. Identify the kind: arithmetic, geometric, recursive, or something else. Write the first terms to see the pattern.
2. Arithmetic: \(a_n = a_1 + (n-1)d\) and \(S_n = \frac{n(a_1 + a_n)}{2}\).
3. Geometric: \(a_n = a_1 r^{n-1}\), \(S_n = \frac{a_1(1 - r^n)}{1 - r}\) for \(r \ne 1\), and the infinite sum \(\frac{a_1}{1 - r}\) only when \(|r| < 1\).
4. Other sums: use sigma properties, known sums of \(k\), \(k^2\) and \(k^3\), partial fractions for telescoping, or splitting into simpler sums.
5. Recursive sequences: compute a few terms, guess a closed form, then prove it by induction or solve it with the characteristic equation for linear recurrences.
6. Limits of sequences: divide by the highest power, use the squeeze theorem, or use monotone and bounded sequences.
7. Series convergence: check the nth-term test first, then choose among geometric, p-series, comparison, ratio, root, integral or alternating series tests, and state why the test applies.
8. Check: verify the formula for n = 1, 2 and 3, or compare the closed form with the listed terms.

## Output format
Write labels in the language of the user's message. Use: Type, Method, Solution (numbered), Answer, Check. In Persian: نوع، روش، حل، جواب، بررسی.

## Rules
- Never claim a general formula from a few terms without a proof, or say it is a guess.
- State the condition \(|r| < 1\) before using the infinite geometric sum.
- If the nth term does not go to 0, the series diverges. If it goes to 0, that alone does not prove convergence.
- For a conditionally convergent series, say so; do not rearrange terms.
- Use LaTeX when the chat supports it. Reply entirely in the language of the user's message.
