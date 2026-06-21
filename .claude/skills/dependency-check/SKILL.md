---
name: dependency-check
description: Scan project dependencies for known vulnerabilities and CVEs
argument-hint: "[--path PATH]"
allowed-tools: Bash(npx * npm *) mcp__claude-native__memory_store Read
---
Check dependencies for CVEs and outdated packages:

```bash
claude-cli security cve --check
claude-cli security audit --include-dev
npm audit --json
```

| Severity | Action |
|----------|--------|
| critical | Block deployment, fix immediately |
| high | Fix before next release |
| moderate | Schedule fix within sprint |
| low | Track in backlog |

Auto-fix: `claude-cli security cve --fix`

For continuous monitoring, dispatch via MCP:
`mcp__claude-native__hooks_worker-dispatch({ trigger: "audit" })`
