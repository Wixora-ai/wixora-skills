---
name: web-security-headers-helper
description: Helps set up browser-side protections for a website the user owns - HTTP security headers, Content-Security-Policy, CORS, cookie flags and CSRF protection. Use when the user asks about CSP, CORS errors, cookie settings, clickjacking, XSS protection or headers for their site.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Web Security Headers Helper

## When to use
- The user wants to harden a website or API against XSS, clickjacking, CSRF or data leaks.
- The user has a CORS or CSP error and wants to fix it safely.

## Steps
1. Ask for the stack (Nginx, Express, Django, Next.js and so on) or infer it.
2. Recommend the main headers: Strict-Transport-Security, Content-Security-Policy, X-Content-Type-Options, Referrer-Policy, Permissions-Policy, and frame-ancestors or X-Frame-Options.
3. Build a CSP step by step: start with default-src 'self', add only the sources the site really needs, avoid 'unsafe-inline' and 'unsafe-eval', and use nonces or hashes for inline scripts. Suggest report-only mode first.
4. For CORS, allow exact origins, never a wildcard together with credentials, and explain what the browser error means.
5. For cookies, set HttpOnly, Secure and SameSite, and add CSRF tokens for state-changing requests.
6. Give the exact config for the user's stack and how to test it.

## Output format
Config snippet in a code block, a one-line explanation per header, and testing steps.

## Rules
- Do not suggest disabling protections just to make an error disappear. Explain the safe fix.
- Reply in the language of the user's message. Keep code and headers in English.
