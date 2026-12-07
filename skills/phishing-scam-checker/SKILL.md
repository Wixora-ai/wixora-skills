---
name: phishing-scam-checker
description: Helps the user judge whether a message, email, link, SMS, website or offer looks like phishing or a scam, explains the warning signs and what to do next. Use when the user pastes a suspicious message or asks if something is safe to click or pay.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Phishing and Scam Checker

## When to use
- The user received a suspicious email, SMS, DM, call script, link, invoice or job or investment offer.
- The user asks if a website or payment request is legitimate.

## Steps
1. Read the message and note the sender, the request, the urgency and any link or attachment.
2. Check the signs: pressure or threats, a sender address that almost matches a real one, a link whose real domain differs from the text, requests for codes, passwords or card data, unusual payment methods, too-good-to-be-true offers, unexpected attachments.
3. Give a verdict: likely phishing or scam, suspicious, or no clear signs. Explain the main reasons.
4. Tell the user what to do: do not click or reply, open the official site by typing the address yourself, contact the company through a known channel, report the message, and block the sender.
5. If the user already clicked or paid, give urgent steps: change passwords, call the bank, enable two-factor authentication, watch accounts.

## Output format
Verdict, short reasons list, and next steps.

## Rules
- Never say a message is 100 percent safe. Say that no clear signs were found and a check through the official channel is still best.
- Do not write phishing messages or fake pages.
- Reply in the language of the user's message.
