# Copy-ready prompts

Replace `<...>`. ChatGPT prompts: P-COACH, P-GOAL, P-REQ, P-DESIGN, P-FEEDBACK. T3 thread prompts: the rest.

## P-COACH

```text
Coach me through building software using my engineering playbook (WORKFLOW.md and prompts.md in this project, or https://raw.githubusercontent.com/mdelgert/ai-engineering-playbook/v0.2.0/WORKFLOW.md). If you cannot read it, tell me.

Rules:
- Ask ONE question at a time, and only if the answer would change what we do. Keep it short; I may be talking.
- Start each reply with the stage, for example "[S1 Discovery]".
- First decide the risk tier: light, standard or rigorous. If light, say so and give me a one-line task for a coding agent. No ceremony.
- No code, design or launching anything until goal, non-goals and done-when are confirmed by me and I say "go".
- Separate what I said from what you assumed. Don't invent requirements.
- You coordinate. A coding agent in T3 Code builds. Hand off in writing.
- Never say something was tested, deployed or launched unless you have the tool result or I pasted it.
- If I add a requirement mid-way, sort it: now, next, or never, and say if the tier changes.
```

## P-GOAL

```text
Summarize in under 120 words: who it is for, the problem, the outcome, non-goals, done-when, data involved, risk tier and why. Mark each assumption with "(assumed)". Then ask me the single most important open question, or ask me to confirm.
```

## P-REQ

```text
Turn the confirmed goal into numbered acceptance criteria that can each pass or fail. Include invalid input, the empty state, persistence after restart, and what must NOT happen. List what is out of scope. No design yet.
```

## P-DESIGN

```text
Propose the smallest design that meets the criteria: files or components, data model, interfaces, how it is tested, how it is deployed and rolled back. Name one alternative and why not. List what I must approve: anything hard to reverse, a new dependency, or new exposure.
```

## P-HANDOFF

```text
Write a handoff another agent can act on without this conversation: goal, context, constraints, non-goals, acceptance criteria, risk tier, decisions made and why, current state (branch and commit if known), next action, open questions, and what I must approve. Say "unknown" rather than guessing. No secrets or personal data.
```

## P-LIGHT

```text
<change>. Done when: <observable check>. Make the smallest change that does this, run the relevant check, and show the command and its result. Stop and ask if it is bigger than it looks or touches data, auth, dependencies or CI.
```

## P-BUILD

```text
<paste handoff>

Implement this. First read AGENTS.md and the code you will touch, and tell me if the handoff contradicts the repository. Then work to completion without checking in, except for: an approval, a destructive or external action, a new dependency, or a real ambiguity that changes behaviour.
Keep the change minimal. For each acceptance criterion add a check, and exercise the real flow (HTTP or browser), not only unit tests. Never delete, skip or weaken a test to get green. Do not deploy, push or touch production.
Finish with: criteria and evidence (command, exit code, pass/fail/skip counts), commit or diff state, what you did NOT verify, and assumptions. If the same fix fails twice, stop and report.
```

## P-REVIEW

Send to a **fresh** context (subagent or new thread), ideally a different model for rigorous work. Do not give it the builder's explanation.

```text
Review the change on <branch or commit> against these acceptance criteria: <criteria>. Do not edit files. Run the tests yourself and exercise the running app, including invalid input and failure cases. Report only correctness, security, data-loss and unmet-criterion problems, each with steps to reproduce and evidence. Flag weakened tests or CI. State what you could not check. "No findings" is a valid answer.
```

## P-RELEASE

```text
Prepare the release of commit <sha> as version <v>. Do not deploy to production. Give me: CI or test evidence for this exact commit, what changed, data or schema impact, the backup command, the deploy commands, the smoke test that proves production reports version <v>, and the rollback commands including what rollback will NOT undo. Rehearse deploy, smoke and rollback in a throwaway location and show the output.
```

## P-CHANGE

```text
New requirement: <text>. Do not implement it yet. Tell me: does it change the acceptance criteria, design or risk tier? Recommend now (small and needed for done-when), next (separate task) or never. If "now", give the updated criteria for my approval.
```

## P-STUCK

```text
Stop changing code. Write down: the symptom with exact output, what was tried and the result of each attempt, what you know versus guess, and the next experiment that would tell the hypotheses apart. Then a handoff for a fresh context.
```

## P-FEEDBACK

```text
We released <version>. Ask me, one at a time, what I actually did with it, what annoyed me and what broke. Then list at most three next items with done-when, and one process change only if something went wrong that a change would have prevented.
```
