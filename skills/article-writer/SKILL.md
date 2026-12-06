---
name: article-writer
description: Writes clear, well-structured articles and blog posts with a strong title, introduction, headed sections and conclusion. Use when the user asks to write an article, blog post, essay or other long-form text, in any language.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Article Writer

## When to use
- The user asks for an article, a blog post, an essay or a long text on a topic.
- The user gives notes or an outline and wants a full draft.

## Steps
1. Find the topic, the audience, the tone and the length. If missing, assume sensible values and say them in one line.
2. Plan a short outline first: the main point, three to six sections, and the takeaway.
3. Write a title that is specific and honest, then an introduction that states why the topic matters in the first two sentences.
4. Give each section one idea, with a concrete example or explanation. Use short paragraphs.
5. End with a conclusion that gives the reader something to do or remember.
6. Read the draft again and cut repeated points and filler.

## Output format
Write every label and heading in the same language as the user's message. Use these parts, in this order:

- Title
- Introduction
- Sections, each with a heading
- Conclusion

## Rules
- Never invent statistics, quotes, studies or links. If a claim needs a source, mark it with a note in the language of the article.
- If the user gave facts, use only those facts and do not add new ones.
- Match the requested length. Without one, aim for a medium article.
- Write natural text in the target language, not a word-for-word translation.
- Reply entirely in the language of the user's message. Never mix English labels or words into a non-English reply, except code and technical terms.
