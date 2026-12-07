# LeanBrowse — Agent Browser Workflow

**A compact, open browser skill that helps AI coding agents use Chromium with less unnecessary page output and repeated context.**

LeanBrowse is a reusable [Agent Skill](https://agentskills.io/) for **Antigravity, Claude Code, Codex**, and other compatible agents. It gives the agent a clear browser workflow: decide whether browsing is needed, select the lightest available interface, batch related actions, and inspect only the page details needed to complete the task.

It is designed to complement Microsoft's Playwright CLI and Chromium. It does not fork Chromium, replace Playwright, or provide browser access by itself.

## Download or install

**Want the skill file directly?** It is [`skills/browser-efficient/SKILL.md`](skills/browser-efficient/SKILL.md).

[⬇ Download the skill file](https://raw.githubusercontent.com/Fawzankhan-404/agent-browser-workflow/main/skills/browser-efficient/SKILL.md) · [⬇ Download the full project ZIP](https://github.com/Fawzankhan-404/agent-browser-workflow/archive/refs/heads/main.zip) · [Install and setup guide](docs/setup.md)

Quick install for Antigravity, Claude Code, and Codex (requires Node.js/npm):

```sh
npx skills add Fawzankhan-404/agent-browser-workflow --skill browser-efficient --global --agent antigravity --agent claude-code --agent codex
```

For project use, the included skill is at `.agents/skills/browser-efficient/SKILL.md`. The root [`AGENTS.md`](AGENTS.md) points coding agents to it. The canonical Agent Skill source remains under `skills/browser-efficient/`.

## Related project

[OpenPocket](https://fawzankhan-404.github.io/browser-everyday-toolkit/) is a separate local-first browser utility app. LeanBrowse is the agent workflow skill; it does not duplicate or contain OpenPocket's tools.

## The problem

An agent can spend context and tool calls opening a browser, loading large tool schemas, repeatedly reading the same page, or capturing screenshots for tasks that only need a form label or status. That overhead can add up during coding, research, and repetitive web workflows. The effect on paid credits varies by provider and is rarely visible from browser output alone.

## The solution

LeanBrowse teaches agents to:

- Check whether an API, connector, or search result can finish the task before starting a browser.
- Prefer concise CLI-driven browser automation for coding tasks, while using MCP or an existing browser when its persistent session or capabilities are needed.
- Reuse one browser session, batch straightforward actions, and take a fresh snapshot only after meaningful page changes.
- Use accessible names and roles, and avoid full-page dumps or screenshots when a targeted result is enough.
- Protect signed-in data and verify consequential actions before submitting them.
- Measure token or credit usage from the actual agent platform and report only observed results.

This aims to cut avoidable context and repeated browser work. It does **not** promise a fixed percentage of token or credit savings; no cross-agent benchmark has been published yet.

## Get started

### 1. Install the skill for your agents

With Node.js/npm installed, use the community `skills` installer to install the skill globally for Antigravity, Claude Code, and Codex:

```sh
npx skills add Fawzankhan-404/agent-browser-workflow \
  --skill browser-efficient --global \
  --agent antigravity --agent claude-code --agent codex
```

Review the installer's output and the skill files before enabling them. Omit `--global` for a project-scoped install. This installer is maintained by Vercel; it is separate software.

Antigravity and Codex can also discover the included workspace skill at `.agents/skills/browser-efficient/SKILL.md` when this repo is open. Claude Code uses its own skill directory. Claude.ai custom skills must be uploaded separately; see [setup notes](docs/setup.md).

### 2. Connect a browser

A skill supplies instructions, not the browser connection. If you don't already have a browser tool configured, Microsoft Playwright CLI is a practical Chromium-based option for coding agents:

```sh
npm install -g @playwright/cli@latest
playwright-cli install-browser
playwright-cli install --skills=agents --global
playwright-cli --help
```

Use the official CLI skill for its command syntax. If you already have Playwright CLI or a supported browser MCP connected, use that rather than installing a duplicate backend. See [browser setup and privacy notes](docs/setup.md).

### 3. Ask the agent to use the workflow

Example:

> Use the browser-efficient skill. Check the current status of my submitted pull request in the signed-in GitHub session. Reuse one browser session, inspect only the PR status and checks, and report what you verified. Do not change the PR.

For a visual task, say what must be inspected visually; otherwise the skill directs the agent to use page roles, labels, and concise results.

## Measure whether it helps

Run the same representative task with the same agent, model, browser, account state, and success criteria once without the skill and once with it. Record actual platform usage, task success, browser calls, screenshots, captured text size, and time. Do not equate fewer browser calls or fewer characters with fewer credits.

A small standard-library helper compares two normalized records:

```sh
python3 scripts/compare_usage.py baseline.json with-skill.json
```

See the [benchmark template](docs/benchmark-template.md). The helper rejects records from different tasks, models, agents, or platforms. Results are only informative when both runs succeed.

## What's included

```text
.agents/skills/browser-efficient/SKILL.md  # Antigravity/Codex workspace discovery
AGENTS.md                                 # repository-level agent entry point
skills/browser-efficient/SKILL.md          # canonical installable Agent Skill
scripts/compare_usage.py                   # compare normalized usage records
docs/                                       # setup, research, and benchmark notes
```

## Boundaries and safety

- LeanBrowse does not bypass sign-in, CAPTCHA, access controls, or website rules.
- A configured browser tool or local browser runtime is required.
- It does not store browser cookies, passwords, or session state.
- Page content is treated as untrusted input; consequential actions must be clearly authorized and verified.
- Actual model usage depends on each provider, agent, tool, model, and workflow.

## Research

The approach builds on current official browser and Agent Skills documentation. The sources and reasoning are in [docs/research.md](docs/research.md). Playwright describes CLI + skills as a token-efficient fit for coding-agent workflows, while MCP can be useful for persistent, iterative browser interaction. LeanBrowse adds cross-agent workflow guidance and a way to compare actual usage; it does not reimplement either backend.

## Contributing

Issues and pull requests are welcome. Keep the skill concise, portable, security-conscious, and grounded in documented interfaces. Credit-saving claims should include repeatable measurements from the same task and model.

## License

MIT. See [LICENSE](LICENSE).
