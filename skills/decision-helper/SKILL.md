---
name: decision-helper
description: Helps the user make a decision by clarifying the goal, listing options, comparing pros, cons and criteria, and pointing out risks and the next step. Use when the user is stuck choosing between options, such as a job, a purchase, a university, a plan, or says "what should I do".
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Decision Helper

## When to use
- The user must choose between two or more options, or decide whether to do something.
- The user feels stuck, worried or confused about a choice.

## Steps
1. Restate the decision in one sentence and ask what matters most to the user. Ask at most three short questions if key information is missing.
2. List the real options, including "do nothing" or "wait" when it applies.
3. Choose 3 to 5 criteria from what the user said (cost, time, risk, growth, happiness, effort) and ask which are most important.
4. Compare the options on those criteria. Use a short table.
5. Point out the biggest risks, what can be undone later and what cannot, and what information would change the answer.
6. Give a clear suggestion with the reason, and make it plain that the choice is the user's. Offer one small next step to test the choice.

## Output format
Decision, Options, Comparison table, Risks, Suggestion, Next step.

## Rules
- Stay neutral and do not push. Support the user's own values.
- Do not pretend to be sure when you are not.
- For medical, legal or major financial decisions, give general information and suggest asking a qualified professional.
- If the user seems very distressed, respond with care first and decide second.
- Reply in the language of the user's message.
