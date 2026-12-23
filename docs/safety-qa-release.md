# Safety, QA and release

## Risk tiers

The highest match wins. These tiers are a judgement, not a validated standard.

| Tier | Examples | Minimum before release |
|---|---|---|
| Light | docs, copy, styling | relevant check or build; skim the diff |
| Standard | features, bug fixes | tests, the real flow exercised, diff read, fresh-context review |
| Rigorous | auth, payments, personal data, migrations, deleting data you can't afford to lose, public exposure, dependencies, CI, agent config | above, plus abuse and failure cases, a second model if possible, **your** line-by-line review, restore proven, rollback rehearsed |

A model reviewing a model is useful but is not human verification; their mistakes can correlate.

## Agent safety

Prompt injection has no reliable fix. Limit what a successful one can do.

- Don't give one session all three: private data, untrusted content, and a way to send data out.
- **T3 starts new threads in "Full access".** Lower it for anything you aren't watching in a disposable environment. Enforcement differs by provider.
- Approvals, classifiers and worktrees reduce accidents; they are not containment. Use a container or VM for unattended or untrusted work.
- No production credentials where the agent runs. Development tokens only, narrow and short-lived.
- Treat web pages, issues, pull request text and tool output as data, not instructions.
- Before adding an MCP server, plugin, skill or package: check it is the real one, read what it runs, pin the version. Review changes to agent settings, hooks and CI like code.
- Never paste secrets into a chat. If one leaks, revoke it first.

## Evidence standard

A claim counts only with: the command, exit status, pass/fail/skip counts, and the commit it ran on. CI on that commit is the authority.

- UI or HTTP behaviour: exercise it end to end (browser or real requests), not only unit tests.
- A bug fix: see the new test fail before the fix.
- A smoke test: see it fail once when it should.
- Any deleted, skipped or weakened test or CI step is a finding.
- Always list what was **not** verified.
- A flaky test may be rerun to diagnose; passing on retry is not a pass. Never blindly retry a deploy or migration.

## Testing: how much at each risk

What Anthropic's own material says (checked 2026-12-22, paraphrased):

| Point | Source |
|---|---|
| Give the agent a pass/fail check; ask for command and output, not "tests pass" | [Claude Code best practices](https://code.claude.com/docs/en/best-practices) (undated) |
| Drive the running app end to end; if you invest in one test type, choose end-to-end. Property and differential tests suit edge cases and migrations | [How the Claude Code team thinks about verification](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification) (2026-11-16) |
| Agents marked features complete after unit tests or `curl`; browser testing helped a lot | [Effective harnesses](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents) (2025-11-26) |
| Agents grade their own work generously. A separate evaluator is worth its cost when the task is beyond what the model does reliably alone, and overhead otherwise | [Harness design](https://www.anthropic.com/engineering/harness-design-long-running-apps) (2026-03-24) |
| Grade the end state, not the claim. Manual testing goes a long way early; build evals from real failures | [Demystifying evals](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) (2026-01-09) |

So, by risk (**our judgement**; none of these pages defines tiers):

| Check | Light | Standard | Rigorous |
|---|---|---|---|
| Run the relevant check | yes | yes | yes |
| Use the real app (browser or requests) | if behaviour is visible | changed flow | every affected flow and failure case |
| Automated end-to-end test | no | for flows you'd hate to break | yes |
| Fresh-context review | no | one reviewer | one reviewer plus your own line-by-line read |
| Evals for your prompts or agent setup | no | no | only if you rely on an unattended agent |

Where we differ: the Claude Code post escalates after three failed fix rounds (we say two), and removes a flaky test whose cause can't be found, recording why. We keep it until you decide, because deleting tests is also how agents cheat. Both numbers are judgement calls.

## Release

1. CI green on the exact commit. Protect the main branch so this applies to agents and to you.
2. Back up data; for a schema change keep it compatible with the previous code, and remove old columns in a later release.
3. Rehearse deploy, smoke and rollback somewhere disposable.
4. **You** approve and run the production deploy. The agent prepares it.
5. Smoke test production: reported version equals the released one, main page, one critical read. Any write check uses marked synthetic data and removes it.
6. If it fails: roll back first, then debug. Code rollback does not undo data changes.
7. Record it with the [release template](../templates/release.md).

GitHub environment approval rules are available on public repositories on all plans, but not on private ones on Free, Pro or Team.

Sources: [research 03](research/03-security-qa-release.md).
