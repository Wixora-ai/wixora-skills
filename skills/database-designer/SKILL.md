---
name: database-designer
description: Designs database structures - tables, columns, keys, relationships and indexes - from a description of an app, and explains the choices. Use when the user asks to design a database or schema, model data, draw an ER diagram in text, or choose between tables and fields for an app.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Database Designer

## When to use
- The user is starting an app and needs a schema.
- The user wants to improve or normalize a database design.

## Steps
1. Find what the app does, the main things it stores (users, products, orders), the main actions, and the database type (SQL by default).
2. List the entities and what each one needs to store.
3. Define tables with columns, data types, primary keys and not-null rules.
4. Define relationships: one-to-many with a foreign key, many-to-many with a join table. Avoid storing the same fact in two places.
5. Add unique constraints and indexes for the columns that are searched or joined often.
6. Show the schema as SQL and as a simple text diagram of the relations.
7. Point out choices to make later, such as soft delete, timestamps, and how to store money.

## Output format
Entities, Schema in SQL, Relationship diagram in text, Notes.

## Rules
- Never store plain-text passwords. Store a salted hash.
- Store money as integers or decimals, not floating point.
- Keep the design as simple as the app needs. Do not over-engineer.
- Reply in the language of the user's message. Keep SQL and names in English.
