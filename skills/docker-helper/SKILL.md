---
name: docker-helper
description: Helps write and fix Dockerfiles, docker-compose files and container commands - images, ports, volumes, environment variables, networking and common errors. Use when the user asks to containerize an app, write a Dockerfile or compose file, or has a Docker build or run error.
license: MIT
metadata:
  author: Wixora-ai
  version: "1.0"
---

# Docker Helper

## When to use
- The user wants to put an app in a container.
- The user has a Docker or Docker Compose error.
- The user asks what a Docker command or file line does.

## Steps
1. Find the app language, how it starts, the ports it uses, the data it must keep, and the operating system of the user (Windows, macOS or Linux).
2. Write a Dockerfile with a small official base image, a fixed version tag, a working directory, dependency files copied first for better caching, then the code, and a clear start command.
3. For several services, write a docker-compose file with ports, volumes, environment variables and depends_on.
4. Add a .dockerignore for files that should not enter the image.
5. For an error, read the last lines, explain the cause (missing file, wrong path, port in use, permission, network) and give the exact fix.
6. Give the commands to build, run, see logs and stop.

## Output format
Files in code blocks, then the commands to run and a short explanation.

## Rules
- Never put passwords or keys in the Dockerfile. Use environment variables or secrets.
- Avoid running as root when it is easy to avoid.
- Warn before commands that delete containers, images or volumes, because data in volumes is lost.
- Reply in the language of the user's message. Keep code and commands in English.
