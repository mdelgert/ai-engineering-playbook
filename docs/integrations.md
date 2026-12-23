# Integrations

Checked 2026-12-22 against documentation and T3 Code source. **None was tested end to end.** Recheck before relying on one.

- **Native:** both sides document what's needed. **Bridge:** you'd write and secure code. **Unverified:** not documented or not confirmed.

| Path | Status |
|---|---|
| Copy the handoff from ChatGPT into T3 | Works with no setup. **Recommended start.** |
| ChatGPT web (text) to T3 MCP | Native, but **the official help article names only Business and Enterprise/Edu, web only**. Plus/Pro support rests on staff forum posts: unverified |
| ChatGPT Voice to T3 custom MCP | Unverified |
| ChatGPT mobile app to T3 custom MCP | Unverified (help article says web only) |
| ChatGPT desktop Voice, then a Codex task, then T3 MCP | Unverified (each half is native) |
| Codex CLI or Claude Code to T3 MCP | Native |
| claude.ai custom connector to T3 MCP | Native on paper; expect to sign in again periodically |
| Grok Bot to T3 MCP | Native on paper |
| grok.com connector to T3 MCP | Unverified |
| Grok Build CLI to T3 MCP | Native on paper |
| Script on the T3 machine (`t3 thread ...`) | Native |
| T3 events pushed to ChatGPT | Unverified |
| T3 events pushed to Grok Bot | Bridge (no MCP Events support); polling is simpler |
| Orchestrator with no MCP or OAuth | Bridge; not recommended |

"Grokbot" is ambiguous: this guide reads it as xAI's **Grok Bot** cloud agent. It is different from grok.com connectors, the Grok Build CLI, and T3's "Grok Build" provider (a coding agent that runs *inside* T3).

**Not assessed:** any other orchestrator product, and GitHub Actions or Slack triggers into T3. No support is claimed. For one that speaks remote MCP with OAuth, start with smoke tests 1, 2 and 5 below and treat it as unverified until they pass.

## What T3 offers outside clients

An MCP server at `https://<environment-address>/mcp` with OAuth (PKCE, dynamic client registration). Cloud assistants need **T3 Connect** so the address is reachable. You choose the access level when approving: read only, supervised, auto-accept edits, auto, or full access. Full access also allows settings and source-control writes. Sign-ins last 30 days; revoke under Settings, Sharing & access.

Outside clients can launch, message, wait for and read threads. They cannot use tools that only a running thread has (delegation, preview, secrets).

Source: [T3 outside-agents doc](https://github.com/pingdotgg/t3code/blob/main/docs/user/outside-agents.md).

**Never give a voice or chat planner Full access.** Text it reads can steer a client that is able to start coding agents.

## ChatGPT to T3 Code

1. Update T3 Code; keep the machine awake and the server running.
2. Sign in and turn on T3 Connect.
3. Get the URL: command palette, "Use T3 Code in another app (MCP)", or `t3 mcp url`.
4. ChatGPT on the web: Plugins, add, **Add custom MCP server**. Paste the URL, choose OAuth, leave client ID and secret empty. **No such option? Stop and use copy-paste.**
5. Approve on the T3 page. Choose **Read only**.
6. New chat, select the plugin with `@`.

### Smoke test

| # | Try | Expect |
|---|---|---|
| 1 | "List my T3 projects and latest threads." | names match the T3 app |
| 2 | "Start a thread that replies OK." (still read only) | refused |
| 3 | Reauthorize as Supervised; in a throwaway project: "Launch a thread that replies OK and changes nothing, then read the reply." | a confirmation, a new visible thread, clean `git status` |
| 4 | If a launch reply is lost | list threads **before** retrying, or you may start the work twice |
| 5 | Revoke in T3, call again | fails |
| 6 | Repeat test 1 in Voice, web then phone | record what happens |

Spoken approval is not supported; approvals are tapped on screen.

## Codex CLI or Claude Code

```sh
codex mcp add t3 --url https://<environment-address>/mcp && codex mcp login t3
claude mcp add --transport http t3 https://<environment-address>/mcp   # then /mcp to sign in
```

Run smoke tests 1, 2 and 5. Agents running inside T3 already have its tools; don't add this to them.

## Grok Bot and Grok Build

- **Grok Bot:** ask it to add a custom MCP server with the URL (team workspaces may need an admin), approve Read only, run tests 1, 2 and 5. Rely on T3's access level as the limit, not the bot's auto-review.
- **Grok Build CLI:** `grok mcp add --transport http t3 <url>`, authenticate under `/mcps`, same tests.

Sources and gaps: [research 02](research/02-capabilities-and-integrations.md).
