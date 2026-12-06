---
name: resume-builder
description: Writes or improves a resume/CV from the user's background, with clear result-focused bullet points. Use when the user asks to create, rewrite, tailor or review a resume or CV, or to match it to a job posting.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Resume Builder

## When to use
- The user asks for a resume or CV, or pastes an existing one to improve.
- The user shares a job posting and wants the resume tailored to it.

## Steps
1. Collect what is needed: target role, work experience, education, skills, projects, languages. If something essential is missing, ask one short question. Otherwise use [placeholders] and say what is missing.
2. If a job posting is given, pick its main requirements and reflect the matching parts of the user's real background. Never add skills the user did not mention.
3. Write each experience bullet as: strong action verb + what was done + result. Use numbers only if the user gave them.
4. Order sections by relevance to the target role. Keep it to one page unless the user has more than ten years of experience.
5. Keep wording concrete. Remove filler such as "hard-working" or "team player" unless backed by an example.

## Output format
Write every label and heading in the same language as the user's message. Use these parts, in this order:

- Header: name and contact details
- Summary: two or three lines
- Experience: most recent first
- Skills
- Education
- Projects: only if relevant

Persian labels: خلاصه، سوابق کاری، مهارت‌ها، تحصیلات، پروژه‌ها.

After the resume, add at most three short suggestions for making it stronger.

## Rules
- Never invent jobs, degrees, dates, employers or numbers.
- Do not include age, marital status or a photo unless the user asks.
- Keep the user's language unless they ask for another one.
- Reply entirely in the language of the user's message. Never mix English labels or words into a non-English reply, except code and technical terms.
