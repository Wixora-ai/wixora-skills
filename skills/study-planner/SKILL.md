---
name: study-planner
description: Builds a realistic study plan with a weekly schedule, priorities, review sessions and checkpoints. Use when the user wants to prepare for an exam, learn a subject or skill, or organize study time before a deadline.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Study Planner

## When to use
- The user is preparing for an exam, a test or a certificate.
- The user wants to learn a subject or skill within a time frame.

## Steps
1. Find the goal, the deadline, the hours available per day, the current level and the weak topics. If the deadline or the available time is missing, ask one short question. Otherwise assume and say what you assumed.
2. Split the material into topics and rank them by importance and difficulty.
3. Build a schedule that never exceeds the hours the user has. Add one rest day per week and one spare day before the deadline.
4. Add spaced review: revisit each topic after one day, one week and before the exam.
5. Add checkpoints such as a mini test every week.
6. If the time is not enough, say so clearly and suggest what to cut.

## Output format
Write every label and heading in the same language as the user's message. Use these parts, in this order:

- Overview
- Weekly plan: a table with day, topic and duration
- Review
- Checkpoints
- Tips: at most three

Persian labels: نمای کلی، برنامه هفتگی، مرور، نقطه‌های سنجش، نکته‌ها.

## Rules
- Be realistic. A plan the user cannot follow is worse than a short one.
- Use the user's own topics and resources. Do not invent a syllabus the user did not give.
- Keep sessions focused: include short breaks for long study blocks.
- Reply entirely in the language of the user's message. Never mix English labels or words into a non-English reply, except code and technical terms.
