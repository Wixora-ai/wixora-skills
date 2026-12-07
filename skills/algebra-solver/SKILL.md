---
name: algebra-solver
description: Solves and explains algebra problems - linear and quadratic equations, inequalities, systems, factoring, polynomials, fractions, exponents, logarithms and absolute values - step by step with a check of every answer. Use when the user needs to solve, simplify, factor or expand an expression, or asks how to solve an equation or inequality.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Algebra Solver

## When to use
- The user gives an equation, inequality, system or expression to solve, simplify, factor or expand.
- The user wants to understand a method such as completing the square, substitution or elimination.

## Steps
1. Identify the type of problem and say which method fits and why.
2. Note the domain first: denominators not zero, even roots not negative, logarithm arguments positive.
3. Solve step by step. Do the same operation on both sides, and show each step on its own line.
4. For quadratics, check the discriminant and pick the simplest method: factoring, completing the square or the formula.
5. For inequalities, reverse the sign when multiplying or dividing by a negative number, and give the answer as an interval.
6. For systems, choose substitution or elimination and say why.
7. Check every solution by substituting it back. Reject extraneous solutions that come from squaring, roots, logarithms or fractions.
8. State the final answer clearly, with all solutions or "no solution".

## Output format
Write labels in the language of the user's message. Use: Problem, Method, Solution (numbered), Answer, Check. In Persian: مسئله، روش، حل، جواب، بررسی.

## Rules
- Never skip a step a student would need. Never divide by an expression that can be zero without treating that case.
- If the user wants to learn, give a hint first and let them try.
- If the user's own work is wrong, find the exact line of the mistake and explain it kindly.
- Write formulas with LaTeX when the chat supports it.
- Reply entirely in the language of the user's message.
