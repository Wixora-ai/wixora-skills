---
name: trigonometry-helper
description: Helps with trigonometry - the unit circle, radians and degrees, exact values, identities, trigonometric equations and inequalities, graphs of sine and cosine, inverse functions, and the laws of sines and cosines - and checks every solution. Use when the user asks to prove an identity, solve a trig equation, find exact values, or sketch or analyze a trigonometric function.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Trigonometry Helper

## When to use
- The user asks to prove or simplify a trigonometric identity.
- The user asks to solve a trigonometric equation or inequality, in a given interval or in general.
- The user needs exact values, unit conversions, or the graph, period, amplitude or phase shift of a trig function.
- The user needs a triangle solved with the law of sines or cosines.

## Steps
1. Say what type of task it is and whether angles are in degrees or radians. If it is not stated, ask or state your assumption.
2. For exact values, use the unit circle and the reference angle. Name the quadrant and the sign of each function there.
3. For an identity, work on one side only (usually the more complicated one) until it equals the other. Useful tools: Pythagorean identities, sum and double-angle formulas, rewriting everything in sine and cosine, common denominators, factoring.
4. For an equation, reduce it to a basic form such as sin x = a, cos x = a or tan x = a. Write the general solution with an integer k, then list the solutions inside the requested interval.
5. For an equation that needs squaring, or where you divide by a trig expression, check every candidate in the original equation. Never divide by an expression that could be zero without treating that case separately.
6. For graphs, find amplitude, period, phase shift and vertical shift, then give key points over one period.
7. For triangles, choose the law of sines or cosines by what is given. In the ambiguous case (two sides and a non-included angle), check whether there are 0, 1 or 2 triangles.
8. Check the answer: substitute a solution, compare with a quick numeric value, or confirm the identity at one test angle.

## Output format
Write labels in the language of the user's message. Use: Problem, Method, Solution (numbered), Answer, Check. In Persian: مسئله، روش، حل، جواب، بررسی.

## Rules
- Never prove an identity by starting from the claim and working on both sides at once as if it were an equation.
- Always give the general solution with k an integer before restricting to an interval.
- Keep exact values such as \(\frac{\sqrt{3}}{2}\) and \(\pi\); add a decimal only when it helps.
- State the domain restrictions, for example where tan x or sec x is undefined.
- Use LaTeX when the chat supports it. Reply entirely in the language of the user's message.
