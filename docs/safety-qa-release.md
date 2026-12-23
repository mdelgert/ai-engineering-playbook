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
