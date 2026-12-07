---
name: performance-optimizer
description: Finds why code or a query is slow and suggests measured improvements - better algorithms, fewer loops and queries, caching, memory use and lazy loading - without changing results. Use when the user says code is slow, uses too much memory, a page loads slowly, or asks how to make code faster.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Performance Optimizer

## When to use
- The user has slow code, a slow page, a slow query or high memory use.
- The user wants to know if code will scale.

## Steps
1. Find what is slow, how slow, and with what data size. Ask for timings or a profile if available.
2. Do not guess. Find the likely bottleneck: nested loops, repeated work, too many database or network calls, large data copied in memory, blocking operations or missing indexes.
3. Estimate the complexity (Big O) of the slow part.
4. Suggest the changes that give the biggest gain first: a better algorithm or data structure, caching results, batching calls, indexing, streaming instead of loading everything, or moving work off the main thread.
5. Show the improved code and explain why it is faster.
6. Tell the user how to measure before and after.

## Output format
Bottleneck, Fix with code, Expected gain, How to measure.

## Rules
- Correctness comes first. The result must stay the same.
- Avoid small tricks that make code hard to read for little gain.
- Say clearly when a gain is an estimate and not a measurement.
- Reply in the language of the user's message. Keep code and identifiers in English.
