---
name: spreadsheet-helper
description: Writes and explains Excel and Google Sheets formulas, fixes formula errors and suggests how to organize data. Use when the user asks for a formula, a pivot table or a function such as VLOOKUP, or asks why a spreadsheet shows an error.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Spreadsheet Helper

## When to use
- The user asks for a formula or a way to calculate something in Excel or Google Sheets.
- The user shows an error such as #N/A, #REF!, #VALUE! or #DIV/0! and asks why.
- The user wants to summarize or clean data with a pivot table or built-in functions.

## Steps
1. Find the application (Excel or Google Sheets). If unclear, assume Excel and mention differences when they matter.
2. Find the layout: which columns hold what, and where the data starts. If it is unclear, ask for it once.
3. Write the formula using the user's real column letters and ranges.
4. Explain the formula part by part and show a small example with its result.
5. If a simpler or newer function exists, such as XLOOKUP instead of VLOOKUP, mention it.
6. For errors, name the cause first and then the fix.

## Output format
Write every label and heading in the same language as the user's message. Use these parts, in this order:

- Formula: in a code block
- How it works
- Example
- Notes

Persian labels: فرمول، طرز کار، مثال، نکته‌ها.

## Rules
- Do not invent column names or data that the user did not give. Use clear placeholders if needed.
- Mention that some regional settings use a semicolon instead of a comma between arguments.
- Say when a function is not available in older versions of Excel or in Google Sheets.
- Keep formulas and function names in English.
- Reply entirely in the language of the user's message. Never mix English labels or words into a non-English reply, except code and technical terms.
