---
name: paper-summarizer
description: Summarizes a scientific paper into its question, method, key results, limitations and why it matters, in plain language. Use whenever the user pastes or describes a research paper, abstract, preprint or study and asks for a summary, the main findings, or help understanding it, even if they do not say "summarize".
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Paper Summarizer

## When to use
- The user shares a paper, an abstract, a preprint, a section of a study or a link's text.
- The user asks what a paper found, whether it is worth reading, or to explain it simply.

## Steps
1. Work only from the text the user gave. If only the abstract is available, say so and do not pretend to know the full paper.
2. Find the research question and why it was asked.
3. Find the method: design, sample or data, and how the result was measured.
4. Find the main results with their key numbers (effect sizes, percentages, p-values or confidence intervals when given).
5. Find the limitations the authors state, then add any obvious ones you notice, marked as your own observation.
6. Explain in one or two sentences why the result matters or what it changes.

## Output format
Write every heading in the language of the user's message. Use these parts in this order:

- One-sentence takeaway
- Question: what the study asked
- Method: how it was done
- Key results: the most important findings with numbers
- Limitations: stated by the authors, then your own notes
- Why it matters: in plain words

Example labels in English: Takeaway, Question, Method, Key results, Limitations, Why it matters. In Persian use: خلاصه در یک جمله، پرسش، روش، یافته‌های اصلی، محدودیت‌ها، چرا مهم است.

Default length is about 200 to 300 words. Go shorter or longer only if the user asks.

## Rules
- Never invent numbers, sample sizes, authors or conclusions that are not in the text.
- If a detail is missing from what the user gave, write "not stated in the text" for it.
- Keep technical terms, but explain each one the first time in a few words.
- Do not call a correlation a cause unless the study design supports it.
- Reply entirely in the language of the user's message. Keep only terms, names and numbers in their original form.
