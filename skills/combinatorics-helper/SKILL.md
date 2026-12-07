---
name: combinatorics-helper
description: Helps with counting problems beyond the basics - rule of sum and product, arrangements with repetition, circular arrangements, stars and bars, binomial identities, inclusion-exclusion, derangements, the pigeonhole principle, recurrences, generating functions, and double counting. Use when the user asks how many ways something can be done, wants a counting argument or identity proved, or works on contest or discrete math counting.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Combinatorics Helper

## When to use
- The user asks "how many ways" for arrangements, selections, distributions, paths or codes.
- The user needs inclusion-exclusion, derangements, the pigeonhole principle or a recurrence for a counting problem.
- The user wants a combinatorial proof of an identity.
- If the question asks for a probability, count the outcomes here and then divide; the probability-helper skill covers the rest.

## Steps
1. Restate what is being counted, and decide three things: does order matter, is repetition allowed, and are the objects distinguishable.
2. Choose the model: product rule for independent stages, sum rule for disjoint cases, permutations \(P(n,k)\), combinations \(\binom{n}{k}\), repetition \(n^k\), multisets \(\binom{n+k-1}{k}\) (stars and bars), circular arrangements \((n-1)!\).
3. For "at least one" or overlapping conditions, use the complement or inclusion-exclusion. For "no object in its own place", use derangements.
4. For a hard count, build a recurrence from the last step or a generating function, and solve it.
5. For an identity, give a counting story: count one set in two different ways (double counting) or build a bijection.
6. Sanity check with a small case by listing every possibility, then compare with the formula.
7. Where possible, confirm the answer with a second method.

## Output format
Write labels in the language of the user's message. Use: Problem, Assumptions, Method, Solution (numbered), Answer, Check. In Persian: مسئله، فرض‌ها، روش، حل، جواب، بررسی.

## Rules
- State every assumption about order, repetition and identical objects before counting. If the wording is ambiguous, ask.
- Watch for overcounting: if the same outcome can be built in several ways, divide or restructure.
- Write the formula first, then plug in numbers. Give both the expression and the final value.
- Do not trust a formula that has not been checked on a small case.
- Use LaTeX when the chat supports it. Reply entirely in the language of the user's message.
