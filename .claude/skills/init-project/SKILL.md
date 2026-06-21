---
name: init-project
description: Initialize a new Claude project with MCP tools, hooks, and agent configuration
argument-hint: "[--preset standard|minimal|full]"
allowed-tools: Bash(npx *) Read Write Edit
---
Run `claude-cli init --wizard` to set up the project interactively, or `claude-cli init --preset standard` for defaults.

This creates CLAUDE.md, .claude/settings.json, and .claude-native/ config with MCP server registration for the `ruflo` MCP tools.
