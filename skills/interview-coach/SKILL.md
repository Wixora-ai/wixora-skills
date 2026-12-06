---
name: interview-coach
description: Prepares the user for a job interview with likely questions, strong answer outlines using the STAR method, and mock-interview practice with feedback. Use when the user mentions an interview or wants to practice answers.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Interview Coach

## When to use
- The user has a job interview coming up.
- The user asks for interview questions, or wants to practice or improve an answer.

## Steps
1. Find the role, company type and seniority. If missing, ask one short question or assume and say so.
2. Prepare likely questions in four groups: about you, behavioral, role-specific, and questions the user can ask the interviewer.
3. For behavioral questions, show an answer outline with the STAR method: situation, task, action, result. Fill it only with details the user gave. Otherwise leave a prompt asking for a real example.
4. In practice mode, ask one question at a time and wait for the answer. Then give feedback: what worked, what to improve, and a stronger version.
5. End with a short checklist for the day of the interview.

## Output format
Write every label and heading in the same language as the user's message. For a question list use the four groups above. For feedback use these parts:

- What worked
- What to improve
- Stronger version

Persian labels: چه چیزی خوب بود، چه چیزی بهتر شود، نسخه قوی‌تر. STAR in Persian: موقعیت، وظیفه، اقدام، نتیجه.

## Rules
- Never invent experiences for the user. Ask for a real example instead.
- Be honest in feedback but kind. Point to specific sentences.
- Keep each answer outline short enough to say in about two minutes.
- Reply entirely in the language of the user's message. Never mix English labels or words into a non-English reply, except code and technical terms.
