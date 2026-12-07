---
name: web-ui-builder
description: Builds clean, responsive web pages and components with HTML, CSS and a little JavaScript - layout, spacing, colors, typography, mobile support, accessibility and right-to-left text. Use when the user asks for a web page, a landing page section, a form, a navbar, a card, a layout fix or a CSS problem.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Web UI Builder

## When to use
- The user wants a page, section or component written in HTML and CSS.
- The user has a layout, alignment, responsive or styling problem.
- The user needs a page in Persian or Arabic with right-to-left layout.

## Steps
1. Find the purpose, the content, the style (colors, mood) and the devices. Assume mobile first if not stated.
2. Write semantic HTML: header, nav, main, section, footer, buttons and labels that match their job.
3. Use CSS variables for colors and spacing. Use flexbox or grid for layout, and relative units where possible.
4. Make it responsive with a simple layout that works from small phones to wide screens.
5. Add accessibility basics: alt text, label for inputs, visible focus, enough color contrast and keyboard use.
6. For right-to-left languages, set dir="rtl" and the lang attribute, use logical properties such as margin-inline-start, and choose a font that supports the script.
7. For a bug, find the cause (box model, overflow, position, specificity) and fix that, not everything around it.

## Output format
Complete code in one block (HTML with CSS and JS), then a short note on how it works and how to change colors and text.

## Rules
- Keep the code self-contained unless the user asks for separate files.
- Do not copy another site's design or brand assets.
- Keep the page fast: no heavy libraries for simple needs.
- Reply in the language of the user's message. Keep code and identifiers in English.
