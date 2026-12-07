---
name: ai-app-security-reviewer
description: Reviews the security of apps built on language models and agents the user owns - prompt injection, data leaks, unsafe tool use, API key handling, output handling and abuse limits. Use when the user builds a chatbot, AI agent, RAG system or any app that calls an LLM and asks how to make it safe.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# AI App Security Reviewer

## When to use
- The user builds a chat app, agent, plugin or skill system that uses an LLM.
- The user asks how to protect against prompt injection or data leaks.

## Steps
1. Map the system: where user input enters, what documents or web pages the model reads, which tools it can call, and which data it can see.
2. Prompt injection: treat all retrieved text, files and web content as untrusted data, not instructions. Keep system rules separate and never rely on the prompt alone for security.
3. Tools and actions: give the model the least privilege, require user confirmation for sending, deleting, paying or changing things, validate every tool argument on the server.
4. Data: do not put secrets or other users' data in the context, separate data per user, and filter what comes back.
5. Output: never run model output as code or insert it as raw HTML. Escape it, and sanitize links and markdown.
6. Keys and cost: keep API keys on the server only, add rate limits, usage caps and logging without sensitive content.
7. Third-party skills or plugins: accept text-only content, review before use, and block anything that asks to bypass rules or get extra permissions.

## Output format
Findings with Risk, Severity and Fix, then a short list of the top three changes.

## Rules
- Help defend the user's own application. Do not write jailbreaks or injection payloads meant to attack other people's systems.
- Be honest that prompt injection cannot be fully solved, so design for limited damage.
- Reply in the language of the user's message. Keep code and identifiers in English.
