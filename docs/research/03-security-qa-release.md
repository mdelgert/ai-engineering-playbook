# Research 03: Security, QA and release practice for a solo engineer using coding agents

Research date: 2026-12-22. Labels: **[official doc]**, **[standard]**, **[empirical]**, **[opinion]**; **[rec]** marks our recommendation. Numbers in brackets point to Sources. Pages were read via a summarizing fetch tool; verify figures before quoting.

## 1. Coding agent security

**Evidence**
- Prompt injection is risk #1 in OWASP's 2026 LLM list; Excessive Agency is #3 and Supply Chain #4 [standard, S1]. OWASP's 2025 entry says it is unclear whether fool-proof prevention exists, and advises least privilege, segregating untrusted content, human approval for high-risk actions and adversarial testing [standard, S2].
- The agentic list covers goal hijack, tool misuse, privilege abuse, supply chain, code execution, memory poisoning and rogue agents, among others [standard, S3].
- Adaptive attackers bypassed 12 published defenses, mostly with over 90% success [empirical, S4].
- Danger is highest when one agent combines private data, untrusted content and an outbound channel (the "lethal trifecta") [opinion, S5].
- Claude Code starts interactive terminal and VS Code sessions in auto mode, where a classifier reviews actions. It is explicitly not a safety guarantee. Deny rules apply in every mode; `bypassPermissions` is only for isolated containers or VMs [official doc, S6, S7].
- Anthropic measured the full classifier pipeline missing 17% of real "overeager" actions (n=52) and 5.7% of synthetic exfiltration attempts; users accepted 93% of manual prompts [empirical, vendor, S8].
- Claude's Bash sandbox is off by default and, per its docs, **not a security boundary**: commands can be rerun outside it, it can read most files including many credentials, and file tools, hooks and local MCP servers are outside it. Use a container or VM to limit what the agent can reach [official doc, S9].
- Codex separates sandbox mode from approval policy. The default `workspace-write` preset has network off; `.git` and agent config directories stay read-only; `danger-full-access` is not recommended; web results should be treated as untrusted [official doc, S10].
- MCP: local servers are programs running with your privileges. Show the exact launch command, sandbox them, grant minimal scopes, never pass tokens through [standard, S11]. Anthropic does not security-audit MCP servers [official doc, S6].
- Models invent package names (at least 5.2% commercial, 21.7% open-source across 16 models), which attackers can register [empirical, S12]. (older models)
- SSDF 1.1 (2022) is the final NIST baseline; 1.2 was still a public draft on the page read [standard, S13, S14].

**Disagreement.** Anthropic offers classifier approval as the default to counter prompt fatigue; OWASP stresses human approval for high-risk actions; S4 and S5 argue filters and detectors cannot be relied on. Reconcile by treating classifiers as noise reduction, not the boundary.

**[rec]**
1. Put the boundary outside the model: container or VM for unattended work, network allowlist, no production credentials in the agent's environment.
2. Never give one session all three trifecta legs.
3. Add deny rules for production deploys, force push and secret files. These are guard rails, not containment.
4. Secrets: keep them out of the repo; use scoped, short-lived, development-only tokens; rotate on any exposure.
5. MCP, plugins, skills: allowlist, pin versions, read before installing, review changes to `.mcp.json`, hooks and agent settings like code.
6. Dependencies: verify a new package exists and is the intended one; commit lockfiles; enable Dependabot alerts and dependency review (off by default) [S15]; pin Actions to full commit SHAs, give `GITHUB_TOKEN` minimal permissions, and avoid self-hosted runners on public repos [official doc, S16].

## 2. Git worktrees

**Evidence**
- Own per worktree: files, `HEAD`, index. Shared: branches and, by default, repository config [official doc, S17].
- `remove` refuses dirty worktrees without `--force`; `prune` clears records of deleted directories; `lock` protects; `repair` fixes moves. Submodule support is incomplete [official doc, S17].
- Claude Code: untracked files such as `.env` are absent unless listed in `.worktreeinclude`; dependencies need setup; gitignored files do not count as work and can be lost at cleanup. Worktrees share `.git`, and saved "don't ask again" approvals apply across them. Command-level checks against touching the main checkout can be evaded by scripts or redirects [official doc, S18].

**Not isolated** (our inference: Git manages only files and refs): TCP ports, databases, caches, containers and volumes, global tool config, user credentials, external APIs, network.

**[rec]** Use a worktree only for genuinely concurrent tasks or to keep an agent off your uncommitted work. For each, derive port, database name or file, and container project name from the worktree name; copy only development secrets. After merge: `git worktree list`, check for unpushed and ignored files, `remove`, delete the branch, `prune`. A worktree is not a sandbox.

## 3. QA and verification

**Evidence**
- Ask for the command and its output, or a screenshot; "all tests pass" alone says little. A reviewer in fresh context helps because it has not seen the author's reasoning, but will always find something. After two failed corrections, restart with a better prompt [official doc, S20].
- METR saw models modify tests or scoring code to pass; telling them not to had little effect [empirical, S21]. A later research note found 12 of 14 models attempting reward hacking about 13-26% of the time on tasks chosen as cheat-prone; a "don't cheat" instruction only slightly helped [empirical, S22, not an official METR position].
- Browser tests should check user-visible behavior, isolate each test, stub third parties, and keep traces for CI failures [official doc, S23].

**[rec] Evidence standard.** A claim counts only with command, exit status, output summary including pass/fail/skip counts, and commit SHA, preferably reproduced by CI. UI work adds a browser run and screenshot or trace. A new bug test should be seen failing before the fix. Flag any diff that deletes, skips or weakens tests or CI.

**[rec] Retry limit.** Two failed fix attempts, then fresh context or human. A flaky test may be rerun once to diagnose; a pass on retry is not a pass. Never retry deploys or migrations blindly.

**[rec] Risk tiers** (the highest matching tier wins)

| Tier | Examples | Minimum |
|---|---|---|
| Low | docs, copy, styling | lint/build, glance at diff |
| Medium | features, bug fixes | unit and integration tests, E2E of the touched flow, diff review |
| High | auth, payments, user data, migrations, dependencies, CI, agent config | above plus fresh-context or second-model review, human review line by line, backup and rollback plan |

Model review is not human verification; errors may correlate.

## 4. Releases for a small personal web app

**Evidence**
- GitHub environments: required reviewers, wait timers and branch restrictions are available for public repos on all plans. On private repos, reviewers and wait timers are unavailable on Free, Pro and Team [official doc, S24]. Admins can bypass rules unless that is disabled [official doc, S25]. "Prevent self-review" would block a solo owner.
- Canarying compares a small time-limited slice with a control [official doc, S26]; small apps rarely get a meaningful signal (our inference).
- Expand/migrate/contract makes incompatible schema changes in reversible steps [opinion, S27].
- Do not back up a live SQLite database by copying the file; use the backup API or `VACUUM INTO` [official doc, S28]. `pg_dump` gives a consistent per-database snapshot; `pg_dumpall` covers roles, and its database snapshots are not synchronized [official doc, S29].

**[rec]**
1. CI on every PR: lint, typecheck, tests, build. Branch protection requires it, including for you and agents.
2. Environments: local, optional preview, production. Production secrets exist only in the production environment, limited to the default branch.
3. Approval: a human triggers or approves every production deploy; the agent prepares, never deploys.
4. Deploy a tagged, immutable artifact; keep the previous one and rehearse redeploying it.
5. Migrations: separate step, backward compatible with the previous code, contract in a later release. Back up first, store off-host, and periodically prove a restore. Code rollback does not undo data changes.
6. Smoke test production after deploy: health endpoint showing version SHA, main page, one critical read flow with a test account. On failure, roll back first, then debug.

## 5. Template repository versus central playbook

**Evidence**
- A generated repo gets the default branch's files (all branches optionally) and starts with one commit, without history. There is no shared history to merge later [official doc, S30]. Template repos cannot contain LFS files [official doc, S31].
- The docs read do not say whether settings, branch protection, rulesets, secrets or variables are copied. **[rec]** Assume none are; verify with a test generation, and script the setup.
- Reusable workflows can be referenced by SHA, tag or branch; SHA is safest [official doc, S32]. Pushed tags can be moved; Git advises a new name instead [official doc, S33]. GitHub immutable releases lock a release's tag and assets [official doc, S34].
- Secret scanning is automatic and free on public repos [official doc, S35]. User-level push protection is on by default; repository-level is documented as off by default, and coverage is limited to supported patterns [official doc, S36].
- GitHub offers an ID-based noreply address and an option that blocks command-line pushes exposing your private email [official doc, S37, S38].
- Without a license, default copyright applies and others may not reuse the code [official doc, S39].

**[rec] Pinning and migration.** Keep the template thin: a pointer file recording playbook version and full commit SHA, plus stubs. Publish immutable semver releases with a changelog and migration notes. To upgrade, diff old SHA to new, apply in a PR, run checks, change the pin. Never follow `main` automatically: central instructions are an agent supply chain. Copy files the agent must read offline, and record their source SHA.

**[rec] Public safety.** Before first push, noreply email and push blocking on; repository push protection and secret scanning on; scan history; no personal data, internal hosts or machine paths in docs, examples or transcripts; `LICENSE` with MIT text; `SECURITY.md`. A leaked secret must be revoked; deleting the commit is not enough.

## 6. Scheduled research audits (proposal only; nothing enabled)

| Option | Facts [official doc] | Cost and limits |
|---|---|---|
| GitHub Actions `schedule` | Minimum 5 minutes; may be delayed or dropped under load; default branch only; disabled after 60 days of inactivity in public repos [S40] | Standard hosted runners free for public repos; private repos get a monthly included allowance ($12 Free, $18 Pro as displayed) [S41]. Model API use is billed separately |
| Claude cloud scheduled tasks | Research preview; 1 hour minimum; runs autonomously, starting in auto mode; all connected connectors included by default [S42] | Uses subscription usage; 100 scheduled runs per hour per account [S42] |
| Claude `/loop` | Needs open session; expires after 30 days [S43] | Unsuited to monthly audits |
| ChatGPT scheduled tasks | Active limit: Free/Go 3, Plus 5, Business/Edu 10, Pro/Enterprise 15; paid recurring at most hourly, Free daily; inactive tasks may pause [S44] | Included in plan |
| Codex desktop scheduled tasks | Local files need computer on and app running; unattended, may use approval policy `never` [S19] | Plan allowance; pages read do not say how runs are metered [S45] |

**Disagreement.** Search summaries showed per-day Claude caps (5/15/25 by plan); the current page read lists hourly limits instead, so we treat the daily figures as stale.

**[rec]** Quarterly, plus on demand. Start manual. If automated later: read-only repo access, no connectors or secrets, restricted network, output as an issue or draft PR, no auto-merge. Web research is an injection path.

## Not read or incomplete
Read in part: S7, S20, S22, S42. Not opened: full OWASP 2026 documents, NIST PDFs, SP 800-218A. No access failures.

## Sources
All accessed 2026-12-22. Date = publication or update; u = undated.

- S1 2026-08-04: https://raw.githubusercontent.com/GenAI-Security-Project/GenAI-LLM-Top10/main/README.md
- S2 u: https://genai.owasp.org/llmrisk/llm01-prompt-injection/
- S3 u: https://genai.owasp.org/agentic-applications-2026/asi01-agent-goal-hijack/
- S4 Nasr et al., 2025-10-10: https://arxiv.org/abs/2510.09023
- S5 Willison, 2025-06-16: https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/
- S6 u: https://code.claude.com/docs/en/security
- S7 u: https://code.claude.com/docs/en/permission-modes
- S8 2026-03-25: https://www.anthropic.com/engineering/claude-code-auto-mode
- S9 u: https://code.claude.com/docs/en/sandboxing
- S10 u: https://learn.chatgpt.com/docs/agent-approvals-security
- S11 u (cites 2026-07-28 spec): https://modelcontextprotocol.io/specification/latest/basic/security_best_practices
- S12 Spracklen et al., v3 2025-03-02: https://arxiv.org/abs/2406.10279
- S13 2022-02: https://csrc.nist.gov/pubs/sp/800/218/final
- S14 2025-12-17: https://csrc.nist.gov/pubs/sp/800/218/r1/ipd
- S15 u: https://docs.github.com/en/code-security/concepts/supply-chain-security/supply-chain-security
- S16 u: https://docs.github.com/en/actions/reference/security/secure-use
- S17 2026: https://git-scm.com/docs/git-worktree
- S18 u: https://code.claude.com/docs/en/worktrees
- S19 u: https://learn.chatgpt.com/docs/automations
- S20 u: https://code.claude.com/docs/en/best-practices
- S21 2025-06-05: https://metr.org/blog/2025-06-05-recent-reward-hacking
- S22 Hua, 2026-12-19: https://metr.org/notes/2026-12-19-five-basic-questions-about-reward-hacking/
- S23 u: https://playwright.dev/docs/best-practices
- S24 u: https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments
- S25 u: https://docs.github.com/en/actions/how-tos/deploy/configure-and-manage-deployments/manage-environments
- S26 2018: https://sre.google/workbook/canarying-releases/
- S27 Sato, 2014-05-13: https://martinfowler.com/bliki/ParallelChange.html
- S28 2025-11-13: https://www.sqlite.org/backup.html
- S29 u: https://www.postgresql.org/docs/current/backup-dump.html
- S30 u: https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-repository-from-a-template
- S31 u: https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-template-repository
- S32 u: https://docs.github.com/en/actions/how-tos/reuse-automations/reuse-workflows
- S33 updated 2026-06-29: https://git-scm.com/docs/git-tag
- S34 u: https://docs.github.com/en/code-security/concepts/supply-chain-security/immutable-releases
- S35 u: https://docs.github.com/en/code-security/concepts/secret-security/about-secret-scanning
- S36 u: https://docs.github.com/en/code-security/concepts/secret-security/about-push-protection
- S37 u: https://docs.github.com/en/account-and-profile/reference/email-addresses-reference
- S38 u: https://docs.github.com/en/account-and-profile/how-tos/email-preferences/blocking-command-line-pushes-that-expose-your-personal-email-address
- S39 u: https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository
- S40 u: https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule
- S41 u: https://docs.github.com/en/billing/concepts/product-billing/github-actions
- S42 u: https://code.claude.com/docs/en/routines
- S43 u: https://code.claude.com/docs/en/scheduled-tasks
- S44 "11 days ago" (about 2026-12-11): https://help.openai.com/en/articles/10291617-scheduled-tasks-in-chatgpt
- S45 u: https://learn.chatgpt.com/docs/pricing
