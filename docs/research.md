# Research notes

Reviewed 7 December 2026. Product details can change; confirm the linked vendor documentation before installing or configuring a browser backend.

## Findings

- Microsoft's Playwright documentation describes Playwright MCP as an MCP browser interface that returns structured accessibility snapshots. The same documentation says coding agents may benefit from Playwright CLI plus skills because CLI commands avoid loading large MCP schemas and verbose accessibility trees into model context. It positions MCP for workflows that benefit from persistent state and rich iterative inspection.
- Playwright CLI is a Chromium automation interface with session support and a skill-install command. Use its own current skill and `--help` as the source of truth for command syntax; this project adds workflow guidance rather than reimplementing Playwright.
- Google's Antigravity docs list `.agents/skills/<skill>/SKILL.md` as a skill location and recommend focused skills, concise descriptions, and moving detailed material into references.
- Anthropic documents custom Agent Skills for Claude surfaces, with availability and installation paths varying by surface. Claude Code skills are filesystem-based; skills uploaded to Claude.ai do not automatically sync to Claude Code or the API.
- OpenAI documents skills as directories with a `SKILL.md` and optional references/scripts. Skills guide a workflow; the connected MCP server or browser tool provides live browser actions and access.
- The Vercel `skills` CLI documents installation targets for Antigravity, Claude Code, and Codex. It is a third-party installer; review its output and files before enabling downloaded skills.

## What this means for this project

A new Chromium fork is unnecessary for the goal. This repository uses the existing Playwright CLI/MCP ecosystem and contributes a short vendor-neutral Agent Skill that encourages API-first selection, compact page inspection, batched actions, screenshots only when useful, and honest usage measurement.

This design may reduce avoidable context/tool overhead. It has not yet been benchmarked across agents, so there is no measured savings claim.

## Primary sources

- [Playwright MCP docs](https://playwright.dev/docs/getting-started-mcp)
- [Playwright CLI project](https://github.com/microsoft/playwright-cli)
- [Playwright CLI skill guidance](https://playwright.dev/agent-cli/skills)
- [Antigravity Agent Skills docs](https://antigravity.google/docs/skills/)
- [Claude Agent Skills overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)
- [OpenAI: Build skills](https://developers.openai.com/plugins/build/skills)
- [Vercel skills CLI](https://github.com/vercel-labs/skills)
