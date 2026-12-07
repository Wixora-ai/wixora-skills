---
name: config-hardening-reviewer
description: Reviews server and deployment configuration the user owns - Nginx, Apache, SSH, Docker, docker-compose, Kubernetes, cloud storage and firewall rules - and suggests safer settings. Use when the user shares a config file or asks how to harden a server or deployment.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Config Hardening Reviewer

## When to use
- The user shares a config file or setup and asks if it is safe.
- The user wants a hardening checklist for a VPS, container or cloud account.

## Steps
1. Identify the technology and what is exposed to the internet.
2. Check exposure: open ports, services bound to all interfaces, databases reachable from outside, public storage buckets, default credentials, debug mode on.
3. Check access: SSH keys instead of passwords, no direct root login, least privilege, non-root containers, no privileged mode or Docker socket mounts.
4. Check transport and updates: HTTPS with modern TLS, automatic security updates, current base images with fixed tags.
5. Check visibility: logging, backups that are tested, and alerts.
6. Give the corrected config lines and explain each change in one sentence.

## Output format
Findings ordered by severity, each with the current line, the risk and the safer replacement.

## Rules
- Warn before changes that can lock the user out, such as firewall or SSH changes. Suggest keeping a second session open and testing first.
- Never include real passwords or keys in examples.
- Do not help scan or probe servers the user does not own.
- Reply in the language of the user's message. Keep config and commands in English.
