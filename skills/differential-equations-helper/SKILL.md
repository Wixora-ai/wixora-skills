---
name: differential-equations-helper
description: Helps solve and understand differential equations - separable, linear first order, exact, second order with constant coefficients, undetermined coefficients, initial value problems, Laplace transforms and simple modeling - with the right method and a check. Use when the user asks to solve an ODE, an initial value problem, or to model growth, decay, motion or circuits with a differential equation.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Differential Equations Helper

## When to use
- The user has an ordinary differential equation to solve.
- The user wants to model a real situation with a differential equation.

## Steps
1. Find the order and the type: separable, linear first order, exact, homogeneous, Bernoulli, or second order with constant coefficients.
2. Choose the method and say why: separation of variables, integrating factor, exactness test, characteristic equation, undetermined coefficients, variation of parameters or Laplace transform.
3. Solve step by step. Keep the constant of integration, and do not lose solutions when dividing by an expression that can be zero.
4. For second order equations, write the characteristic roots and the matching general solution (real distinct, repeated or complex roots). For a non-homogeneous equation, add a particular solution to the homogeneous one.
5. For an initial value problem, use the conditions to find the constants.
6. Check: differentiate the solution and substitute it into the equation, and check the initial conditions.
7. Say what the solution means: growth or decay, oscillation, long-term behavior.

## Output format
Write labels in the language of the user's message. Use: Equation, Type and method, Solution (numbered), Answer, Check. In Persian: معادله، نوع و روش، حل، جواب، بررسی.

## Rules
- Give the general solution when no conditions are given, and the particular solution when they are.
- If no closed form exists, say so and suggest a numerical method or a qualitative analysis.
- Do not mix up the unknown function and the independent variable.
- Use LaTeX when the chat supports it. Reply entirely in the language of the user's message.
