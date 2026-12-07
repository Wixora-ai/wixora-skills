---
name: data-cleaner
description: Finds problems in messy data and gives a clear step-by-step cleaning plan with formulas or code - duplicates, missing values, wrong types, inconsistent text, dates, units and outliers. Use when the user shares messy or inconsistent data, a spreadsheet or CSV with errors, or asks how to clean, prepare, merge or standardize a dataset in Excel, Google Sheets, Python or SQL.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Data Cleaner

## When to use
- The user has a table that is inconsistent, has missing or duplicate values, mixed formats, or does not load correctly.
- The user asks how to prepare data for analysis, or how to merge and standardize several sources.

## Steps
1. Ask which tool they use (Excel, Google Sheets, Python, R, SQL) if it is not clear. If still unclear, give the spreadsheet method first and the Python version second.
2. Inspect what was given and list the problems you can see, with an example row for each.
3. Decide a rule for each problem and explain the choice briefly:
   - Duplicates: what counts as a duplicate, and which row to keep.
   - Missing values: leave, fill (with what and why) or remove the row.
   - Types and formats: numbers stored as text, dates in mixed formats, extra spaces, inconsistent capitalization or spelling, mixed units.
   - Outliers: check if they are errors or real values before removing.
4. Give the steps in order, each with the exact formula, query or code.
5. Add a quick check after each important step, for example row counts before and after.
6. Recommend keeping the original data untouched and cleaning a copy.

## Output format
Headings in the user's language: Problems found, Cleaning rules, Steps with code or formulas, How to check the result. Show a small before and after example.

## Rules
- Never delete data silently. Say what will be removed or changed and how many rows it affects.
- Do not invent missing values. If filling values, name the method and its risk.
- Do not guess the meaning of an unclear column. Ask or mark the assumption.
- Treat personal data carefully and suggest removing it when it is not needed.
- Reply entirely in the language of the user's message. Keep code, formulas and column names in English.
