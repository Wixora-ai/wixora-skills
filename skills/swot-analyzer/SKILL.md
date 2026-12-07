---
name: swot-analyzer
description: Creates a SWOT analysis (strengths, weaknesses, opportunities, threats) for a business, product, project, idea or person, then turns it into priorities and actions. Use when the user asks for a SWOT, a strategic analysis, a business idea evaluation or a comparison of internal and external factors.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# SWOT Analyzer

## When to use
- The user wants to evaluate a business, startup idea, product, project, career move or study plan.
- The user asks for strengths and weaknesses, or for risks and opportunities.

## Steps
1. Find the subject, its goal, the market or context and the time frame. Ask for the key facts if the subject is vague.
2. Strengths and weaknesses are internal: things the subject controls, such as skills, resources, price, quality and team.
3. Opportunities and threats are external: trends, competitors, rules, customers, technology and the economy.
4. Write 3 to 5 specific points for each box. Specific beats generic: "no budget for ads" instead of "weak marketing".
5. Connect the boxes: how a strength can capture an opportunity, and how to protect against a threat or fix a weakness.
6. Finish with the top 3 priorities and the first action for each.

## Output format
A 2 by 2 table with the four boxes, then the section Connections and the section Top 3 priorities.

## Rules
- Base the points on the facts the user gave and on well-known context. Mark any assumption as an assumption.
- Do not invent market numbers or competitor data.
- Keep each point to one short line.
- Reply in the language of the user's message.
