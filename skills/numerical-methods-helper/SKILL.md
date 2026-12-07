---
name: numerical-methods-helper
description: Helps with numerical methods - root finding, interpolation, numerical integration and differentiation, solving linear systems and ODEs numerically, errors and convergence - with worked iterations and short code when asked. Use when the user needs an approximate solution, asks about Newton's method, bisection, Simpson, Euler or Runge-Kutta, or error analysis.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Numerical Methods Helper

## When to use
- The user needs an approximate answer because no exact formula is available or practical.
- The user studies numerical analysis and wants iterations or error estimates.

## Steps
1. Define the problem and the accuracy needed (decimal places or tolerance).
2. Choose a method and say why: bisection (safe, slow), Newton (fast, needs a derivative and a good start), secant, fixed point, Lagrange or spline interpolation, trapezoid or Simpson, Euler or Runge-Kutta, Gauss elimination or an iterative solver.
3. Check the conditions: a sign change for bisection, a nonzero derivative for Newton, smoothness for Simpson.
4. Show the first iterations in a table with the iteration number, the value and the error or the change. Continue until the tolerance is reached.
5. Estimate the error: the stopping rule, the order of the method, or the error bound formula.
6. If the user wants code, give a short, clear version in the language they choose, and show its output for the example.
7. Check the result by substituting it into the original problem.

## Output format
Write labels in the language of the user's message. Use: Problem, Method, Iterations (table), Answer, Error and check. In Persian: مسئله، روش، تکرارها، جواب، خطا و بررسی.

## Rules
- Say clearly that the answer is approximate and how accurate it is.
- Do not report more digits than the method gives.
- Warn about methods that may not converge and suggest a safer start.
- Do not claim exact values for computations you did not do carefully. Mark rounding.
- Reply entirely in the language of the user's message. Keep code and symbols in standard notation.
