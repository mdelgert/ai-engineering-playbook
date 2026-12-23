<img src="assets/icon.svg" width="64" height="64" alt="">

# AI Engineering Playbook

A process for one engineer who **talks a problem through in ChatGPT** and has **coding agents in [T3 Code](https://github.com/pingdotgg/t3code) build it**. Facts were checked on 2026-12-22; products change weekly.

**Start here: the [guided simulation](docs/simulation.md)** walks one small app from a messy spoken idea to release and feedback. Then do the [exercise](docs/exercise.md).

| You want to | Go to |
|---|---|
| Start right now, at your desk | the steps below |
| Learn the process (main path) | [Guided simulation](docs/simulation.md) |
| Practise on a fresh project | [Exercise](docs/exercise.md) |
| Let ChatGPT work out your stage | [WORKFLOW.md](WORKFLOW.md) |
| Copy a prompt | [Prompts](docs/prompts.md) |
| Choose agent, subagent, thread or worktree | [Decision tree](docs/decision-tree.md) |
| Judge risk, QA and release | [Safety, QA, release](docs/safety-qa-release.md) |

## At your desk

### 0. Pick the path (10 seconds)

| Task | Path |
|---|---|
| Typo, copy change, small reversible fix | **Light.** Skip voice. Type [P-LIGHT](docs/prompts.md#p-light) into a T3 thread. |
| A feature, a bug you don't understand, a new app | **Standard.** Continue below. |
| Login, money, personal data, migration, deleting data you can't afford to lose, public exposure, dependencies, CI or agent settings | **Rigorous.** Continue below and add the [rigorous gates](docs/safety-qa-release.md#risk-tiers). |

### 1. Choose where to talk

| Open | When |
|---|---|
| **A ChatGPT Project** (one per app) | Default for anything you'll return to. Holds instructions and files; Voice uses them. |
| **A new chat** | A one-off idea that may go nowhere. |
| **The existing chat** | You are continuing the same decision. Don't carry it into an unrelated task. |

Pinning the chat or Project is optional. The repository, not ChatGPT memory, is the record of decisions.

First time in a Project: paste [P-COACH](docs/prompts.md#p-coach) into the Project instructions, and upload [WORKFLOW.md](WORKFLOW.md) and [docs/prompts.md](docs/prompts.md) as Project files. Uploading is more dependable than asking ChatGPT to fetch a URL.

### 2. Check the T3 connection (optional)

Without it, you copy the handoff text into T3 yourself. That works on every plan and is the recommended start.

To let ChatGPT read or start T3 threads, follow [Integrations](docs/integrations.md#chatgpt-to-t3-code). Quick check, in a text chat on the web: *"Use T3 Code to list my projects."* The names must match your T3 app. Whether your plan offers custom MCP, and whether it works in Voice, is **unverified**.

### 3. Start talking

Say this (in a Project that already has P-COACH, the first sentence is enough):

> "Coach me using my engineering playbook. I have a messy idea. Ask me one question at a time, tell me which stage we're in, and don't start any building until I say go."

The coach should ask short questions about what is missing: who it's for, what hurts today, what "done" looks like, what is out of scope, what data is involved. If it starts designing or writing code, say: **"Stop. Which question is still open?"**

Example (**simulated**):

> **You:** "I keep losing little to-fix notes."
> **Coach:** "[S1 Discovery] Think of the last one you lost. What did you need at that moment?"
> **You:** "To jot it down and see later what's still open."
> **Coach:** "[S1] Only you, on one computer?"

### 4. Hand off (explicitly, in text)

End the voice call, then type: *"Write the handoff."* You get the [handoff block](templates/handoff.md). Read it. Fix anything you didn't mean. Shortened example (**simulated**):

```text
Goal: local issue tracker for one person      Tier: standard
Non-goals: accounts, sync, reminders
Acceptance criteria: 1. create with a title  2. ... survives restart
Next action: implement                        Needs my approval: dependencies, deploy
```

Then in T3 Code: open a thread on the project, **change the permission mode from the default "Full access"** to Supervised or Auto-accept edits, paste the handoff with [P-BUILD](docs/prompts.md#p-build), and send.

### 5. Let it work

Stop talking to it. Intervene only on an approval request, a question, a change of scope, or a second failure of the same fix ([when to intervene](docs/simulation.md#s5-build)).

### 6. Verify, release, verify again

**Verify.** An agent saying "done" is not evidence. Ask: *"Show each acceptance criterion with the command, exit code, counts and commit. Run the app and use it like a user. What did you not check?"* For standard and rigorous work, then run [P-REVIEW](docs/prompts.md#p-review) in a fresh context. How much is enough: [testing by risk](docs/safety-qa-release.md#testing-how-much-at-each-risk).

**If it fails.** Give the builder the exact output and ask for a test that fails first. After two failed fixes of the same thing, stop and use [P-STUCK](docs/prompts.md#p-stuck) with a fresh context. A flaky pass on retry is not a pass.

**Release.** Use [P-RELEASE](docs/prompts.md#p-release). **You** approve and run the deploy, with a backup taken and the rollback command in front of you.

**Smoke test production.** Check that it reports the version you just shipped, loads, and does one critical action with marked test data. If it fails, roll back first, then debug. With the example app ([setup](examples/issue-tracker/README.md)):

```sh
python3 smoke.py http://127.0.0.1:8000 0.2.0 --write
./deploy.sh ~/tracker-prod 0.1.0 --rollback    # only if it failed; then restart the server
```

A real result from building that app (**actual**). The server had not been restarted after a deploy, and the test correctly refused it:

```text
FAIL health reports expected version
[exit 1]
```

## What is real here

- [`examples/issue-tracker`](examples/issue-tracker/README.md) is a small working app. Its recorded test, browser and release rehearsal output is **actual**.
- The dialogue and agent replies in the [simulation](docs/simulation.md) are **invented** to show the shape of a good exchange.
- The ChatGPT and Grok integrations were **not** tested end to end.
- The three risk tiers are a judgement call. No study we read compares combined with separated stages ([synthesis](docs/research/00-synthesis.md)).

## Reuse

For an app project, **reference this playbook at a pinned version** instead of copying it all. Use "Use this template" when you want your own variant of the playbook. See [Template or reference](docs/versioning.md).

[Models](docs/models.md) · [Integrations](docs/integrations.md) · [Research audit and costs](docs/audit.md) · [Templates](templates) · [Attribution](ATTRIBUTION.md) · [MIT license](LICENSE)
