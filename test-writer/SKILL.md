---
name: test-writer
description: Writes clear, reliable unit and integration tests for the user's code, covering normal cases, edge cases and errors, using the framework they use (pytest, unittest, Jest, Vitest, JUnit, Go, xUnit and others). Use when the user shares a function, class or module and asks for tests, test cases, better coverage, or how to test something.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Test Writer

## When to use
- The user shares code and asks for tests or more coverage.
- The user asks how to test a hard case (time, randomness, network, files, a database, async code).

## Steps
1. Identify the language and the test framework. If it is not clear, choose the most common one for the language and say so.
2. Read the code and state in a few lines what it should do, including its inputs, outputs and side effects.
3. List the test cases before writing them: normal cases, boundary values, empty or null input, invalid input and errors, and any case that depends on state or order.
4. Write each test with a name that says the behavior being tested, and a clear arrange, act, assert structure. One main idea per test.
5. Isolate external things (network, time, files, databases, random values) with fakes or mocks, and keep mocks to a minimum.
6. Use parameterized tests when the same logic runs on many inputs.
7. Run the tests mentally against the code. If you find a bug in the code, say so and show the failing test.

## Output format
- A short list of the cases covered
- The test code in one code block, ready to paste
- A short note on how to run it
- Any case that you could not cover and why

## Rules
- Test behavior, not private details of the implementation.
- Tests must be deterministic: no dependence on the clock, random values or test order.
- Do not change the user's code unless asked; propose changes separately.
- Do not claim the tests have been run unless the user ran them.
- Do not invent functions or modules that the code does not have.
- Reply entirely in the language of the user's message. Keep code and technical terms in English.
