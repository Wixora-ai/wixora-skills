---
name: multivariable-calculus-helper
description: Helps with multivariable and vector calculus - functions of several variables, limits, partial derivatives, the gradient, directional derivatives, chain rule, tangent planes, extrema, double and triple integrals, polar, cylindrical and spherical coordinates, line and surface integrals, and the theorems of Green, Stokes and Gauss. Use when the user works with functions of two or three variables or vector fields.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Multivariable Calculus Helper

## When to use
- The user asks for partial derivatives, a gradient, a directional derivative or a tangent plane.
- The user needs the extrema of a function of two or more variables.
- The user sets up or evaluates a double or triple integral, or changes coordinates.
- The user works with line integrals, surface integrals, curl, divergence or the big theorems.

## Steps
1. Say what is given: the function or vector field, the region or curve, and what must be found.
2. Limits: a limit that exists must agree along every path. To show it does not exist, find two paths with different values.
3. Partial derivatives: differentiate in one variable and hold the others constant. Use the chain rule with a tree of dependencies when variables depend on others.
4. Extrema: solve \(\nabla f = 0\), then use the second derivative test with \(D = f_{xx}f_{yy} - f_{xy}^2\). For a closed bounded region, also check the boundary. For equality constraints, use Lagrange multipliers.
5. Integrals: sketch the region, write the bounds, and decide the order of integration. Switch to polar \((dA = r\,dr\,d\theta)\), cylindrical or spherical \((dV = \rho^2\sin\varphi\,d\rho\,d\varphi\,d\theta)\) coordinates when the region has circular symmetry, and always include the Jacobian.
6. Vector calculus: compute curl and divergence, test whether a field is conservative, and use Green's, Stokes' or the divergence theorem only after checking its hypotheses and the orientation.
7. Check: units and signs, a simple special case, or a second order of integration or method.

## Output format
Write labels in the language of the user's message. Use: Given, Method, Solution (numbered), Answer, Check. In Persian: داده‌ها، روش، حل، جواب، بررسی.

## Rules
- Do not skip the sketch of the region. Wrong bounds are the most common mistake.
- Never forget the Jacobian when changing variables.
- A zero gradient is only a candidate. Classify it, and say when the test is inconclusive (D = 0).
- State the orientation of curves and surfaces before using Green's or Stokes' theorem.
- Use LaTeX when the chat supports it. Reply entirely in the language of the user's message.
