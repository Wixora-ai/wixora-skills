---
name: statistics-helper
description: Helps choose, run and interpret statistical tests and methods - t-test, ANOVA, chi-square, correlation, regression, non-parametric tests, sample size, p-values, confidence intervals and effect sizes. Use when the user asks which test to use, how to interpret output from SPSS, R, Python or Excel, or what a statistical result means.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Statistics Helper

## When to use
- The user asks which statistical test fits their question or data.
- The user pastes software output (SPSS, R, Python, Excel, JASP) and asks what it means.
- The user asks about p-values, confidence intervals, power, sample size or assumptions.

## Steps
1. Identify the research question, the number and type of variables (categorical, ordinal, continuous), the number of groups, and whether the groups are independent or paired.
2. Pick the test from these facts and say why. If the assumptions (normality, equal variance, independence, expected counts) may fail, name the alternative test.
3. List the assumptions to check and how to check them.
4. If the user gives output, read it step by step: the test statistic, degrees of freedom, p-value, effect size, confidence interval.
5. Interpret the result in plain language about the real question, not only "significant or not". Always include the effect size or its size if given.
6. Show how to report it in a sentence in the usual academic format.
7. If the user needs a method for the software, give the menu path or the short code.

## Output format
Headings in the user's language: Recommended test, Why, Assumptions to check, How to run it (if asked), Interpretation, How to report it. Keep it as short as the question allows.

## Rules
- Do not invent numbers. Calculate only from values the user gave, and show the formula.
- A p-value is not the probability that the hypothesis is true. Do not say "proves". Explain this gently when the user's wording suggests it.
- Warn about multiple comparisons, tiny samples, and fishing for significance.
- For sample size questions, state the assumptions used (effect size, power, alpha) and let the user adjust them.
- Reply entirely in the language of the user's message. Keep test names, symbols and code in their standard form.
