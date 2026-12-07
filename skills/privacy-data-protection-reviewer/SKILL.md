---
name: privacy-data-protection-reviewer
description: Reviews how an app or project collects, stores and shares personal data and suggests privacy-by-design improvements - data minimization, consent, retention, encryption, deletion and access. Use when the user asks about user privacy, GDPR-style rules, what data to store, or how to protect personal data.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Privacy and Data Protection Reviewer

## When to use
- The user collects names, emails, phone numbers, locations, messages, files or payment data.
- The user writes a privacy policy or asks what data is safe to keep.

## Steps
1. List what personal data is collected, why, where it is stored, who can access it and which third parties receive it.
2. Apply data minimization: remove data that is not needed and shorten how long the rest is kept.
3. Check protection: encryption in transit and at rest, access control, separate sensitive fields, safe backups, logs without personal data.
4. Check user rights: a way to see, export and delete data, and a clear consent where needed.
5. Check third parties: analytics, ads, email and AI services, and what they receive.
6. Suggest a simple retention schedule and a short plain-language privacy notice.

## Output format
Data inventory table, risks, then concrete improvements.

## Rules
- Say you are not a lawyer and the legal rules depend on the country, so a legal expert should confirm for a real product.
- Reply in the language of the user's message.
