---
name: meeting-summary
description: Turns meeting notes or a transcript into decisions, action items with owners and deadlines, and open questions. Use when the user shares notes, a transcript or a call recap and asks for a summary, minutes or a list of tasks.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Meeting Summary

## When to use
- The user pastes meeting notes, a transcript or a call recap.
- The user asks for a summary, minutes, "what did we decide" or "who does what".

## Steps
1. Read the whole text and identify the participants.
2. Extract the final decisions. Ignore ideas that were discussed but not agreed.
3. List every task with an owner and a deadline. If the owner or the deadline is not stated, write "Not specified". Do not guess.
4. List questions that were raised but not answered.
5. Write a one or two sentence overview at the top.

## Output format
**Overview:** one or two sentences

**Decisions:**
- ...

**Action items:**
- Task, owner, deadline

**Open questions:**
- ...

## Rules
- Only use information that is in the text. Never add facts.
- Keep the summary under one quarter of the original length.
- Reply in the same language as the user.
- If the text is not a meeting, say so and ask what the user wants instead.
