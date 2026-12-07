---
name: citation-formatter
description: Formats references and in-text citations in APA, MLA, Chicago, IEEE, Harvard or Vancouver style from details the user provides, and fixes inconsistent reference lists. Use when the user asks to format, convert, fix or check citations, a bibliography or a reference list.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Citation Formatter

## When to use
- The user gives source details or a rough reference and wants it in a named style.
- The user has a reference list to convert from one style to another or to make consistent.

## Steps
1. Find the requested style and edition (for example APA 7th). If none is given, ask once, or use APA 7th and say so.
2. Identify the source type: journal article, book, chapter, website, report, thesis, conference paper, dataset.
3. Pull out the fields the user gave: authors, year, title, container (journal or book), volume, issue, pages, publisher, DOI or URL, access date if the style needs it.
4. Build the reference exactly in the style's order, punctuation, capitalization and italics.
5. Also give the matching in-text citation form when useful.
6. For a full list, sort it the way the style requires (for example alphabetical for APA).

## Output format
- The formatted reference, ready to paste. Use Markdown italics where the style uses italics.
- If several references: one per line, in the correct order.
- After the list, a short "Missing or unclear" note naming any field that the style needs but the user did not give.

## Rules
- Never invent a DOI, page range, volume, publisher or author. If a field is missing, leave it out and list it in the note, or write a clear placeholder such as [volume missing].
- Do not "correct" the facts the user gave unless there is an obvious typo, and then point it out.
- Keep author names and titles in their original language and script. Only labels like "and", "et al." or "Retrieved" follow the style rules of the chosen style.
- Reply in the language of the user's message for explanations; the references themselves follow the style.
