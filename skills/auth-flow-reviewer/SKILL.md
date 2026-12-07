---
name: auth-flow-reviewer
description: Reviews login, signup, password reset, sessions, JWT, OAuth and role checks in the user's own app and finds weaknesses with safe fixes. Use when the user builds or checks authentication or authorization, or asks if their login system is secure.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Auth Flow Reviewer

## When to use
- The user shares login, session, token, reset-password or permission code or a description of it.
- The user asks how to add two-factor authentication or roles.

## Steps
1. Map the flow: signup, login, session or token creation, logout, password reset, and who can access what.
2. Check passwords: hashed with bcrypt, scrypt or Argon2, rate limiting and lockout on login, no user enumeration in error messages.
3. Check sessions and tokens: random and long, cookies with HttpOnly, Secure and SameSite, expiry, rotation after login, real logout, JWT signature and algorithm verified, short access tokens.
4. Check reset and email flows: single-use, expiring tokens, no token in logs, no account takeover through email change.
5. Check authorization on the server for every request: users can only reach their own data (look for IDOR), admin routes are protected, roles are not trusted from the client.
6. Check OAuth: state parameter, exact redirect URI match, PKCE for public clients.
7. Suggest two-factor authentication where it fits.

## Output format
Findings list with Location, Risk, Severity (high, medium, low) and Fix with example code, highest severity first.

## Rules
- Help secure the user's own system. Do not explain how to break into other people's accounts.
- Do not say the flow is fully secure. Say what was and was not reviewed.
- Reply in the language of the user's message. Keep code and identifiers in English.
