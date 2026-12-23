# Built-in capabilities and integrations

Research date: 2026-12-22. All access dates are 2026-12-22. Source keys like [T1] are listed at the end.

Labels: **[doc]** stated by an official page; **[source]** read in the T3 Code repository (main at `180868a`); **[observed locally]** CLI help or tool listings; **[opinion]** or **[inference]** my judgement. Nothing here was end-to-end tested.

## 1. Headline findings

- **T3 Code has a supported MCP server for outside clients**, and its docs name ChatGPT. It is separate from the tools T3 injects into its own agents. No custom bridge is needed for text chat. [doc T1][source T2]
- **Plan eligibility for ChatGPT custom MCP is contradictory.** One help article says Business and Enterprise/Edu on web only [O1]; OpenAI staff say "all eligible users" without naming plans [O6]. Check your own account first.
- **No page read says custom MCP works in ChatGPT Voice.** Voice supports plugins and connected apps [O2][O3], but custom-server behaviour in Voice is unverified.
- **[opinion]** The playbook should cover only judgement: what to plan by voice, what a handoff must contain, which permission level to grant, how to verify results.

## 2. Built-in: do not rebuild these

### T3 Code (v0.1.17; released 2026-12-19)

- One thread per task, optional per-thread Git worktree, `t3.json` setup/cleanup scripts and worktree defaults. [doc T3][doc T4]
- Permission modes: Supervised, Auto-accept edits, Auto, Full access. **The default for new threads is Full access.** Enforcement differs by provider. [doc T5]
- Delegation across providers, models, worktrees and linked machines; a child never exceeds its parent's mode. Provider-native subagents are shown read-only. [doc T6]
- Diffs, inline review comments, checkpoints/revert, queued messages, goals, built-in browser, PR and issue tools, PR watching. [doc T3][source T2]
- Scheduled tasks (timer or webhook); durable multi-stage Workflows (Labs). [doc T7]
- Cross-thread and cross-machine: linked environments, portable handoffs, moving a thread to another machine. [doc T8]
- Voice dictation into the composer (not a spoken conversation). [doc T9]
- Shared MCP server list for all agents; skills and MCP from each provider's own config. [doc T10]
- Remote access: T3 Connect (managed tunnel), LAN/Tailscale pairing, SSH; web, desktop, mobile. [doc T8]
- Host CLI: `t3 thread start|send|show|list|configure`, `t3 mcp url`, `t3 workflow`. [doc T1][observed locally: t3 v0.1.17]
- Providers include Claude, Codex, Grok Build and others. **T3's "Grok Build" provider runs through the bundled Cursor SDK** and keeps the internal ID `cursor`. [doc T11]

### ChatGPT

- **Voice (GPT-Live)** runs inside a chat, so an existing chat can be continued; transcripts are added after the call. It can use memory, web search and plugins. Approvals must be tapped on screen; spoken approval is not supported. It cannot yet find files in the Library. Usage limits vary by plan (Plus and Pro draw on shared limits). [doc O2]
- **Voice in Projects** (2026-08-07): uses project instructions, sources and recent project chats. **Plugins in Voice** (2026-09-23): web, iOS, Android. [doc O3]
- **Desktop-app Voice** (Plus, Pro, Business, Edu, Enterprise) can start, check and steer separate Codex tasks, under those tasks' permissions; also via Codex on iOS paired to a desktop host. Voice in already-typed tasks is still rolling out. [doc O4]
- **Projects**: own instructions (override global ones), files (Free 5, Go/Plus 25, Pro/Edu/Business/Enterprise 40), default or project-only memory; shared projects are project-only. Existing chats can be moved in (not GPT chats; temporary chats not while temporary). [doc O5]
- **Pinning**: chats and projects can be pinned in the web sidebar (2026-06-18). [doc O3]
- **Memory**: saved memories plus past-chat reference; not every detail is retained. [doc O7]
- **Apps/plugins**: availability varies by app, plan, region and surface; permission settings range from always ask to allow all (where eligible). [doc O8]
- **[opinion]** New chat for a one-off idea; a Project per long-lived codebase; reopen an existing chat to continue one decision thread. Keep the durable record in the repository, not in ChatGPT memory.

### Codex (codex-cli 0.179.0 [observed locally])

- **AGENTS.md**: global plus root-to-working-directory files; `AGENTS.override.md` wins; 32 KiB default cap. [doc O9]
- **Skills** in `.agents/skills` (repo to root) and `~/.agents/skills`; distributable as plugins. [doc O10]
- **Subagents** on by default in local clients; custom agents in `.codex/agents/`; Ultra can delegate proactively. [doc O11]
- **Worktrees** managed by the desktop app, with `.worktreeinclude` and handoff back to Local [doc O12]; CLI `--worktree` [observed locally].
- **Review**: `/review` for local changes, `codex review` non-interactively, `@codex review` on pull requests. [doc O13][observed locally]
- **Cloud**: tasks run while your computer sleeps, with commit/PR from web, mobile, desktop. [doc O14]
- **MCP**: desktop app, CLI and IDE share `config.toml` per host; OAuth supported. [doc O15]
- Local feature flags: hooks, goals, plugins and in-app voice are stable and on. [observed locally]

### Claude Code (2.1.353 [observed locally])

- **CLAUDE.md** and auto memory. **AGENTS.md is read natively** (v2.1.277+) only when no `CLAUDE.md`/`CLAUDE.local.md` exists in the working directory or above; `@AGENTS.md` import shares both. [doc A1]
- **Skills** (Agent Skills standard) in `.claude/skills`, plus bundled ones such as `/code-review`, `/verify`, `/batch`. [doc A2]
- **Subagents** built in and custom. [doc A3] **Worktrees**: `--worktree`, subagent isolation, `.worktreeinclude`. [doc A4]
- **Hooks** for deterministic enforcement. [doc A5] **Plan mode** usually blocks file-tool edits until approval, but shell commands run during planning can still change files. [doc A6]
- **Review**: local `/code-review` on any plan; managed GitHub Code Review is Team/Enterprise only. [doc A7]
- **Cloud sessions** (Pro, Max, Ultra, Team, eligible Enterprise). [doc A8]

**Do not duplicate:** instruction-file loading, subagent orchestration, worktree management, review commands, scheduling, thread messaging, remote access. **[opinion]** For one repo read by both Codex and Claude Code, keep a single `AGENTS.md` and, if a `CLAUDE.md` is needed, have it import that file.

## 3. Integration: ChatGPT to T3 Code

### What T3 exposes

[doc T1][source T2]

- Endpoint `https://<environment-address>/mcp`. Cloud assistants need **T3 Connect** on the environment.
- OAuth authorization code with PKCE S256, Dynamic Client Registration, public client (no secret), protected-resource and authorization-server metadata, RFC 9207 issuer. Redirects must be HTTPS or loopback. No CIMD and no refresh-token grant in the metadata.
- Approval by T3 Connect account, an authorized browser, or a one-time pairing code.
- Access levels: `read-only`, `approval-required` (Supervised), `auto-accept-edits`, `auto`, `full-access`. Read only inspects; higher levels launch, message and stop threads up to that mode. Workflow management and approval-skipping modes need Full access. **Full access also carries settings-write and source-control-write scopes.**
- Sign-ins last 30 days; revoke under Settings, Sharing & access. Admin managed policy can cap modes.
- Outside clients cannot use tools that act as a running thread (`delegate_task`, `create_threads`, `preview_*`, `device_*`, `request_secret`, `html_render`, worktree handoff). Use `t3_thread_launch`, then `t3_thread_wait` / `t3_thread_read`.
- **MCP Events**: poll, stream or HTTPS webhook (leases up to 1 hour, last 1,000 milestones in memory).

Linked environments (agent-to-agent across your machines) and device pairing are different features from outside-agent access; an outside client can reach linked machines through one connection. [doc T1][doc T8]

### What ChatGPT requires

- Public HTTPS endpoint (or Secure MCP Tunnel), streamable HTTP or SSE. [doc O16][doc O17]
- OAuth (CIMD or DCR), none, or mixed; PKCE S256 required; resource metadata. [doc O17][doc O18] T3's metadata matches on paper [inference].
- Writes require confirmation by default; tools without `readOnlyHint` count as writes. A choice can be remembered for one conversation. [doc O17] T3 sets `readOnlyHint`/`destructiveHint` from its tool definitions. [source T2]
- **Plan, developer mode, surface: conflicting.**
  - Help article: custom MCP for Business and Enterprise/Edu on ChatGPT **web only**; Business admins/owners create; Developer Mode not mentioned as required. [doc O1]
  - Staff, 2026-10-01 and 2026-11-07: developer mode no longer required; "all eligible users" (undefined). Users in the same thread report missing options and permission errors. [O6]
  - Pricing page lists "Developer mode (beta)", but plan columns could not be extracted. [O19]
  - Treat Plus/Pro support as **unverified**.

### Setup

1. Update T3 Code. Host must stay awake with the server running (background service if the desktop window may be closed).
2. Sign in and enable T3 Connect (Settings, Sharing & access; headless: `t3 up`). [doc T8]
3. Run "Use T3 Code in another app (MCP)" from the command palette, or `t3 mcp url`. [doc T1]
4. ChatGPT web: Plugins, plus button, **Add custom MCP server**; URL ending `/mcp`; authentication OAuth, no client ID or secret. [doc O17][doc T1] If the option is absent, stop: the account or workspace is not eligible.
5. Approve on the T3 sign-in page and choose **Read only** first.
6. Start a new chat and select the plugin with `@`.

### Smoke test

1. Read: "Use T3 Code to list my projects and latest threads." Names must match the T3 app.
2. Negative: ask it to launch a thread while Read only. It must be refused.
3. Reauthorize as **Supervised**. In a throwaway project: "Launch a thread that replies OK and changes nothing, then wait and read the reply." Expect a ChatGPT confirmation, a visible new thread, and `git status` clean.
4. If a launch reply is lost, list threads by `clientRequestId` before retrying; a blind retry can start duplicate work. [doc T1]
5. Revoke in T3 and confirm the next call fails.
6. Separately try the same read prompt in Voice (web, then phone) and record the result.

**[opinion]** Never grant Full access to a voice or chat planner. Text read by the agent (issues, web pages, thread output) can carry prompt injection into a client that can start coding agents.

## 4. "Grokbot" and other orchestrators

**"Grokbot" is ambiguous.** Official docs describe **Grok Bot**, a cloud agent with its own computer and MCP connectors [doc X1][doc X2]; this is the best match [inference]. It is not (a) grok.com chat connectors [X3], (b) the Grok Build terminal agent [X4], or (c) T3's "Grok Build" provider, which is a coding agent running *inside* T3 [T11]. Confirm which one is meant.

**Grok Bot to T3:** supports Streamable HTTP and OAuth 2.1 with PKCE, DCR or CIMD; the URL must be internet-reachable; `readOnlyHint` is honored for MCP App cards; **MCP Events and webhooks from MCP servers are not yet supported** [doc X1][X5]. T3 accepts "any OAuth-capable MCP client" [T1], but neither vendor names the other. Setup: ask the bot to add the server by URL (forum staff answer [X5]; teams use the connectors page and admin policy [X6]), approve in T3 as Read only, run smoke tests 1 and 2. Auto-review is a model's judgement and members can turn it off outside enforced Enterprise settings [doc X7]; rely on T3's access level as the hard limit.
### Classification

| Path | Class | Auth / transport / permission | Notes and smoke test |
|---|---|---|---|
| ChatGPT web (text) to T3 MCP | **NATIVE** (account eligibility unverified) | OAuth + DCR; HTTPS via T3 Connect; T3 access level plus ChatGPT confirmations | Section 3 |
| ChatGPT Voice to T3 custom MCP | **UNVERIFIED** | Same as above; on-screen approval | Smoke test 6 |
| ChatGPT mobile app to T3 custom MCP | **UNVERIFIED** (help article says web only [O1]) | n/a | Do not design around it |
| Desktop Voice, then Codex task, then T3 MCP | **UNVERIFIED** (both halves native) | `codex mcp add t3 --url ...` then `codex mcp login t3`; localhost OAuth allowed on the host | [inference] Might avoid public exposure and custom-MCP web eligibility. Ask Voice to start a task that lists T3 projects |
| Codex CLI / Claude Code to T3 MCP | **NATIVE** | OAuth, streamable HTTP | `codex mcp add t3 --url <url>`, or `claude mcp add --transport http t3 <url>`; then `mcp login t3`; smoke test 1 |
| claude.ai custom connector to T3 MCP | **NATIVE** (untested) | OAuth; public HTTPS on port 443 [A9] | Claude expects refresh tokens to stay signed in; T3 advertises none, so expect reauthorization |
| Grok Bot to T3 MCP | **NATIVE** on paper, untested | OAuth 2.1 + PKCE/DCR; streamable HTTP | No event push; poll with wait/read |
| grok.com custom connector to T3 MCP | **UNVERIFIED** | "complete any required authentication"; public URL [X3] | OAuth details not stated; try smoke test 1 |
| Grok Build CLI to T3 MCP | **NATIVE** (untested) | `grok mcp add --transport http t3 <url>`; OAuth browser flow [X4] | Authenticate under `/mcps`; smoke test 1 |
| Shell-capable script or agent on the T3 host | **NATIVE** | `t3 thread ...`; local OS access, no OAuth | `t3 thread list` |
| T3 events pushed into ChatGPT | **UNVERIFIED** | MCP Events | ChatGPT docs say live updates need MCP Events [O17]; T3 implements them [T1]; interoperability untested |
| T3 events pushed into Grok Bot | **CUSTOM BRIDGE REQUIRED** | Grok Bot routine webhook [X8] fed by your own forwarder | MCP Events unsupported [X1]; polling is simpler |
| Orchestrator without OAuth/MCP | **CUSTOM BRIDGE REQUIRED** | A host-side wrapper around `t3 thread` | [opinion] Avoid; it creates a new authentication surface |

Not assessed (no claim either way): other orchestrators, GitHub Actions or Slack triggers into T3.

## 5. Gaps and follow-ups

1. Does your ChatGPT plan offer "Add custom MCP server"?
2. Does Voice call custom MCP tools, on web and on phone? Do write confirmations appear?
3. ChatGPT's OAuth flow against T3: not tested; DCR choice and callback unverified.
4. Desktop Voice to Codex to T3 MCP: not tested.
5. Which "Grokbot" is meant.
6. No documentation found for ChatGPT pinned-chat behaviour in Voice beyond CarPlay resuming recent or pinned chats.
7. Not checked: T3 Connect pricing terms, relay data handling, rate limits on `/mcp`.
8. These products change weekly; T3 main already has nightlies past v0.1.17. Recheck before publishing.

## 6. Sources

Web pages other than Markdown files and repository files were read through a fetch tool that summarizes, so wording was not verified verbatim. "Relative" means the page showed only "updated N ago".

**T3 Code** (github.com/pingdotgg/t3code, paths under `blob/main/`; dates are last commit)
- T1 `docs/user/outside-agents.md`, 2026-12-22
- T2 `apps/server/src/auth/McpOAuth.ts`, `apps/server/src/mcp/`, `packages/contracts/src/auth.ts`, snapshot 2026-12-23 UTC
- T3 `docs/user/README.md`, `composer.md`, `diffs.md`, `thread-sidebar.md`, undated
- T4 `docs/user/t3-json.md`, undated
- T5 `docs/user/permission-modes.md`, 2026-12-17
- T6 `docs/user/subagents.md`, 2026-12-12
- T7 `docs/user/workflows.md`, undated
- T8 `docs/user/remote-access.md`, 2026-12-22
- T9 `docs/user/voice-input.md`, 2026-12-21
- T10 `docs/user/tools.md` (2026-12-22), `providers-claude.md` (undated)
- T11 `docs/user/providers-grok.md`, 2026-12-01

**OpenAI**
- O1 https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt (relative: 6 days)
- O2 https://help.openai.com/en/articles/20001274-chatgpt-voice (relative: 8 hours)
- O3 https://help.openai.com/en/articles/6825453-chatgpt-release-notes (entries dated; about the first 190k of 307k characters read)
- O4 https://learn.chatgpt.com/docs/features/voice.md (undated)
- O5 https://help.openai.com/en/articles/10169521-projects-in-chatgpt (relative: 4 days)
- O6 https://community.openai.com/t/developer-mode-missing-from-security-login-on-chatgpt-pro/1402157 (2026-09-30 to 2026-11-07; forum)
- O7 https://help.openai.com/en/articles/8590148-memory-faq (relative: 21 days)
- O8 https://help.openai.com/en/articles/11487775-apps-in-chatgpt (relative: 3 days)
- O9 to O15, under https://learn.chatgpt.com/docs/ (all undated): O9 `agent-configuration/agents-md.md`, O10 `build-skills.md`, O11 `agent-configuration/subagents.md`, O12 `environments/git-worktrees.md`, O13 `code-review.md`, O14 `cloud.md`, O15 `extend/mcp.md`
- O16 https://developers.openai.com/plugins/deploy/connect-chatgpt (undated)
- O17 https://developers.openai.com/api/docs/guides/custom-mcp-server and /developer-mode (same guidance; undated)
- O18 https://developers.openai.com/plugins/build/auth (undated)
- O19 https://chatgpt.com/pricing (undated)

**Anthropic** (undated unless noted)
- A1 to A8, under https://code.claude.com/docs/en/: `memory`, `skills`, `sub-agents`, `worktrees`, `hooks-guide`, `permission-modes`, `code-review`, `claude-code-on-the-web`
- A9 https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp (relative: this week)

**Grok** (undated unless noted)
- X1 https://docs.grok.com/grok-bot/mcp.md
- X2 https://docs.grok.com/grok-bot/overview.md
- X3 https://docs.grok.com/grok/connectors.md
- X4 https://docs.grok.com/build/features/mcp-servers.md
- X5 https://forum.cursor.com/t/grok-bot-remote-mcp-support/177375 (2026-11-05; forum staff)
- X6 https://docs.grok.com/grok/connector-management.md
- X7 https://docs.grok.com/grok-bot/security/approvals-and-auto-review.md
- X8 https://docs.grok.com/grok-bot/routine-triggers.md

**Inaccessible or incomplete**
- help.openai.com was **not** blocked for the pages above.
- https://chatgpt.com/pricing: comparison-table plan columns not extractable.
- https://cursor.com/docs/grok-bot/security and https://docs.x.ai/llms.txt redirected; the second target's index was read, the first target was not.
- Third-party blogs appeared in search results only; none was opened or relied on.

**Local observations (2026-12-22):** `claude` 2.1.353, `codex-cli` 0.179.0, `t3` v0.1.17 help output; T3's internal agent tool listing in a running session. No server, pairing or settings were changed.
