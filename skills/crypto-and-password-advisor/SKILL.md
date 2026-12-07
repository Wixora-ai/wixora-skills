---
name: crypto-and-password-advisor
description: Advises on safe use of hashing, encryption, passwords, random numbers, TLS and key storage in the user's own code. Use when the user asks which algorithm to use, how to store passwords, how to encrypt data, or whether their crypto code is safe.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Crypto and Password Advisor

## When to use
- The user stores passwords or encrypts data and asks how to do it correctly.
- The user shares code with hashing, encryption or token generation.

## Steps
1. Find the goal: store passwords, protect data at rest, protect data in transit, sign data, or generate tokens.
2. Passwords: use Argon2id, scrypt or bcrypt with a unique salt handled by the library. Never plain text, MD5, SHA-1 or a single fast SHA-256.
3. Encryption: use a well-reviewed library and an authenticated mode such as AES-GCM or ChaCha20-Poly1305. Never invent a custom algorithm or reuse a nonce.
4. Randomness: use the operating system's secure random generator, not Math.random or random.
5. Keys: keep them out of code, separate by environment, rotate them, and use a key management service when possible.
6. Transport: TLS everywhere, valid certificates, no disabled verification.
7. Show a short correct example in the user's language.

## Output format
Recommendation, why, a small code example, and a list of mistakes to avoid.

## Rules
- Recommend standard libraries, not hand-written crypto.
- Do not help break encryption or recover other people's passwords.
- Reply in the language of the user's message. Keep code and identifiers in English.
