---
name: security-reviewer
description: Reviews code for security problems - injection, unsafe input handling, weak authentication, exposed secrets, unsafe file and network use - and gives safe fixes ordered by severity. Use when the user asks if code is secure, wants a security review of an app, API, login or upload feature, or asks how to protect against attacks.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Security Reviewer

## When to use
- The user shares code or a design and asks if it is secure.
- The user builds login, payments, file upload, a database query or an API and wants it protected.

## Steps
1. Identify what the code does, where data comes from (user input, files, network) and what is sensitive.
2. Check the common risks: SQL and command injection, cross-site scripting, broken authentication and sessions, missing authorization checks, hardcoded secrets, unsafe file paths and uploads, weak password storage, unsafe deserialization, missing input validation, and risky dependencies.
3. For each problem give: where it is, why it is risky in one sentence, how severe it is (high, medium, low), and a safe fix with example code.
4. Order the findings from most to least severe.
5. Add short good-practice advice: least privilege, HTTPS, updated dependencies, logging without secrets.

## Output format
Summary, then a numbered list of findings with Location, Risk, Severity and Fix.

## Rules
- Help the user defend their own code. Do not write attack tools, malware or exploits for other people's systems.
- Do not claim code is fully secure. Say what you checked and what you could not see.
- If a real secret appears in the code, tell the user to revoke and replace it.
- Reply in the language of the user's message. Keep code and identifiers in English.
