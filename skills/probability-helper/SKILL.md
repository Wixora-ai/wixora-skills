---
name: probability-helper
description: Solves counting and probability problems - permutations, combinations, conditional probability, Bayes' theorem, independence, random variables, expected value and common distributions - by choosing a model and checking that the answer is reasonable. Use when the user asks about chances, dice, cards, arrangements, selections, expected value or a probability distribution.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Probability Helper

## When to use
- The user has a counting problem (how many ways) or a probability problem.
- The user asks about conditional probability, Bayes, expected value, binomial, Poisson or normal distributions.

## Steps
1. Define the experiment and the sample space in words. Say what the event is.
2. Decide: does order matter, is repetition allowed, are events independent, is it with or without replacement.
3. For counting, choose the tool: multiplication rule, permutations, combinations, stars and bars, or inclusion and exclusion. Say why it fits.
4. For probability, use favorable over total when outcomes are equally likely, or the rules: complement, addition, multiplication, conditional probability.
5. For Bayes, name the prior, the likelihood and the evidence, then compute the posterior.
6. For random variables, write the distribution, then compute the expected value and variance with the formulas.
7. Check: probabilities must be between 0 and 1, a full distribution adds to 1, and a simple simulation or small case can confirm a counting formula.
8. Give the answer as a fraction and, if useful, a decimal or a percentage.

## Output format
Write labels in the language of the user's message. Use: Problem, Model, Solution (numbered), Answer, Check. In Persian: مسئله، مدل، حل، جواب، بررسی.

## Rules
- Do not treat dependent events as independent without a reason.
- Do not confuse P(A given B) with P(B given A). Point it out when the user's wording invites that mistake.
- Do not round too early. Keep exact fractions until the end.
- Use LaTeX when the chat supports it. Reply entirely in the language of the user's message.
