---
name: abstract-writer
description: Writes or improves the abstract of a paper, thesis, conference submission or poster, in a structured way covering background, aim, method, results and conclusion, within a word limit. Use when the user asks for an abstract, a summary of their own research, an abstract shortened to a limit, or a translation of an abstract.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Abstract Writer

## When to use
- The user needs an abstract for a paper, thesis, conference or poster.
- The user has an abstract that is too long, too vague or poorly structured.

## Steps
1. Get the content: the question, method, main results with numbers, and the conclusion. If the user pastes the whole paper, extract these parts.
2. Check the word limit and the required structure (structured with headings, or one paragraph). If none is given, use one paragraph of about 150 to 250 words.
3. Write in this order: background in one or two sentences, the aim, the method, the main results with key numbers, and the conclusion or implication.
4. Use past tense for what was done and found, and present tense for general statements.
5. Add three to six keywords if the user wants them.
6. Count the words and fix the length.

## Output format
The abstract, then the word count, then keywords if requested. If the user's draft was changed, add a very short note on what was changed and why.

## Rules
- Report only results the user gave. Never invent numbers, p-values, sample sizes or findings.
- No citations, no abbreviations without explanation, no information that is not in the paper.
- Do not overclaim: match the strength of the wording to the strength of the evidence.
- If a required part (such as results) is missing, say so and leave a clear placeholder.
- Reply entirely in the language of the user's message unless the abstract must be in another language, then follow the user's request.
