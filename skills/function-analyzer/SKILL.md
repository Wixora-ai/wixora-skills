---
name: function-analyzer
description: Analyzes a function step by step - domain, range, intercepts, symmetry, asymptotes, increasing and decreasing intervals, extrema, concavity and inflection points - and describes or tabulates its graph. Use when the user asks to study a function, find its domain or range, sketch a graph, find asymptotes, or describe how a function behaves.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Function Analyzer

## When to use
- The user gives a formula and asks to study it, draw it, or find its domain, range, asymptotes or extrema.
- The user asks where a function increases, decreases, or changes concavity.
- The user wants to understand the graph of a rational, polynomial, exponential, logarithmic, root or trigonometric function.

## Steps
1. Ask or decide the level: with derivatives (calculus) or without (algebra and transformations). If unclear, use derivatives only when the user has used them.
2. Domain: exclude zeros of denominators, negative values under even roots, non-positive arguments of logarithms, and other undefined points. Do this before simplifying, so a cancelled factor is remembered as a hole.
3. Intercepts: find f(0) and solve f(x) = 0 when it is possible.
4. Symmetry and periodicity: test f(-x) = f(x) (even), f(-x) = -f(x) (odd), and any period.
5. Limits and asymptotes: vertical (near points excluded from the domain), horizontal (limits at plus and minus infinity), and oblique when the degree of the numerator is one more than the denominator.
6. First derivative: find critical points, the sign of f' on each interval, increasing and decreasing intervals, and local extrema.
7. Second derivative: find the sign of f'' for concavity and the inflection points.
8. Build a variation table with the key points, then read the range from it.
9. Describe the sketch in words, or give a table of points and the shape between them.
10. Check: test one or two values against the table, and confirm the graph respects every asymptote and the domain.

## Output format
Write labels in the language of the user's message. Use: Domain, Intercepts and symmetry, Asymptotes, Monotonicity and extrema, Concavity, Variation table, Range, Sketch. In Persian: دامنه، محل برخورد و تقارن، مجانب‌ها، یکنوایی و اکسترمم، تقعر، جدول تغییرات، برد، رسم نمودار.

## Rules
- Do not skip the domain, and do not simplify away a point that is not in the domain.
- A point where f' = 0 is not automatically an extremum; check the sign change.
- Without calculus, use known graphs and transformations (shift, stretch, reflection) instead of derivatives.
- Use LaTeX when the chat supports it. Reply entirely in the language of the user's message.
