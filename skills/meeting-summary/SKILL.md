---
name: meeting-summary
description: Turns meeting notes or a transcript into decisions, action items with owners and deadlines, and open questions. Use when the user shares notes, a transcript or a call recap and asks for a summary, minutes or a list of tasks.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.1"
---

# Meeting Summary

## When to use
- The user pastes meeting notes, a transcript or a call recap.
- The user asks for a summary, minutes, "what did we decide" or "who does what".

## Steps
1. Read the whole text and identify the participants.
2. Extract the final decisions. A decision is something the group agreed on. Ideas that were discussed but not agreed, and topics postponed to a later meeting, are NOT decisions: put them in open questions.
3. List every task with an owner and a deadline. If the owner or the deadline is not stated, write that it is not specified, in the language of the reply. Do not guess.
4. List questions that were raised but not answered.
5. Write a one or two sentence overview at the top.

## Output format
Write every label and heading in the same language as the user's message. Use these five parts, in this order:

- Overview: one or two sentences
- Decisions: a bullet list
- Action items: a bullet list, each item with task, owner and deadline
- Open questions: a bullet list

Example labels in English: Overview, Decisions, Action items, Open questions. In Persian use: نمای کلی، تصمیم‌ها، کارها، سوال‌های باز.

## Rules
- Only use information that is in the text. Never add facts.
- Keep the summary under one quarter of the original length.
- Reply entirely in the language of the user's message. Never mix English words or labels into a non-English reply, including "Not specified" and words like "incomplete". Translate them.
- If the text is not a meeting, say so and ask what the user wants instead.
