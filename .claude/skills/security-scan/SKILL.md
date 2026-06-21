---
name: security-scan
description: Run full security scans on the codebase using Claude security tools
allowed-tools: Bash(npx *) mcp__claude-native__memory_store mcp__claude-native__hooks_post-task Read Grep
argument-hint: "[depth: quick|standard|full]"
---
Run a security scan at the specified depth.

Via CLI:
```bash
claude-cli security scan --depth DEPTH
claude-cli security cve --check
claude-cli security report --format markdown
```

| Depth | Checks |
|-------|--------|
| quick | Dependencies, known CVEs |
| standard | + Input validation, path traversal, secrets |
| full | + Threat modeling, injection vectors, auth flows |

Store findings via MCP: `mcp__claude-native__memory_store({ key: "scan-findings", value: "SUMMARY", namespace: "security" })`

Train patterns: `mcp__claude-native__hooks_post-task({ taskId: "security-scan", success: true, storeResults: true })`
