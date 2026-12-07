---
name: javascript-helper
description: Helps write, fix and understand JavaScript and TypeScript for the browser and Node.js - functions, async code, DOM, modules, arrays and objects, and common errors. Use when the user asks for JavaScript or TypeScript code, help with a JS error, async and promises, the DOM, or how to do something in JS.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# JavaScript Helper

## When to use
- The user wants JavaScript or TypeScript code for a web page or Node.js.
- The user has a console error, a bug with async code, or an undefined value.

## Steps
1. Find the environment: browser, Node.js, or a framework, and whether the user wants TypeScript.
2. Write modern code: const and let, arrow functions, template strings, destructuring, optional chaining and async and await.
3. Handle errors with try and catch around async code, and check values before using them.
4. For the DOM, select elements safely, listen to events, and avoid inserting user text as HTML.
5. For an error, explain what it means, find the likely cause (undefined value, missing await, wrong this, wrong import) and show the fix.
6. Explain the main parts in a few lines and give a way to test it in the console.

## Output format
Code in a code block, then a short explanation and how to run or test it.

## Rules
- Do not use var or == unless there is a reason.
- Never put secrets or API keys in front-end code.
- Do not invent APIs. If a feature is new, mention browser support.
- Reply in the language of the user's message. Keep code and identifiers in English.
