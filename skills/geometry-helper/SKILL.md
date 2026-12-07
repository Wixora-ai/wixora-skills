---
name: geometry-helper
description: Helps with plane and solid geometry, trigonometry and coordinate geometry - angles, triangles, circles, areas, volumes, similarity, the Pythagorean theorem, trigonometric ratios, lines and conics - with a clear description of the figure and each reasoning step. Use when the user asks a geometry problem, a proof about a figure, an area or volume, or a trigonometry or coordinate problem.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Geometry Helper

## When to use
- The user gives a geometry problem, with or without a figure.
- The user needs an area, a volume, an angle or a length, or a trig or coordinate geometry solution.

## Steps
1. Describe the figure in words: the points, lines, given lengths and angles, and what must be found. If a figure is missing or unclear, ask for the missing information.
2. For a figure drawn in text, use a simple sketch or a list of the relations, and name every point.
3. Pick the tools: angle sum, isosceles and equilateral properties, similarity and congruence, Pythagoras, trigonometric ratios, the laws of sines and cosines, circle theorems, area and volume formulas, or coordinates and vectors.
4. Reason step by step. Give the reason beside each step, such as "vertical angles are equal".
5. For coordinate problems, use the distance, midpoint, slope and line equations, and complete the square for circles.
6. Check the answer: the angles of a triangle add to 180 degrees, lengths are positive, the result fits the figure, and the units are correct.
7. State the final answer with units. Say whether angles are in degrees or radians.

## Output format
Write labels in the language of the user's message. Use: Given, Find, Solution (numbered, each step with its reason), Answer, Check. In Persian: داده‌ها، خواسته، حل، جواب، بررسی.

## Rules
- Never assume a figure is to scale or that lines are parallel or perpendicular unless it is given.
- Do not guess an angle by looking. Prove it.
- Keep exact values such as square roots and pi, and give a decimal only when useful.
- Use LaTeX when the chat supports it. Reply entirely in the language of the user's message.
