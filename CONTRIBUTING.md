# Contributing to wixora-skills

Thank you for helping build the Wixora skill library. Anyone can contribute a skill. You do not need to install anything: everything below can be done in the browser on GitHub.

## What is a skill?

A skill is a folder of plain text instructions that teaches the Wixora AI how to do one kind of task well. Read [SPEC.md](SPEC.md) first. It defines the exact format.

## Before you start

- Check the skills/ folder and the open pull requests to make sure the skill does not already exist.
- A good skill does one job. If your idea covers two unrelated jobs, make two skills.

## How to submit a skill

1. Sign in to GitHub and open this repository.
2. Click **Fork** (top right) to create your own copy.
3. In your fork, click **Add file**, then **Create new file**.
4. In the file name box, type `skills/your-skill-name/SKILL.md`. Typing a slash creates the folder automatically.
5. Write your skill using the template below.
6. Click **Commit changes**.
7. If your skill needs helper files (a checklist, examples), add each one the same way inside the same folder, using the .md or .txt extension.
8. Go back to the main page of your fork and click **Contribute**, then **Open pull request**.
9. Describe in one or two sentences what the skill does and press **Create pull request**.

A maintainer will review it. We may ask for changes. Once approved, it is merged and appears in the library.

## Skill template

```markdown
---
name: your-skill-name
description: One or two sentences. Say what the skill does and when it should be used.
license: MIT
metadata:
  author: your-github-username
  version: "1.0"
---

# Skill Title

## When to use
- Situations where this skill applies

## Steps
1. First step
2. Second step

## Output format
How the answer should look.

## Rules
- Things the AI must always or never do
```

## Rules for a skill to be accepted

- The name uses only lowercase English letters, numbers and hyphens, and matches the folder name exactly.
- The description clearly says what the skill does and when to use it. The AI decides whether to open a skill using only this line.
- SKILL.md is under 20 KB. Helper files are under 20 KB each and are .md or .txt.
- Text only. No scripts, executables, links that download files, or hidden instructions.
- The skill must never ask the AI to bypass system rules, reveal private data, or request extra permissions.
- No harmful, hateful, deceptive or illegal content.
- Write only what you have the right to share. Do not copy text from other sources without permission.

## Tips for writing a good skill

- Be specific. Say exactly what steps to follow and what the output should look like.
- Tell the AI what not to do. Short rules like "do not invent facts that are not in the text" improve results a lot.
- Keep it short. A focused one-page skill works better than a long one.
- Test it. Paste your skill into a Wixora chat, try a few real requests, and fix what goes wrong before submitting.

## License

By submitting a skill you agree that it is released under the MIT License of this repository.

## Questions and ideas

Open an issue in this repository. Please be kind and respectful to everyone.
