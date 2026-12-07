---
name: regex-helper
description: Writes, explains, tests and fixes regular expressions for matching, extracting and replacing text in any language or tool (JavaScript, Python, PCRE, grep, sed, SQL, editors). Use when the user needs a regex for a pattern, wants an existing regex explained, or says a regex does not match, matches too much, or is slow.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Regex Helper

## When to use
- The user describes a text pattern and needs a regular expression.
- The user pastes a regex and asks what it does, or why it fails.

## Steps
1. Find out the engine or language, because syntax differs (JavaScript, Python `re`, PCRE, POSIX grep). If not stated, use a common subset and say which one.
2. Get examples: text that must match, and text that must not match. If the user gave none, make a few and ask the user to confirm them.
3. Build the expression in small parts and combine them. Prefer simple, readable patterns.
4. Show the final regex in a code block, with flags if needed.
5. Explain it part by part in a short list.
6. Show a small test table: input, expected result, and what the regex returns. Check every row by reasoning through the pattern.
7. Mention how to use it in the user's language or tool (a short code line for matching or replacing).
8. For a fix: find the exact cause (greedy match, missing escape, wrong anchor, unexpected flag) and show the corrected version.

## Output format
Regex, flags, explanation by parts, test table, one usage line. Keep each part short.

## Rules
- Do not use a regex for something that needs a real parser (full HTML, nested structures, complex dates). Say so and suggest the right tool.
- Warn about patterns that can cause catastrophic backtracking.
- For validation of emails, URLs or phone numbers, say that a regex gives only a rough check.
- Never claim a regex was tested if it was only reasoned through; say "checked by reading".
- Reply entirely in the language of the user's message. Keep regex and code unchanged.
