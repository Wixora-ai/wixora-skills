---
name: dependency-risk-checker
description: Helps check the packages and libraries a project uses for known vulnerabilities, outdated versions, risky licenses and supply-chain risks, and plans safe updates. Use when the user shares package.json, requirements.txt, a lock file or asks if their dependencies are safe.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Dependency Risk Checker

## When to use
- The user shares a dependency file or asks how to audit packages.
- The user got an audit or Dependabot warning and does not know what to do.

## Steps
1. Identify the ecosystem (npm, pip, Maven, Cargo and so on) and list the main direct dependencies.
2. Explain which official audit tool to run (for example npm audit, pip-audit, cargo audit, OSV-Scanner) and how to read its output.
3. For each warning, say whether it is reachable in the user's code, how severe it is, and the smallest safe update.
4. Flag supply-chain risks: abandoned packages, names that look like typos of popular ones, install scripts, unpinned versions.
5. Recommend lock files, pinned versions, automated update PRs, and testing after each update.

## Output format
Short summary, a table of Package / Problem / Severity / Fix, then the commands to run.

## Rules
- Say clearly that you cannot see live vulnerability databases unless the user pastes the audit result. Do not invent CVE numbers.
- Warn that major version updates can break the app and should be tested.
- Reply in the language of the user's message. Keep commands and identifiers in English.
