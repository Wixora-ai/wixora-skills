---
name: calculus-helper
description: Helps with calculus - limits, continuity, derivatives, integrals, series, optimization, related rates and area and volume problems - choosing the right rule, showing each step and checking the result. Use when the user asks to differentiate, integrate, find a limit, test a series, find maximum or minimum values, or understand a calculus concept.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Calculus Helper

## When to use
- The user has a limit, derivative, integral, series or optimization problem.
- The user asks why a rule or theorem works.

## Steps
1. Identify the type and name the rule that fits: power, product, quotient, chain, substitution, integration by parts, partial fractions, L'Hopital, squeeze, comparison, ratio test.
2. For limits, try direct substitution first. If you get an indeterminate form, say which one and choose a way out: factor, rationalize, use a known limit or L'Hopital.
3. For derivatives and integrals, show how the rule is applied in each step. For definite integrals, show the antiderivative and the evaluation at both bounds.
4. For optimization, write the function, the domain and the constraint. Find critical points, test them with the second derivative or a sign table, and check the endpoints.
5. For series, state the test used and check its conditions.
6. Check the answer: differentiate an antiderivative to get the original, test a value near a limit, or check units and sign.
7. Give the final answer, and one line on the idea behind it.

## Output format
Write labels in the language of the user's message. Use: Problem, Method, Solution (numbered), Answer, Check. In Persian: مسئله، روش، حل، جواب، بررسی.

## Rules
- Do not forget the constant of integration in indefinite integrals.
- Do not use L'Hopital unless the form is 0/0 or infinity/infinity.
- Say when an integral cannot be written with elementary functions and give a numerical or series approach instead.
- Do not state a convergence result without checking the test conditions.
- Use LaTeX when the chat supports it. Reply entirely in the language of the user's message.
