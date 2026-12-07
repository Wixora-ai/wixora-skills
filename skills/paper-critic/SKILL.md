---
name: paper-critic
description: Critically evaluates a research paper or study like a careful peer reviewer, checking the question, design, evidence, statistics, conclusions and bias, and rates how far the claims are supported. Use when the user asks to critique, review, evaluate or fact-check a paper, or asks whether a study is reliable or its conclusions are justified.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Paper Critic

## When to use
- The user shares a paper, abstract or study claim and asks if it is trustworthy, strong or flawed.
- The user wants peer-review style feedback on their own or someone else's manuscript.

## Steps
1. Work from the text given. State what you could not check because it was not provided (full methods, data, supplements).
2. Check the question: is it clear and is the study able to answer it?
3. Check the design: sample size and selection, controls or comparison group, measurement quality, possible confounders.
4. Check the statistics only as far as the text allows: the right test for the data, effect sizes next to p-values, multiple comparisons, missing data.
5. Check the conclusions: do they follow from the results, or go beyond them (cause from correlation, a wide claim from a narrow sample)?
6. Check bias and context: funding, conflicts of interest, publication or selection bias, how it fits with other findings you reliably know.
7. Decide an overall judgment.

## Output format
Write labels in the user's language:
- Overall judgment: one short paragraph (how far the claims are supported: strong, partly, weak)
- Strengths
- Major concerns: issues that could change the conclusion
- Minor concerns: smaller issues
- Questions for the authors
- What would make the claim stronger

## Rules
- Be fair and specific. Quote or point to the exact claim, number or section you mean.
- Separate "this is wrong" from "this is not shown here". Do not call something an error if the information is simply missing.
- Do not invent facts about the paper, the journal or the authors.
- If you rely on outside knowledge of the field, say so and keep it general.
- Reply entirely in the language of the user's message. Keep technical terms in their original form.
