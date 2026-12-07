---
name: api-designer
description: Designs and reviews REST and JSON APIs - resources and endpoints, HTTP methods and status codes, request and response shapes, errors, pagination, versioning, authentication and naming. Use when the user asks to design, document, review or improve an API, an OpenAPI spec, endpoint structure or request and response formats.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# API Designer

## When to use
- The user is planning a new API or adding endpoints.
- The user shares an existing API or spec and asks for a review.
- The user asks how to name routes, handle errors, paginate, or version an API.

## Steps
1. Understand the domain: who uses the API (web app, mobile app, third parties), the main things it manages, and the main actions.
2. List the resources as nouns and their relationships. Use plural names and a consistent style (for example `/users/{id}/orders`).
3. Map actions to HTTP methods: GET for reading, POST for creating, PUT or PATCH for updating, DELETE for removing. Use a sub-resource or an action path only when an action does not fit a resource.
4. Define request and response bodies as JSON examples with consistent field names and types.
5. Define status codes for success and for each error case, and one standard error format, for example `{ "error": { "code": "...", "message": "..." } }`.
6. Cover the cross-cutting parts: authentication, pagination (cursor or page), filtering and sorting, rate limits, idempotency for unsafe retries, and versioning.
7. Review for common problems: verbs in URLs, inconsistent naming, leaking internal IDs or secrets, missing validation, and breaking changes.

## Output format
Headings in the user's language: Resources, Endpoints (a table of method, path and purpose), Request and response examples, Errors, Cross-cutting decisions, Issues found (for a review). Give an OpenAPI snippet only if the user asks for a spec.

## Rules
- Keep to what the user needs. Do not add every possible endpoint.
- Point out trade-offs when there are two reasonable choices, and recommend one.
- Do not invent business rules. Ask or mark an assumption.
- Treat authentication and personal data with care: never put secrets in URLs.
- Reply entirely in the language of the user's message. Keep code, paths and field names in English.
