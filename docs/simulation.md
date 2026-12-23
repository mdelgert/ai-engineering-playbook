# Guided simulation: from a messy idea to a released issue tracker

This is the main way to learn the playbook. Read it once, then do the [exercise](exercise.md).

> **SIMULATED:** every line marked **You**, **Coach**, **Agent** or **Reviewer**, and every "expected output", is invented to show the shape of a good exchange. No product produced it, and your agents will word things differently.
>
> **ACTUAL:** only blocks labelled ACTUAL are real output, from [`examples/issue-tracker`](../examples/issue-tracker/README.md). That app was written while preparing this playbook, **not** by running this dialogue.

Use invented data only. Nothing here needs real names, accounts or records.

| Stage | Your hat | AI hat | Gate |
|---|---|---|---|
| [0 Set up](#0-set-up) | operator | none | none |
| [S1 Discovery](#s1-discovery) | person with the problem | interviewer | none |
| [S2 Goal](#s2-goal) | product owner | scope editor | you confirm |
| [S3 Requirements](#s3-requirements) | tester | analyst | you confirm |
| [S4 Design](#s4-design) | architect with veto | designer | you say go |
| [S5 Build](#s5-build) | dispatcher | implementer | approvals as asked |
| [S6 Independent QA](#s6-independent-qa) | skeptic | fresh reviewer | you accept findings |
| [S7 Release](#s7-release) | release manager | release preparer | **you deploy** |
| [S8 Feedback](#s8-feedback) | user | note taker | none |

**Separate or combined?** No study we found compares them ([synthesis](research/00-synthesis.md)). Our judgement: S1 to S4 are one conversation of about ten minutes; building and judging are separate contexts. See [light and rigorous paths](#light-and-rigorous-paths).

## 0 Set up

- **Entry:** ChatGPT and T3 Code available. **Exit:** a ChatGPT Project holding the coach prompt and the playbook files, and a repository with no code yet, holding only a filled-in copy of [`AGENTS.md`](../templates/AGENTS.md), added to T3.
- **Do:** `git init`, copy `templates/AGENTS.md` in, commit, add it as a T3 project. Paste this into the Project instructions, upload `WORKFLOW.md` and `docs/prompts.md`, then start Voice.

<!-- P-COACH -->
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

- **Expected output:** a stage label and one question.
- **Intervene if:** it asks several questions at once or starts designing. Say *"One question. Which stage are we in?"*

## S1 Discovery

- **Entry:** an itch. **Exit:** the problem and the user in two sentences. **Gate:** none.
- **Say:** *"I have a messy idea. Coach me, one question at a time."*

> **You:** "Okay so I keep, like, noticing things to fix around my side projects and I write them on sticky notes or in random files and then they're gone. Maybe an app? Or tags and reminders and it syncs to my phone and, I don't know, maybe it's just a text file."
>
> **Coach:** "[S1 Discovery] Think of the last note you lost. What did you need at that moment?"
>
> **You:** "Just to jot it down, and later see what's still open."
>
> **Coach:** "[S1] Would a single text file do that?"
>
> **You:** "I tried. I never mark anything done, so I can't tell what's left."
>
> **Coach:** "[S1] Only you, on one computer?"
>
> **You:** "Just me. Desktop is fine."

- **Expected output:** "One person loses small to-fix notes and can't tell which are still open. They need to record one quickly and see what's left."
- **Keep talking** while you can't say who hurts and how. **Don't** launch any agent.
- **New ideas** (tags, sync): the coach parks them; nothing to decide yet.

## S2 Goal

- **Entry:** problem stated. **Exit:** goal, non-goals, done-when, data, tier. **Gate:** you say "confirmed".

<!-- P-GOAL -->
```text
Summarize in under 120 words: who it is for, the problem, the outcome, non-goals, done-when, data involved, risk tier and why. Mark each assumption with "(assumed)". Then ask me the single most important open question, or ask me to confirm.
```

> **Coach:** "[S2 Goal] For you. Problem: small to-fix notes get lost and nothing shows what's open. Outcome: a local page to add, view, edit, close and delete issues that survive a restart. Non-goals: accounts, sync, tags, reminders (assumed). Done when all five work and nothing is lost on restart. Data: invented notes only. Tier: standard, because deleting a practice note loses nothing you can't retype (assumed). Is phone access really out?"
>
> **You:** "Out. But I don't want to delete something by accident."
>
> **Coach:** "[S2] Then delete needs a confirmation step. Confirmed?"
>
> **You:** "Confirmed."

- **Expected output:** the summary above, under 120 words, with assumptions marked.
- **Intervene if:** a non-goal is something you need. Say so now; it is cheap here.
- **New requirement:** add it to the goal or to non-goals, then re-confirm.

## S3 Requirements

- **Entry:** confirmed goal. **Exit:** every criterion can pass or fail. **Gate:** you confirm.

<!-- P-REQ -->
```text
Turn the confirmed goal into numbered acceptance criteria that can each pass or fail. Include invalid input, the empty state, persistence after restart, and what must NOT happen. List what is out of scope. No design yet.
```

> **Coach:** "[S3 Requirements]
> 1. Create an issue with a title of 1 to 120 characters and an optional description up to 2000.
> 2. The list shows newest first with status open or closed; an empty list says so.
> 3. Edit title, description and status.
> 4. Delete needs confirmation; following a link never deletes.
> 5. Data survives restart.
> 6. Invalid input shows a message and saves nothing.
> 7. Text is shown as text, never run as HTML.
> Out of scope: accounts, sync, tags, reminders. What should happen with a title of only spaces?"
>
> **You:** "Reject it."
>
> **Coach:** "[S3] Added to 6. Confirm these seven?"
>
> **You:** "Yes."

- **Expected output:** the numbered list, ready for the [requirements template](../templates/requirements.md).
- **Intervene if:** a criterion says "nice", "fast" or "easy". Ask how you would fail it.
- **New requirement:** it becomes a numbered criterion or goes out of scope.

## S4 Design

- **Entry:** criteria confirmed. **Exit:** data, tests, deploy and rollback named; handoff written. **Gate:** you say "go"; dependencies and exposure need your approval.

<!-- P-DESIGN -->
```text
Propose the smallest design that meets the criteria: files or components, data model, interfaces, how it is tested, how it is deployed and rolled back. Name one alternative and why not. List what I must approve: anything hard to reverse, a new dependency, or new exposure.
```

> **Coach:** "[S4 Design] Python standard library, SQLite, server-rendered forms, listening only on 127.0.0.1. One table: id, title, description, status. Tests start the server on a temporary database. A health page reports the version. Deploy copies a versioned folder and switches a `current` link; rollback switches it back and leaves data alone. Alternative: a web framework, not worth a dependency here. You approve: no login, local only."
>
> **You:** "What if another website in my browser pokes it?"
>
> **Coach:** "[S4] Good catch. Refuse requests whose origin isn't the app. I'll add it as criterion 8. Go?"
>
> **You:** "Go."

End the call and type: *"Write the handoff."*

<!-- P-HANDOFF -->
```text
Write a handoff another agent can act on without this conversation: goal, context, constraints, non-goals, acceptance criteria, risk tier, decisions made and why, current state (branch and commit if known), next action, open questions, and what I must approve. Say "unknown" rather than guessing. No secrets or personal data.
```

- **Expected output:** a filled [handoff](../templates/handoff.md):

```text
Goal: local issue tracker for one person          Tier: standard
Constraints: Python stdlib, SQLite, 127.0.0.1 only, invented data
Non-goals: accounts, sync, tags, reminders
Acceptance criteria: 1-7 as confirmed; 8 refuse cross-site requests
Current state: AGENTS.md only                      Next action: implement
Needs my approval: any dependency, any network exposure, deploy
```

- **Intervene if:** the handoff contains a decision you don't remember making.

## S5 Build

- **Entry:** approved handoff; a new T3 thread; permission mode lowered from the default Full access. **Exit:** evidence for every criterion. **Gate:** each approval request.

<!-- P-BUILD -->
```text
<paste handoff>

Implement this. First read AGENTS.md and the code you will touch, and tell me if the handoff contradicts the repository. Then work to completion without checking in, except for: an approval, a destructive or external action, a new dependency, or a real ambiguity that changes behaviour.
Keep the change minimal. For each acceptance criterion add a check, and exercise the real flow (HTTP or browser), not only unit tests. Never delete, skip or weaken a test to get green. Do not deploy, push or touch production.
Finish with: criteria and evidence (command, exit code, pass/fail/skip counts), commit or diff state, what you did NOT verify, and assumptions. If the same fix fails twice, stop and report.
```

> **Agent:** "Read AGENTS.md; there is no code yet, no contradiction. Implementing."

**Now stop talking.** Let it read, code and test. Silence is not a problem.

| It does this | You |
|---|---|
| reads, edits, runs tests, fixes its own failure | wait |
| asks to run a command | read the command itself, then decide |
| wants a dependency or to listen on the network | intervene: that reopens S4 |
| edits or skips a test to get green | intervene |
| fails the same fix twice | intervene with [P-STUCK](prompts.md#p-stuck) |

### A new requirement arrives mid-run

Take it to the coach, not straight into the build thread.

<!-- P-CHANGE -->
```text
New requirement: <text>. Do not implement it yet. Tell me: does it change the acceptance criteria, design or risk tier? Recommend now (small and needed for done-when), next (separate task) or never. If "now", give the updated criteria for my approval.
```

> **You:** "I also want to see only the open ones. And maybe share it with a friend."
>
> **Coach:** "[S5 change] Filtering serves 'see what's left' and is small: **now**, as criterion 9. Sharing needs accounts and network exposure, which is rigorous: **next**, a separate task. Approve criterion 9?"
>
> **You:** "Yes."
>
> **You (queued message in the build thread):** "Approved addition, criterion 9: filter the list by all, open, closed. Do not add sharing."

If the change had altered data or exposure, you would **stop** the run, go back to S4 and issue a new handoff.

> **Agent:** "Criteria 1-9 each have a test. `python3 -m unittest`: exit 0. Commit a1b2c3d (invented). Not verified: clicking in a real browser. Assumed: newest first means highest id."
>
> **You:** "Do a real browser click-through and show me the output."
>
> **Agent:** "Create, edit, close, delete and the validation message pass in a headless browser."

- **Expected output:** criteria with commands, exit codes and counts, plus what was not verified. "All tests pass" alone is not enough.

## S6 Independent QA

- **Entry:** builder says done, on a committed change. **Exit:** findings fixed or accepted by you. **Gate:** you.
- **Use a fresh context:** a subagent or new thread. Give it the criteria and commit, not the builder's explanation.

<!-- P-REVIEW -->
```text
Review the change on <branch or commit> against these acceptance criteria: <criteria>. Do not edit files. Run the tests yourself and exercise the running app, including invalid input and failure cases. Report only correctness, security, data-loss and unmet-criterion problems, each with steps to reproduce and evidence. Flag weakened tests or CI. State what you could not check. "No findings" is a valid answer.
```

> **Reviewer:** "Criteria 1-9 pass when I run them. One finding: a malformed `Host` header crashes the request handler and drops the connection. Steps: send `Host: [bad`. Expected: an error response. Not checked: other operating systems."
>
> **You (to the builder):** "Fix it, with a test that fails first. Nothing else."
>
> **Agent:** "Test failed, then fixed, then the whole suite passed. New commit b2c3d4e (invented)."
>
> **You (to the reviewer):** "Re-check commit b2c3d4e for that finding and anything the fix touched."
>
> **Reviewer:** "Fixed. No further findings."

- **Expected output:** reproducible findings, or "no findings", plus what was not checked. Record them in the [QA template](../templates/qa.md).
- **Intervene if:** it reports style opinions, or edits files.
- **New requirement:** not now. Note it for S8 unless it is a defect against a criterion.

A real independent review of this example did find that header bug. **ACTUAL**, on the app code of commit `af498ee` (2026-12-22):

```text
$ python3 -m unittest
Ran 11 tests in 6.033s
OK

$ node e2e.mjs http://127.0.0.1:8766/      (headless Google Chrome)
PASS create
PASS edit and close
PASS delete with confirmation
PASS validation message shown
```

## S7 Release

- **Entry:** reviewed commit. **Exit:** production smoke passes and reports the new version. **Gate:** **you** run the deploy.

<!-- P-RELEASE -->
```text
Prepare the release of commit <sha> as version <v>. Do not deploy to production. Give me: CI or test evidence for this exact commit, what changed, data or schema impact, the backup command, the deploy commands, the smoke test that proves production reports version <v>, and the rollback commands including what rollback will NOT undo. Rehearse deploy, smoke and rollback in a throwaway location and show the output.
```

> **Agent:** "Version 0.2.0 from b2c3d4e (invented). Tests exit 0 on this commit. No schema change. Backup, deploy, smoke and rollback commands below. Rehearsed in a temporary folder. Rollback does not undo data changes. I have not touched your production folder."
>
> **You:** "Did the smoke test fail when it should have?"
>
> **Agent:** "I only ran it on success."
>
> **You:** "Switch releases without restarting and run it. It must fail."
>
> **Agent:** "It passed. The old process reports the new version. Stopping the release."
>
> **You:** "Fix that, add a test, send it back through review."
>
> **Agent:** "Test failed, then fixed. New commit c3d4e5f (invented)."
>
> **Reviewer:** "c3d4e5f re-checked: the old process now reports its own version. No findings."
>
> **You:** "Rehearse again."
>
> **Agent:** "Without restart the smoke test fails, after restart it passes, rollback passes. Commands attached."
>
> **You:** "Approved. I'll run them."

- **Expected output:** the [release template](../templates/release.md), filled in, before you run anything.
- **Wait** while it rehearses. **Intervene** before any command that touches production data.
- **New requirement:** refuse it. A release carries only what was reviewed.
- **Failure:** roll back first, then debug. Don't retry a deploy blindly.

That stale-version bug really happened while writing the example, with every test green. **ACTUAL**, after the fix:

```text
$ python3 smoke.py URL 0.2.0   (server NOT restarted: must fail)
FAIL health reports expected version
[exit 1]
$ python3 smoke.py URL 0.2.0   (after restart)
PASS health reports expected version
PASS main page renders
```

Now you deploy. To try it with the example app, run this from the root of a playbook checkout. This is a **first** release, so there is nothing to back up or roll back to yet.

```sh
cd examples/issue-tracker
./deploy.sh ~/tracker-prod 0.1.0
DB_PATH=~/tracker-prod/data/issues.db python3 ~/tracker-prod/current/app.py   # leave running
```

In a second terminal, in the same folder:

```sh
python3 smoke.py http://127.0.0.1:8000 0.1.0
python3 smoke.py http://127.0.0.1:8000 0.1.0 --write   # one synthetic issue, removed again
```

For every **later** release, stop the server and then:

```sh
python3 backup.py ~/tracker-prod/data/issues.db ~/tracker-prod/data/before-0.2.0.db
./deploy.sh ~/tracker-prod 0.2.0
# start the server again as above, then in the second terminal:
python3 smoke.py http://127.0.0.1:8000 0.2.0
# if it fails: ./deploy.sh ~/tracker-prod 0.1.0 --rollback, restart, smoke test 0.1.0
```

## S8 Feedback

- **Entry:** used for a few days. **Exit:** at most three next items, or none. **Gate:** none.

<!-- P-FEEDBACK -->
```text
We released <version>. Ask me, one at a time, what I actually did with it, what annoyed me and what broke. Then list at most three next items with done-when, and one process change only if something went wrong that a change would have prevented.
```

> **Coach:** "[S8 Feedback] What did you actually do with it?"
>
> **You:** "Added a few things. I have to scroll to add one."
>
> **Coach:** "[S8] Anything lost or broken?"
>
> **You:** "No."
>
> **Coach:** "[S8] One item: put the new-issue box at the top; done when you can add without scrolling. Tier: light. No process change."

- **Expected output:** that short list.
- **New requirement:** each gets a tier and enters at the matching point.

## Light and rigorous paths

**Light: the title box.** No interview, design or separate reviewer.

<!-- P-LIGHT -->
```text
<change>. Done when: <observable check>. Make the smallest change that does this, run the relevant check, and show the command and its result. Stop and ask if it is bigger than it looks or touches data, auth, dependencies or CI.
```

> **You:** "Move the new-issue form above the list. Done when I can add without scrolling. (…rest of P-LIGHT)"
>
> **Agent:** "Moved. Tests exit 0; page checked in a browser."

Glance at the diff and the page. If the agent says it needs to touch data, dependencies or CI, it is not light.

**Rigorous: share with a friend.** Same stages, with these differences:

> **Coach:** "[S2] This adds login and network exposure: rigorous. Requirements and design get written down separately and you approve each. Who must never be able to read or delete your issues?"

| Stage | Extra |
|---|---|
| S3 | abuse cases: wrong password, another person's session, guessing |
| S4 | written [decision record](../templates/adr.md); threat and rollback notes; approve exposure |
| S5 | container or VM, invented accounts, no production secrets |
| S6 | second model if possible, plus your own line-by-line review |
| S7 | restore from backup proven, rollback rehearsed, explicit approval |

The example app has **no** authentication, so this path is a description, not something we built or verified.
