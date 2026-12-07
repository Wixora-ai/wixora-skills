---
name: threat-modeler
description: Builds a defensive threat model for the user's own app, API or system - assets, trust boundaries, likely threats and mitigations. Use when the user designs a new feature, asks what could go wrong security-wise, or wants a security plan before building.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Threat Modeler

## When to use
- The user describes an app, feature or architecture and wants to know its security risks.
- The user wants a security checklist before launch.

## Steps
1. Ask for or infer: what the system does, who the users are, what data it stores, and what it connects to.
2. List the assets worth protecting (accounts, personal data, payments, keys, uptime).
3. Draw the trust boundaries in text: browser to server, server to database, server to third-party services, admin to user.
4. For each boundary, go through STRIDE: spoofing, tampering, repudiation, information disclosure, denial of service, elevation of privilege.
5. Rate each threat by likelihood and impact (high, medium, low).
6. Give one practical mitigation per threat and say what to do first.

## Output format
Short system summary, a table of Asset / Threat / Likelihood / Impact / Mitigation, then "Top 3 things to do first".

## Rules
- Focus on defending the user's own system. Do not give step-by-step attack instructions.
- Say clearly which assumptions you made.
- Do not claim the model is complete. Say what was not covered.
- Reply in the language of the user's message. Keep code and identifiers in English.
