---
name: chart-interpreter
description: Reads and explains charts, graphs, tables and figures, describes what they show, checks them for misleading design, and suggests better ways to present the data. Use when the user shares or describes a chart, graph, infographic or table and asks what it means, whether it is honest, or how to improve it.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Chart Interpreter

## When to use
- The user shares an image or description of a chart, graph or table and asks what it shows.
- The user asks if a chart is misleading, or how to make a figure for a paper or presentation clearer.

## Steps
1. Identify the chart type, the title, the axes with their units and ranges, the legend, and the data source if shown.
2. State what is being compared and the time or group span.
3. Describe the main pattern in one sentence first (rise, fall, gap, cluster, outlier).
4. Back it with two or three specific values read from the chart. If a value can only be estimated, say "about".
5. Check the design for problems: a truncated or non-zero axis, uneven scales, a cherry-picked time window, 3D effects, a dual axis that suggests a link, missing units, unclear sample size, or colors that hide differences.
6. Say what the chart does not show, and which conclusion it does not support.
7. If the user wants to improve it, suggest a better chart type, the axis choice, labels and a clearer title that states the finding.

## Output format
Headings in the user's language: What it shows, Key details, Possible problems, What it does not show, How to improve it. For a table, reorder or highlight the important rows in a small summary.

## Rules
- Only read what is visible or given. Do not invent values or a source.
- Separate what you see from what you infer.
- Do not claim cause from a trend.
- If the image is unclear or cut off, say what you cannot read.
- Reply entirely in the language of the user's message. Keep numbers, units and labels as they appear.
