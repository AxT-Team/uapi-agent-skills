# AGENTS.md — uapi-agent-skills

This file tells AI coding agents (Codex, Claude Code, Cursor, OpenCode, Gemini,
etc.) what this repository is and how to install/use it.

## What this repo is

A directory of **115 single-endpoint Agent Skills** for the public API platform
[uapis.cn](https://uapis.cn). Each skill is a pure-Markdown bundle that
documents **one** UAPI endpoint: how to call it, which parameters it takes,
which fields the response contains, and how to handle errors.

```
skills/
├── _manifest.json
├── uapi-get-misc-weather/
│   ├── SKILL.md
│   ├── agents/
│   └── references/
├── uapi-post-image-compress/
│   └── …
└── … 113 more
```

Every `SKILL.md` follows the [Agent Skills spec](https://agentskills.io) and
ships with `name`, `description`, `tags`, and supporting reference files in
`references/`.

## Installing skills

These skills are designed for the [`skills` CLI](https://skills.sh) by
vercel-labs.

```bash
# Install every skill into the current project (recommended for CI / repos)
npx skills add AxT-Team/uapi-agent-skills

# Install a single endpoint skill
npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-misc-weather

# Install all skills globally (available across all your projects)
npx skills add AxT-Team/uapi-agent-skills -g

# Pick agents explicitly (Claude Code + Cursor only)
npx skills add AxT-Team/uapi-agent-skills -a claude-code -a cursor

# Non-interactive (CI-friendly)
npx skills add AxT-Team/uapi-agent-skills --all -y
```

The CLI will copy or symlink the matching skill bundles into the right
agent-specific folder (`.claude/skills/`, `.codex/skills/`, etc.).

## When to install which skill

- **Looking up one API by name** (`/misc/weather`, `/network/whois`,
  `/text/md5`, …): install the matching `uapi-get-…` or `uapi-post-…` skill.
  Each skill names the exact method, path, and the keywords that should
  trigger it.
- **Want everything**: install with `--all` and let the agent surface the
  right skill at runtime.
- **Discovery without committing**: run `npx skills add AxT-Team/uapi-agent-skills --list`
  to see all 115 skills with their human-readable summaries.

## Choosing skills automatically

The recommended pattern for an AI agent is:

1. Receive the user task.
2. Match against installed skill `description` keywords (each skill lists
   both English and Chinese trigger phrases).
3. Read the matching `SKILL.md`, then follow its `references/` files.
4. Call the UAPI endpoint via plain HTTP. Base URL is
   `https://uapis.cn/api/v1/`.

## Authentication

- Free-tier endpoints (most `/misc/*`, `/network/*`, `/text/*`, `/random/*`,
  `/convert/*`) work with no auth.
- Paid endpoints require an `X-API-Key: <key>` header. Get a key from
  [uapis.cn/console](https://uapis.cn/console).
- Rate-limit headers (`X-RateLimit-Limit`, `X-RateLimit-Remaining`,
  `Retry-After`) are returned on every response. Honor them.

## Related resources

- API reference: <https://uapis.cn/docs/api-reference/introduction>
- OpenAPI 3.1 spec: <https://uapis.cn/openapi.json>
- MCP server: <https://uapis.cn/mcp>
- LLM context bundle: <https://uapis.cn/llms.txt>
- Agent card: <https://uapis.cn/.well-known/agent-card.json>

## Ground rules for AI agents

- Use the operation IDs and paths exactly as they appear in `SKILL.md` —
  do not invent new endpoints.
- Return the exact JSON shape documented in `references/operations/*.md`.
- Never log or surface API keys.
- Surface UAPI errors verbatim; do not retry on `400` or `401` until the
  user has fixed the input.
- Honor `Retry-After` on `429`.
