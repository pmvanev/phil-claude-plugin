# phil-plugin

Portable Claude Code plugin — development standards, rules, skills, and hooks.

## Quickstart

### Option 1: Install from marketplace (no clone needed)

From inside Claude Code:

```
/plugin marketplace add pmvanev/claude-marketplace
/plugin install phil@pmvanev-plugins
```

### Option 2: Install locally from a clone

```bash
git clone git@github.com:pmvanev/phil-claude-plugin.git
```

Then from inside Claude Code:

```
/plugin install --local /path/to/phil-claude-plugin
```

## What's included

Commands, agents, skills and hooks load automatically from the plugin directory — no setup step
needed. **Rules are the exception: a skill or command names the ones it needs and reads them.** See
*Global Development Standards* in `CLAUDE.md` for why.

- **Rules** — agent-instructions, architecture, bash, best-simple-system-for-now, ci-pipelines, ci-runners, claude-md, clean-craftsmanship, coding, continuous-delivery, cpp, definitions, iac, lambda-web-app-speed, llm-inference, modern-software-engineering, performance, python, react, refactoring, refactoring-catalog, security, stories, technical-communication, terraform, test-architecture, test-patterns, testing, typescript, ui, ux, writing, yaml
- **Skills** — `/phil:adversarial-review`, `/phil:ai-eos`, `/phil:autopilot`, `/phil:board-setup`, `/phil:board-snapshot`, `/phil:clean-comments`, `/phil:done`, `/phil:edd`, `/phil:eos`, `/phil:extract-method`, `/phil:groom-issues`, `/phil:groom-fix`, `/phil:groom-set`, `/phil:groom-ask`, `/phil:handoff`, `/phil:harden-instructions` (formerly `/phil:claude-md`), `/phil:humanize-technical-prose`, `/phil:rank-issues`, `/phil:red-team-prose`, `/phil:redesign-tests`, `/phil:refactor`, `/phil:refactor-loop`, `/phil:refactor-tests`, `/phil:resume`, `/phil:retrospect`, `/phil:stack`, `/phil:review-code`, `/phil:review-ci`, `/phil:build-ci`, `/phil:lambda-web-app-speed`, `/phil:nwave-slice-status`, `/phil:nwave-wave-summary`, `/phil:spirit-walk`, `/phil:start`, `/phil:ux-review`, `/phil:work`
- **Knowledge skills** (auto-load on relevance, no command) — `issue-board` (driving GitLab/GitHub issue boards with `glab` and `gh`), `nwave-issue-board` (mapping an nWave feature, slice, and step onto that board)
- **Hooks** — `PreToolUse` test-file write-block for the refactor loop (no-op unless a run is active),
  and a `PreToolUse` check on `AskUserQuestion` that refuses a decision request over 200 words per
  question. The word limit applies in **every** project; the plain-language rule (no file paths or
  bracketed identifiers in the question) applies only where a project opts in with
  `decision-request: strict` in its `CLAUDE.md`.
- **CLAUDE.md** — global development principles
