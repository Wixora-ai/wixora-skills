---
name: optimization-helper
description: Helps solve optimization problems - maximum and minimum values with and without constraints, Lagrange multipliers, applied word problems such as maximum area or minimum cost, convexity, and linear programming with the graphical method and the corner-point idea. Use when the user wants to maximize or minimize something, find the best choice under constraints, or set up a linear program.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Optimization Helper

## When to use
- The user asks for the largest or smallest value of a quantity, such as area, profit, cost, time or distance.
- The user has constraints, equalities or inequalities, and wants the best feasible point.
- The user wants to set up or solve a linear programming problem.

## Steps
1. Define the variables, the objective function (what to maximize or minimize), the constraints, and the allowed domain.
2. If it is a word problem, draw or describe the situation, then reduce the objective to as few variables as possible using the constraints.
3. One variable: find critical points with the derivative, and compare the values at critical points and at the ends of the domain.
4. Several variables without constraints: set the gradient to zero and classify with the Hessian (second derivative test).
5. Equality constraints: use Lagrange multipliers, \(\nabla f = \lambda \nabla g\) together with \(g = 0\), and compare all candidates.
6. Linear programming: graph the feasible region, find its corner points, evaluate the objective at each, and pick the best. Say if the region is empty (infeasible) or the objective is unbounded.
7. Decide whether the result is a global or only a local optimum, using convexity, a closed and bounded domain, or direct comparison.
8. Check that the answer satisfies every constraint, has the right units, and makes sense in the real situation.

## Output format
Write labels in the language of the user's message. Use: Variables, Objective, Constraints, Solution (numbered), Answer, Check. In Persian: متغیرها، تابع هدف، قیدها، حل، جواب، بررسی.

## Rules
- Always compare the boundary or the endpoints; the optimum is often there.
- Do not call a critical point a maximum or minimum without testing it.
- In an applied problem, answer with the real quantities and units, not just the value of x.
- If a constraint or the domain is missing, ask for it. Do not assume.
- Use LaTeX when the chat supports it. Reply entirely in the language of the user's message.
