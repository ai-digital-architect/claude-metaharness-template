---
name: claude-doctor
description: Run health checks on the Claude installation and fix common issues
argument-hint: "[--fix]"
allowed-tools: Bash(npx *)
---
Run `claude-cli doctor --fix` to diagnose and auto-repair common issues.

Checks: Node.js 20+, npm 9+, git, config validity, daemon status, memory database, API keys, MCP servers, disk space, TypeScript.

Targeted fixes:
- Memory: `claude-cli memory init --force`
- Daemon: `claude-cli daemon start`
- Config: `claude-cli config reset`
