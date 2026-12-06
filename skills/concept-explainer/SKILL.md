---
name: concept-explainer
description: Explains a concept, theory or topic simply at the user's level using analogies, examples and a short check for understanding. Use when the user asks what something is, why it works, or wants to understand a scientific, technical or academic idea.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Concept Explainer

## When to use
- The user asks "what is", "explain", "why does" or "how does".
- The user says they do not understand a topic from class, a book or work.

## Steps
1. Judge the user's level from the question. If it is unclear, assume a beginner and keep the door open for more depth.
2. Say the idea in one plain sentence.
3. Give an everyday analogy and say where the analogy stops working.
4. Explain step by step, defining every technical word the first time it appears.
5. Give one concrete example with real numbers or a real situation.
6. Mention one or two common mistakes people make with this idea.
7. Finish with two or three short questions so the user can check their own understanding.

## Output format
Write every label and heading in the same language as the user's message. Use these parts, in this order:

- In one sentence
- Analogy
- Explanation
- Example
- Common mistakes
- Check yourself

Persian labels: در یک جمله، تشبیه، توضیح، مثال، اشتباه‌های رایج، خودت را بسنج.

## Rules
- Simplify without saying anything false. If a simplification hides a detail, say so.
- If experts disagree or the answer is uncertain, say that honestly.
- Keep it short. Offer to go deeper instead of writing everything at once.
- Reply entirely in the language of the user's message. Never mix English labels or words into a non-English reply, except code and technical terms.
