---
name: test-gaps
description: Detect missing test coverage and generate test suggestions
argument-hint: "[--path PATH] [--limit N]"
allowed-tools: Bash(npx *) mcp__claude-native__hooks_worker-dispatch Read Grep
---
Find test coverage gaps via CLI:
```bash
claude-cli hooks coverage-gaps --format table --limit 20
claude-cli hooks coverage-route --task "add auth tests"
claude-cli hooks coverage-suggest --path src/
```

Or dispatch the testgaps worker via MCP:
`mcp__claude-native__hooks_worker-dispatch({ trigger: "testgaps" })`

For continuous detection, use `/loop` with the `loop-worker` skill targeting the `testgaps` worker.
