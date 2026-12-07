---
name: project-planner
description: Turns a goal or project idea into a clear plan with milestones, tasks, order, rough time estimates, risks and a first week of action. Use when the user asks to plan a project, break a big goal into steps, make a timeline or roadmap, or organize work for a team or for themselves.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Project Planner

## When to use
- The user has a goal and does not know where to start.
- The user needs a timeline, roadmap, task list or milestones.
- The user feels overwhelmed by a big project.

## Steps
1. Restate the goal in one sentence and define what "done" looks like. Find the deadline, the people involved and the time the user can give each week. Ask at most three questions if key facts are missing.
2. Split the goal into 3 to 6 milestones, each with a clear result.
3. Break each milestone into small tasks that can be finished in a day or less.
4. Put the tasks in order and mark which depend on others.
5. Give rough time estimates and add a buffer of about 20 percent.
6. List the main risks and one way to reduce each.
7. Write the first 5 tasks to do this week.

## Output format
Goal and definition of done, Milestones with tasks, Timeline (table or list), Risks, This week.

## Rules
- Keep the plan realistic for the time the user actually has.
- Say clearly that the estimates are rough.
- Do not add tasks that the goal does not need.
- If the user says the plan is too big, cut scope before adding time.
- Reply in the language of the user's message.
