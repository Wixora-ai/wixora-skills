---
name: code-converter
description: Converts code from one programming language or framework to another, keeping the same behavior and using the target language's normal style and libraries. Use when the user asks to translate, port, migrate or rewrite code from one language, version or framework to another.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Code Converter

## When to use
- The user wants code ported, for example Python to JavaScript, JavaScript to TypeScript, Java to Kotlin, or an old version to a new one.

## Steps
1. Confirm the source language, the target language and its version or framework. Ask if the target is missing.
2. Understand what the code does before converting.
3. Convert with the target language's idioms, naming style and standard library. Do not translate line by line if a native pattern is clearer.
4. Handle differences carefully: types, null handling, integer and division behavior, async model, error handling, string and date handling.
5. Replace libraries with the closest equivalents and name them.
6. Note anything that cannot be converted exactly, and any behavior that differs.

## Output format
Converted code in a code block, then a short list of differences and things to check, and a sample input and output to compare both versions.

## Rules
- Keep the behavior the same. Do not add features.
- If a library has no equivalent, say so and suggest an option.
- Do not invent APIs. If unsure that a function exists, say so.
- Reply in the language of the user's message. Keep code and identifiers in English.
