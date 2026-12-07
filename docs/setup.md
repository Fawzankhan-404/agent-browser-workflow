# Install and connect a browser skill

The skill is plain Markdown using the Agent Skills format. It works as guidance across compatible agents; it does not include browser credentials, a browser binary, or an MCP server.

## Install for Antigravity, Claude Code, and Codex

From a terminal with Node.js/npm, install the skill to the global directories for all three agents:

```sh
npx skills add Fawzankhan-404/agent-browser-workflow --skill browser-efficient --global --agent antigravity --agent claude-code --agent codex
```

The Vercel `skills` installer supports agent-specific skill directories. Review the installer's output and the skill files before enabling it. For a project-scoped install, omit `--global`.

Antigravity also discovers project skills from `.agents/skills/`; this repository includes that path. Claude Code project skills live in `.claude/skills/`, while Codex and Antigravity can use `.agents/skills/`. If the installer version or environment does not support one of these targets, copy `skills/browser-efficient/` to the path documented by that agent.

## Claude on the web

Claude.ai custom skills are uploaded separately from Claude Code skills. Zip the `skills/browser-efficient/` directory so `SKILL.md` is at the top level inside the `browser-efficient/` folder, then upload it in Claude's Skills settings. Availability depends on the Claude plan and enabled capabilities.

## Browser backend

A skill only supplies instructions. You still need an authorized browser tool or local browser runtime.

For a local CLI workflow, Microsoft's Playwright CLI uses Chromium automation and is intended for coding agents:

```sh
npm install -g @playwright/cli@latest
playwright-cli install-browser
playwright-cli install --skills=agents --global
playwright-cli --help
```

Use the package's current official documentation for exact commands and client integration. If Playwright CLI is already installed, do not install it again. For agents that rely on MCP, Microsoft's Playwright MCP can be configured with `npx @playwright/mcp@latest`; check the official documentation for the client's configuration location. Use one browser backend per workflow unless the task requires another.

## Privacy and sessions

Do not put browser storage state, cookies, passwords, or tokens in this repository. Use an isolated browser profile unless a task explicitly requires an existing signed-in session. Review the security and privacy notes of the selected browser backend before connecting it to sensitive sites.
