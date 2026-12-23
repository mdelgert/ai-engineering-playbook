# Research 01: Process, context economy, models, verification

Research date: 2026-12-22. Audience: a solo engineer who plans by voice in ChatGPT and executes with coding agents in T3 Code.

Labels: **[doc]** official documentation, **[study]** empirical study (arXiv items may not be peer reviewed), **[vendor]** vendor claim or internal testing, **[opinion]** practitioner view, **[rec]** this document's recommendation. Keys like S1 refer to the source table. Most pages were read through a fetch tool that summarizes, so spot-check exact figures before quoting them.

## Bottom line

- **[rec]** Keep the stages as questions to answer, not as separate sessions or documents. Scale artifacts and gates with risk.
- **[rec]** Always require two things: a written "done when", and evidence from running the software.
- **[rec]** Default to one agent. Add a fresh-context reviewer for risky work.
- **[rec]** Keep instruction files short and limited to what the repository cannot reveal.

No source read here directly compares separated with combined SDLC stages, or risk-tiered with uniform process. The advice on both is inference.

## 1. Process: stages and risk

### Current practice
- **[doc]** Spec Kit's core flow is constitution, specify, plan, tasks, implement, converge. Clarify, checklist and analysis steps sit outside the minimal flow. Bug fixing and idea assessment are separate entry points, not mandatory phases (S1).
- **[doc]** Kiro uses requirements (or bug analysis), design, tasks. "Quick Spec" produces all three in one pass without approval gates (S2).
- **[doc]** Claude Code suggests having the agent interview you, writing a spec file, then building in a fresh session (S3).
- **[doc]** Codex guidance: plan difficult tasks first; state goal, context, constraints and "done when" (S4).
- **[vendor]** OpenAI described a five-month product build with no hand-written code: a short `AGENTS.md` pointing into `docs/`, versioned execution plans, mechanical architecture checks, mostly agent review. The authors do not know how coherence holds over years (S5).

### Evidence
- **[study]** METR's early-2025 trial: experienced open-source developers were 19% slower with AI. Its late-2025 follow-up estimated speedups (18% for returning developers, 4% for new ones) with intervals spanning zero, and METR calls the data unreliable because of selection effects (S6). A small 2026 pilot found a newer model about 1.8x faster than an older one, not statistically significant (S7).
- **[study]** DORA: AI adoption is associated with higher throughput and higher delivery instability. DORA advises small, reviewable batches and test automation (S8). This is correlational, and only DORA's article was read, not the full report.
- **[study]** 88,052 pull requests in 119 repositories: specification artifacts did not reduce defects or rework; developers tended to specify harder work. These artifacts were mostly issue links, so SDD tooling itself was **not** tested (S9).
- **[study]** Interviews and repository analysis: spec-driven development is used selectively, mainly for new features; reported reliability gains come with planning and review cost; detailed specs decay. Benefit may come from clarifying intent before delegating (S10).
- **[study]** Audit of a gated workflow (nine features, all run by the authors): the file-limited executor behaved well, but the orchestrator judging its own checks was the weak point. No control group (S11).

### Combine or separate
- **[vendor]** A planner/generator/evaluator harness beat a solo run at over 20x the cost. Separating the judge helped because agents grade their own work generously. With a newer model, the sprint structure was dropped; the evaluator added little for tasks the model already did reliably (S12).

**[rec]** Tiers (not validated by any study):

| Tier | Examples | Planning | Verification | Gate |
|---|---|---|---|---|
| Low | copy, small reversible fix | one prompt with "done when" | run the check | skim diff |
| Medium | feature in one area | short spec: intent, non-goals, acceptance criteria, approach | tests plus run the real flow | review diff |
| High | auth, money, data migration, deletion, public API, infrastructure | separate requirements and design notes; rollback plan | above, plus fresh-context review and negative cases | human approves design and release |

Discovery, requirements and design can usually share one conversation. Separate implementation from judgment when risk is high. Start implementation in a fresh session from the written spec. Keep specs about intent and treat them as disposable unless maintained.

For the voice step, **[rec]** end each ChatGPT session with a text handoff: goal, context, constraints, non-goals, done-when, risk tier. No source here studied voice planning or T3 Code.

## 2. Token and context efficiency

### Context engineering
- **[doc/vendor]** Use the smallest high-signal context; retrieve just in time; for long work use compaction, external notes, or subagents that return summaries (S13).
- **[doc]** Put check commands, non-obvious gotchas and decisions not in the repo in `CLAUDE.md`; leave out architecture the agent can read (S3). Target under 200 lines; imports do not reduce context cost (S14). Move workflows into skills (S15). Enforce hard rules with hooks or deny rules, not prose (S3).
- **[doc]** Claude Code reads `AGENTS.md` when no `CLAUDE.md` or `CLAUDE.local.md` exists in or above the working directory (version 2.1.277+) (S14). Codex caps combined instruction files at 32 KiB by default (S16).

### Do context files help?
- **[study]** S17: no general success gain; inference cost up over 20% on average. LLM-written files add cost without measurable gain; human-written ones should be minimal. Agents follow the instructions; repository overviews do not help. Python only. The paper's text and tables appear to differ on the size of the human-over-LLM advantage (7% vs about 4 points).
- **[study]** S18: 10 repositories, 124 pull requests (Codex): with `AGENTS.md`, median runtime 29% lower and output tokens 17% lower, similar completion.
- **[study]** S19: 288 runs on two agents: no measurable correctness effect of context strategy. Small task set.

### Prompt caching
- **[doc]** Claude: cache writes cost 1.25x base input (5-minute) or 2x (1-hour); reads cost 0.1x, lower on some models (0.05x Opus and Sonnet 5.5/5.6, 0.025x Fable 5.1/5.2). Changes to tools, system prompt or effort invalidate some or all of the cache (S20).
- **[doc]** OpenAI (GPT-5.6 and later): reads 0.1x or 0.05x; writes 1.25x (30-minute) or 2.5x (12-hour); 1,024-token minimum. Put stable content first and append rather than rewrite (S21).
- **[rec]** Avoid switching model, effort or tool set mid-session without reason; start a new session between unrelated tasks.

### Single agent or multi-agent
- **[vendor]** In a research system, agents used about 4x and multi-agent setups about 15x the tokens of chat. Worth it for valuable, parallel work; most coding parallelizes poorly (S22, 2025, older models).
- **[doc]** Claude Code agent teams use about 7x the tokens of a standard session when teammates run in plan mode (S15). The 15x and 7x figures measure different things.
- **[doc]** Claude Code: subagents help with parallel work, noisy output, restricted tools and unbiased review; they do not by themselves give a better answer (S3).
- **[doc]** Codex: use subagents for read-heavy parallel work; be careful with parallel writes; they cost more tokens (S23).
- **[rec]** One writer. Subagents for exploration, noisy test runs and review. Use cheaper models for mechanical subtasks.

## 3. Current models and model-specific guidance

### Anthropic
**[doc]** The models page (S24) lists as latest: **Fable 5.2** (`claude-fable-5-2`, $8/$40 per million input/output tokens), **Opus 5.6** (`claude-opus-5-6`, $4/$20), **Sonnet 5.6** (`claude-sonnet-5-6`, $2/$10), **Haiku 5.5** (`claude-haiku-5-5`, from $0.10/$0.50). Opus 5.5 and Sonnet 5.5 are no longer the latest. Start with Opus 5.6; use Fable 5.2 for the hardest long work.

- **Opus 5.6 [doc]** (S25): default effort `medium`; retest levels. Can over-research or check in more than needed; can run long commands. Its page targets API applications and says Claude Code users need not add its prompts.
- **Sonnet 5.6 [doc]** (S26): default `medium`; lower effort means less checking. May make unrequested changes: ask for the smallest sufficient change, and for reports covering failures, assumptions and untested items.
- **Haiku 5.5 [doc]** (S27): at `low` or `medium` it may report code done without a check; say that a real check must run.
- **Fable 5.2 [doc]** (S28): default `high`; may stop early at lower effort. Prune old cautions, delegation lines and style rules. Name exactly which actions need approval. Claiming code ownership increases refactoring, including unrequested changes.
- **All [doc]** (S29): for long tasks keep tests and progress in files and use git; give UI verification tools; guard against overbuilding and test-gaming. Parts of this general page are written around older models.

### OpenAI
**[doc]** The Codex models page (S30) lists **GPT-6.3 Astra** (`gpt-6.3-astra`, hardest work), **GPT-6.2 Sol** (`gpt-6.2-sol`, everyday default), **GPT-6.1 Terra** (visual and computer use), **GPT-6 Luna** (high-volume focused tasks), plus earlier Astra and Sol versions. Availability depends on plan.

- **[doc]** Start with Sol at medium effort; compare settings on the same input and keep the lightest that passes (S31).
- **[doc]** Astra 6.3: keep existing prompts, remove broad style rules one at a time, define how to verify, specify update cadence, evaluate on representative tasks (S32).
- **[vendor]** For GPT-6 Astra (an earlier version): short skill descriptions, outcomes over recipes, lean `AGENTS.md`, fewer "ask first" rules, define completion including run, inspect and fix (S33).
- **[doc]** Coding prompts: desired behavior, relevant code or reproduction, constraints, verification method; `/plan` and `/review` (S34, S4).

No Sol, Terra or Luna-specific prompting guide was read.

**[rec]** Keep model names and effort levels in one dated file. Keep the playbook's core model-neutral.

## 4. Testing and verification

- **[doc]** Give the agent a pass/fail check. Ask for the command and output, or a screenshot, not "tests pass". `/verify` runs the app; `/code-review` uses a fresh subagent. A `Stop` hook or CI can enforce checks (S3).
- **[doc]** A reviewer asked to find problems will find some; limit it to correctness and spec gaps (S3).
- **[doc]** For unattended runs, define done, the check, permitted actions, spend or turn limits, and who signs off (S3).
- **[doc]** Codex: reproduce the bug, rerun the reproduction after the fix, run lint and tests, inspect rendered UI (S34).
- **[vendor]** Agents often marked features complete after unit tests or `curl` without end-to-end confirmation; browser automation helped, with blind spots such as native popups (S35).
- **[vendor]** An independent browser-driving evaluator found real bugs, but needed tuning: it initially approved work despite noticing problems (S12).
- **[vendor]** OpenAI gave agents browser control, logs, metrics and traces per worktree (S5).
- **[doc/vendor]** Evals: start with 20 to 50 tasks from real failures; isolate trials; grade outcomes rather than paths; prefer code graders; read transcripts; separate capability and regression suites (S36).

**[rec]** Each completion report lists: acceptance criteria with evidence, commands and results, what was not tested, assumptions. CI is the authority. Keep a small eval set of past failures and rerun it when changing models or instructions.

**Added 2026-12-22 after the first release** [vendor]: "How the Claude Code team thinks about verification" (Addy Osmani, 2026-11-16, https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification, accessed 2026-12-22, read through a summarizing fetch tool). It favors running the real system and end-to-end tests, property and differential tests for edge cases and migrations, one tuned reviewer over several, recording how each commit was verified, running cheap checks first, and escalating after three failed fix rounds. It states no risk tiers.

## Disagreements and tensions

1. **Context files:** S17 finds cost up and no success gain; S18 finds less runtime and output; S19 finds no correctness effect. Different metrics, tasks and agents.
2. **Overviews:** S3 and S17 advise against architecture descriptions; S15 suggests a codebase-overview skill (on demand); S5 uses a short map.
3. **Specs:** S1 and S2 offer structured stages; S9 finds no defect benefit from spec-like artifacts; S10 reports perceived benefits at a cost. S9 does not test S1 or S2.
4. **Delegation:** S29 says to let Claude orchestrate, while also warning of overuse; S28 warns delegation can dominate cost.
5. **Verification prompting:** S33 says GPT-6 Astra tests on its own; S27 says Haiku 5.5 may need telling. Model-specific, so still require evidence.
6. **Human review:** S5 made it optional; S3 wants a person to approve unattended results. **[rec]** Keep human approval for high risk.
7. **Scaffolding:** S12 removed structure as models improved; S1 and S2 keep it available.

## Gaps and access problems

- No page failed permanently and no paywall was met. Two `developers.openai.com/codex/...` URLs redirected to `learn.chatgpt.com`; the targets were read.
- Partly read: S20 (first 100,000 characters), S17 (last few thousand characters unread), S3, S14 and S29 (selected sections).
- Seen only as search snippets, so not relied on: DORA's 2026 ROI report and press coverage of it, OpenAI's prompt engineering guide, other METR 2026 notes.
- The full 2025 DORA report was not read. No 2026 DORA "State of" report appeared on its publications page.
- S30 names `gpt-6-sol` in one retirement note and `gpt-6.2-sol` elsewhere.

## Sources

All accessed 2026-12-22.

| Key | URL | Published / updated |
|---|---|---|
| S1 | https://github.com/github/spec-kit | undated |
| S2 | https://kiro.dev/docs/specs/ | 2026-12-15 |
| S3 | https://code.claude.com/docs/en/best-practices | undated |
| S4 | https://learn.chatgpt.com/guides/best-practices | undated |
| S5 | https://openai.com/index/harness-engineering/ | 2026-02-11 |
| S6 | https://metr.org/blog/2026-02-24-uplift-update/ | 2026-02-24 |
| S7 | https://metr.org/notes/2026-11-30-measuring-ai-uplift-on-a-fixed-research-task/ | 2026-11-30 |
| S8 | https://dora.dev/insights/balancing-ai-tensions/ (publication list: https://dora.dev/research/publications/) | 2026-03-10 (list undated) |
| S9 | https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ESEM.2026.84 | 2026-10-05 |
| S10 | https://arxiv.org/abs/2608.25202 | 2026-08-25, rev. 2026-11-16 |
| S11 | https://arxiv.org/abs/2611.05094 | 2026-11-03 |
| S12 | https://www.anthropic.com/engineering/harness-design-long-running-apps | 2026-03-24 |
| S13 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents | 2025-09-29 |
| S14 | https://code.claude.com/docs/en/memory | undated |
| S15 | https://code.claude.com/docs/en/costs | undated |
| S16 | https://learn.chatgpt.com/docs/agent-configuration/agents-md | undated |
| S17 | https://arxiv.org/abs/2602.11988 (https://arxiv.org/html/2602.11988v3) | 2026-02-12, rev. 2026-09-29 |
| S18 | https://arxiv.org/abs/2601.20404 | 2026-01-28, rev. 2026-03-30 |
| S19 | https://arxiv.org/html/2607.27250v1 | 2026-07-28 |
| S20 | https://platform.claude.com/docs/en/build-with-claude/prompt-caching | undated |
| S21 | https://developers.openai.com/api/docs/guides/prompt-caching | undated |
| S22 | https://www.anthropic.com/engineering/multi-agent-research-system | 2025-06-13 |
| S23 | https://learn.chatgpt.com/docs/agent-configuration/subagents | undated |
| S24 | https://platform.claude.com/docs/en/about-claude/models/overview | undated |
| S25 | https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6 | undated |
| S26 | https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-6 | undated |
| S27 | https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-haiku-5-5 | undated |
| S28 | https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2 | undated |
| S29 | https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices | undated |
| S30 | https://learn.chatgpt.com/docs/models | undated (latest event listed: 2026-12-23, scheduled) |
| S31 | https://learn.chatgpt.com/docs/model-selection | undated |
| S32 | https://developers.openai.com/api/docs/guides/latest-model/gpt-6.3-astra.md | undated |
| S33 | https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra | undated |
| S34 | https://learn.chatgpt.com/codex/prompting | undated |
| S35 | https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents | 2025-11-26 |
| S36 | https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents | 2026-01-09 |
