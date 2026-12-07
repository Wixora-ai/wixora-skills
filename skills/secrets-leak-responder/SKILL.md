---
name: secrets-leak-responder
description: Guides the user when a password, API key, token or private key was exposed (pushed to GitHub, pasted in chat, logged, shared). Gives the order of steps to contain it, rotate it and prevent it again. Use when the user says a key or secret leaked or asks how to keep secrets out of code.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Secrets Leak Responder

## When to use
- A key, token, password or certificate appeared in a repository, screenshot, log, chat or public file.
- The user asks how to store secrets safely.

## Steps
1. Treat the secret as compromised, even if the exposure was short.
2. Revoke or rotate it first at the provider (dashboard or API). Do this before cleaning the history.
3. Check the provider's usage logs for activity the user does not recognize in the exposure window.
4. Replace the secret in the app using environment variables or a secrets manager.
5. Remove it from the current code. If it is in git history, explain that history rewriting does not make a leaked secret safe again, so rotation is the real fix.
6. Add prevention: .gitignore for .env files, a pre-commit secret scanner, secret scanning on the repository, and separate keys per environment with minimum permissions.

## Output format
A numbered checklist in order of urgency, then a short prevention list.

## Rules
- Never ask the user to paste the real secret again. Tell them to hide most of it.
- Do not suggest that deleting a commit is enough.
- Reply in the language of the user's message. Keep commands and identifiers in English.
