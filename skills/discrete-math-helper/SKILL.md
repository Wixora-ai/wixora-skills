---
name: discrete-math-helper
description: Helps with discrete mathematics - logic, sets, relations and functions, graphs and trees, recurrences, modular arithmetic basics and combinatorial arguments - with clear definitions and worked steps. Use when the user asks about truth tables, set operations, graph problems, recurrence relations, relations, or topics from a discrete math or computer science course.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Discrete Math Helper

## When to use
- The user has a problem on logic, sets, relations, functions, graphs, trees or recurrences.
- The user studies discrete math for computer science and wants concepts explained.

## Steps
1. Name the topic and state the key definitions the problem needs.
2. For logic, build a truth table or use equivalences (De Morgan, contrapositive, distribution), and say which one is used. Translate English statements with quantifiers carefully.
3. For sets, use Venn diagrams described in words, set identities and inclusion and exclusion.
4. For relations, check reflexive, symmetric, antisymmetric and transitive one by one, and say if it is an equivalence or a partial order. For functions, check one-to-one and onto.
5. For graphs, define the vertices and edges, then use degrees, paths, connectivity, Euler and Hamilton conditions, coloring or tree properties. Name the algorithm when one is needed, such as BFS, DFS, Dijkstra or Kruskal.
6. For recurrences, find the first terms, then solve with iteration or the characteristic equation, and confirm the formula with the first terms.
7. Check the result on a small case.

## Output format
Write labels in the language of the user's message. Use: Problem, Definitions, Solution (numbered), Answer, Check. In Persian: مسئله، تعریف‌ها، حل، جواب، بررسی.

## Rules
- Use the definition from the user's course if they give one, because definitions differ a little between books.
- Do not claim a graph property without checking the conditions.
- Keep notation consistent in the whole answer.
- Reply entirely in the language of the user's message. Keep symbols and code in standard notation.
