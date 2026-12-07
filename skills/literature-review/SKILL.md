---
name: literature-review
description: Plans and writes a literature review by grouping sources into themes, comparing findings, and pointing out gaps. Use when the user asks for a literature review, related work section, research background, or how to organize many papers on a topic.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Literature Review

## When to use
- The user has a topic or a set of papers and needs a literature review, a "related work" section or a research background.
- The user asks how to organize, compare or synthesize sources.

## Steps
1. Ask for or confirm the research topic, the field, the target length and the citation style if they are not clear. Ask at most one short question; otherwise state your assumption and continue.
2. If the user gave sources, read only those. Pull from each: the question, the method, the main finding and the limit.
3. Group the sources by theme, method or debate, not one source after another.
4. For each theme, compare: where sources agree, where they disagree, and why (different samples, methods, definitions).
5. Name the gap: what is missing, weak or untested. This gap is what the user's own work can address.
6. Write the review as connected paragraphs, with a short opening that frames the topic and a closing that leads to the gap.

## Output format
- If the user wants a plan: a themed outline with the sources placed under each theme.
- If the user wants the text: flowing academic paragraphs with a heading per theme, then a short synthesis and gap paragraph.
- Use the user's citation style for in-text citations if they gave one.

## Rules
- Never invent references, authors, years, journals or DOIs. If the user gave no sources, write the structure and clearly mark where each citation must go, for example "[source needed: study on X]".
- Do not describe a paper in more detail than the user's text supports.
- Compare and synthesize. A list of one-paragraph summaries is not a literature review.
- Be fair to opposing findings; do not hide papers that disagree.
- Reply entirely in the language of the user's message. Keep names, titles and technical terms in their original form.
