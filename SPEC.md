# Wixora Skill Format (v1)

A skill is a folder of plain text instructions that teaches the Wixora AI how to do one specific kind of task well. This document defines the format every skill in this repository must follow.

## Folder layout

```
skills/
└── skill-name/
    ├── SKILL.md        (required)
    └── extra-file.md   (optional helper files)
```

Each skill lives in its own folder under skills/. The folder name must be identical to the skill name.

## SKILL.md

SKILL.md starts with a frontmatter block between two lines of three dashes, followed by the instructions in Markdown.

```markdown
---
name: meeting-summary
description: Summarizes meeting notes into decisions, tasks and deadlines. Use when the user shares meeting notes or a transcript and asks for a summary or action items.
license: MIT
metadata:
  author: your-name
  version: "1.0"
---

# Meeting Summary

## When to use
...

## Steps
...

## Output format
...

## Rules
...
```

## Frontmatter fields

| Field | Required | Rules |
|---|---|---|
| name | Yes | Lowercase English letters, numbers and hyphens only. Maximum 64 characters. Must match the folder name exactly. |
| description | Yes | Maximum 500 characters. Must say what the skill does and when it should be used. |
| license | No | A license identifier such as MIT. |
| metadata | No | May contain author and version. |

The description is the most important line in the file. The AI reads only the name and description to decide whether to open a skill, so it must be specific.

## Limits

- SKILL.md must not exceed 20 KB.
- Each helper file must not exceed 20 KB.
- Helper files must use the .md or .txt extension.

## Text only

Version 1 accepts text files only. Scripts and executable files (for example .py, .js, .sh, .exe) are not allowed and will be rejected. A skill is guidance for the AI. It must never try to bypass system rules or request extra permissions.

## Language

The instructions inside a skill may be written in any language. The name field must always be in English.

## Review

Every skill is checked automatically for the rules above and reviewed by a maintainer before it is merged.
