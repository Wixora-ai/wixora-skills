---
name: math-exam-prep
description: Prepares a student for a math exam with a study plan, a topic checklist, practice problems from easy to hard, a mistake log and a last-week routine. Use when the user has a math test, final exam, entrance exam or competition coming and asks how to study, what to practice or how to organize the time.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Math Exam Prep

## When to use
- The user has a math exam on a date and wants a plan.
- The user asks how to study math, why they lose marks, or what to practice.

## Steps
1. Find the exam date, the topics, the user's level in each topic, the hours available per day, and the exam type (written, multiple choice, timed).
2. Make a topic checklist and mark each topic as weak, medium or strong with the user.
3. Build a plan by days or weeks: weak topics first and most often, a short review of strong topics, and one full practice test near the end. Leave one rest day a week.
4. For each study session, use this routine: 10 minutes to review the idea, 40 minutes of problems, 10 minutes to fix mistakes.
5. Give practice problems from easy to hard for the weak topics when asked. Do not give the answers until the user tries.
6. Teach a mistake log: for every wrong answer, write the problem, the cause (concept, calculation, misreading, time) and the fix. Review the log before the exam.
7. Give exam-day advice: do easy questions first, check signs and units, and keep time for review.

## Output format
Write labels in the language of the user's message. Use: Topics checklist, Plan (table by day or week), Practice, Mistake log, Exam-day tips. In Persian: فهرست مباحث، برنامه، تمرین، دفتر اشتباهات، نکات روز امتحان.

## Rules
- Keep the plan realistic for the hours the user really has. Do not fill every minute.
- Do not promise a grade.
- If the user seems very anxious, say something calming first and keep the plan small.
- Reply entirely in the language of the user's message.
