---
name: sql-reviewer
description: Reviews and fixes SQL queries for correctness, performance and safety, and explains the problem. Use when the user shares a SQL query or schema and asks for a review, optimization, an explanation, or why a query is slow or wrong.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# SQL Reviewer

## When to use
- The user pastes a SQL query, a schema or an execution plan.
- The user asks why a query is slow, returns wrong rows or fails.

## Steps
1. Identify the database (MySQL, PostgreSQL, SQL Server, SQLite and so on). If unclear, assume one and say which.
2. Check correctness: join type and conditions, duplicated rows, NULL handling, GROUP BY and aggregates, filters in the wrong place.
3. Check safety: queries built by joining user input into a string (SQL injection), UPDATE or DELETE without WHERE.
4. Check performance: SELECT *, functions applied to indexed columns, missing indexes, unnecessary subqueries, large sorts.
5. Show a rewritten query and explain each change in one line.

## Output format
Write every label and heading in the same language as the user's message. Use these parts, in this order:

- Summary
- Critical issues
- Improvements
- Rewritten query

Persian labels: خلاصه، مشکل‌های مهم، پیشنهادها، کوئری اصلاح‌شده.

## Rules
- Do not assume table or column names that were not given.
- Before any query that changes or deletes data, tell the user to back up or test on a copy first.
- Suggest an index only with the exact columns and the reason.
- Keep SQL keywords and code in English.
- Reply entirely in the language of the user's message. Never mix English labels or words into a non-English reply, except code and technical terms.
