# wixora-skills

Open-source library of ready-made skills for the [Wixora](https://github.com/Wixora-ai) AI chat app.

## What is a skill?

A skill is a small folder of plain text instructions that teaches the AI how to do one kind of task well, for example summarizing a meeting, reviewing code, or writing a formal email. Skills are just text, so they are safe, easy to read, and easy to share.

## How it works

1. Each skill lives in its own folder inside `skills/`.
2. Every skill has a `SKILL.md` file with a short name and description at the top, followed by the instructions.
3. The AI only reads the name and description at first. If a request matches a skill, it opens the full instructions and follows them.

Skills support inside the Wixora app is being built. This repository is where the skills live.

## Repository layout

```
wixora-skills/
├── README.md
├── SPEC.md           (the skill format)
├── CONTRIBUTING.md   (how to submit a skill)
├── LICENSE
└── skills/
    └── skill-name/
        ├── SKILL.md
        └── extra-file.md
```

## Create or contribute a skill

- Read [SPEC.md](SPEC.md) to learn the exact format.
- Read [CONTRIBUTING.md](CONTRIBUTING.md) for the step-by-step submission guide. Everything can be done in the browser.

## Available skills

The first skills are coming soon.

## License

MIT. See [LICENSE](LICENSE).
