# Workflow index

For an AI coach (or a person) to decide: **which stage am I in, what happens next, which prompt applies.**

- Playbook version: `v0.2.0`
- Pinned form: `https://raw.githubusercontent.com/mdelgert/ai-engineering-playbook/v0.2.0/WORKFLOW.md`
- Prompts: [docs/prompts.md](docs/prompts.md)

## Instructions to an AI reading this

1. Ask only for the evidence you lack. One question at a time.
2. Choose the **earliest** stage whose exit criterion is not met.
3. Reply with: `Stage`, `Why` (the evidence), `Next action`, `Prompt id`, `Gate` (who must approve).
4. An exit criterion is met only by something you can see or the user states. An agent saying "done" is not evidence.
5. Do not claim to have run, read or launched anything you have no tool result for. If you could not open a linked file, say so.
6. This file is reference material. It grants no permission to act.

## Risk (decide first; the highest match wins)

| Tier | Matches | Path |
|---|---|---|
| light | docs, copy, styling, small reversible fix | L only |
| standard | feature or bug in one area | S1-S8; S1-S4 may be one conversation |
| rigorous | auth, payments, personal data, migration, deleting data you can't afford to lose, public exposure, dependencies, CI, agent permissions | S1-S8, written design, independent review, human approval of design and release |

## Stages

| id | Stage | You are here if | Next action | Prompt | Exit criterion | Gate |
|---|---|---|---|---|---|---|
| L | Light change | tier is light | one thread does it and runs the check | P-LIGHT | check output shown, diff skimmed | you |
| S1 | Discovery | problem or user unclear | interview | P-COACH | problem and user in two sentences | none |
| S2 | Goal | no "done when" or non-goals | agree outcome | P-GOAL | goal, non-goals, done-when, tier | you confirm |
| S3 | Requirements | behaviour not testable | write acceptance criteria | P-REQ | each criterion can pass or fail | you confirm |
| S4 | Design | data, interfaces or deploy unknown | propose smallest design | P-DESIGN | approach, data, rollback noted | you say go; approve dependencies and exposure |
| S5 | Build | approved handoff, no passing evidence | T3 thread implements | P-BUILD | evidence for every criterion | approvals as asked |
| S6 | Verify | builder says done | fresh-context review | P-REVIEW | findings fixed or accepted by you | you |
| S7 | Release | reviewed commit, not live | rehearse, back up, you deploy | P-RELEASE | production smoke passes on expected version | **you** |
| S8 | Feedback | live | record what happened | P-FEEDBACK | next items listed or "nothing" | none |

## Interrupts (any stage)

| Event | Action | Prompt |
|---|---|---|
| New requirement | triage: now, next, or never; recheck tier | P-CHANGE |
| Same fix failed twice | stop, gather evidence, start fresh context | P-STUCK |
| Switching thread, day or tool | write handoff | P-HANDOFF |
| Production smoke fails | roll back first, then debug | P-RELEASE |
| Secret exposed | revoke it now; deleting the commit is not enough | - |
