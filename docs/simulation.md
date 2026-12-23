# Guided simulation: a personal issue tracker

> **Everything quoted from "You", "Coach", "Agent" and "Reviewer" below is SIMULATED.** It was written to show the shape of a good exchange, not recorded from a product. Blocks marked **ACTUAL** are real output from [`examples/issue-tracker`](../examples/issue-tracker/README.md). Use made-up data only.

The same nine stages appear in [WORKFLOW.md](../WORKFLOW.md). They are questions to answer, not nine meetings: S1 to S4 usually fit in one ten-minute conversation.

## When to talk and when to wait

| Keep talking | Stop talking, let it execute | Intervene |
|---|---|---|
| You can't yet say "done when" | Done-when and non-goals are confirmed and the handoff is sent | Approval request: read the command, not just the summary |
| You keep changing your mind about what it is | The agent is reading, coding or testing | It edits outside scope, adds a dependency or weakens a test |
| A choice is hard to reverse | Output is noisy but on course | Same fix failed twice |
| | | You learned something that changes done-when |

A thought that does not change done-when goes in a note for later, not into the running thread.

## Stage 0: set up

- **Your hat:** operator. **AI hat:** none yet.
- **Entry:** a computer with ChatGPT and T3 Code. **Exit:** Project holds the coach prompt and playbook files; repository is a T3 project. **Gate:** none.
- **Prompt:** [P-COACH](prompts.md#p-coach) in the Project instructions, then start Voice.
- **Expected output:** the coach names the stage and asks one question.

## S1 Discovery

- **Your hat:** person with the annoyance. Ramble. **AI hat:** interviewer.
- **Entry:** an itch. **Exit:** problem and user in two sentences. **Gate:** none.
- **Prompt:** *"Coach me. I have a messy idea. One question at a time."*

> **You (simulated):** "Okay so I keep, like, noticing things to fix around my side projects and I write them on sticky notes or in random files and then they're gone. Maybe an app? Or maybe tags and reminders and it syncs to my phone..."
>
> **Coach:** "[S1] Think of the last one you lost. What did you need at that moment?"
>
> **You:** "Just to jot it down, and later see what's still open."
>
> **Coach:** "[S1] Only you, on one computer?"
>
> **You:** "Just me. Desktop is fine."

**Expected output** (the problem and user in two sentences): "One person loses small to-fix notes. They need to record one quickly and later see what is still open."

## S2 Goal

- **Your hat:** product owner, cutting. **AI hat:** editor who challenges scope.
- **Entry:** problem stated. **Exit:** goal, non-goals, done-when, tier. **Gate:** you say "confirmed".
- **Prompt:** [P-GOAL](prompts.md#p-goal)

**Expected output** (under 120 words, assumptions marked):

> **Coach:** "[S2] Goal: a local page to add, view, edit, close and delete issues that survive a restart. Non-goals: accounts, sync, tags, reminders (assumed you agree). Done when you can do all five and restart without loss. Tier: standard; no login because it only listens on your own machine (assumed). Is phone access really out?"
>
> **You:** "Out. Confirmed."

## S3 Requirements

- **Your hat:** tester ("how would I know it's wrong?"). **AI hat:** analyst.
- **Entry:** confirmed goal. **Exit:** every criterion can pass or fail. **Gate:** you confirm.
- **Prompt:** [P-REQ](prompts.md#p-req)

**Expected output** (numbered pass/fail criteria):

> **Coach:** "[S3]
> 1. Create with a title (1 to 120 characters) and optional description (up to 2000).
> 2. List shows newest first, with status open or closed; empty list says so.
> 3. Edit title, description, status.
> 4. Delete needs a confirmation step; visiting a link never deletes.
> 5. Data survives restart.
> 6. Invalid input is rejected with a message and nothing is saved.
> 7. Text is displayed as text, never run as HTML."
>
> **You:** "Yes."

## S4 Design

- **Your hat:** architect with veto. **AI hat:** proposes the smallest thing.
- **Entry:** criteria confirmed. **Exit:** data, tests, deploy and rollback named. **Gate:** you approve dependencies and exposure.
- **Prompt:** [P-DESIGN](prompts.md#p-design)

**Expected output** (smallest design, one alternative, what needs approval):

> **Coach:** "[S4] Python standard library, SQLite, server-rendered forms, bound to 127.0.0.1. No dependencies. Deploy copies a versioned folder and switches a `current` link; rollback switches it back. Alternative: a web framework; not worth a dependency here. Approve?"
>
> **You:** "Go."

Then end the call and type *"Write the handoff."* ([template](../templates/handoff.md))

## S5 Build

- **Your hat:** dispatcher, then nobody. **AI hat:** implementer.
- **Entry:** approved handoff; new T3 thread; permission mode lowered from Full access. **Exit:** evidence per criterion. **Gate:** approvals as they appear.
- **Prompt:** [P-BUILD](prompts.md#p-build). **Now stop talking.**

### A new requirement arrives mid-run

**Expected output** (the triage, then later evidence per criterion):

> **You (in ChatGPT, not the build thread):** "Oh, I also want to see only the open ones. And maybe share it with a friend."
>
> **Coach:** "[S5, P-CHANGE] Filtering by status is small and serves 'see what's still open': **now**. Sharing needs accounts and network exposure, which makes this rigorous: **next**, as its own task."
>
> **You (queued message to the T3 thread):** "Add criterion 8: filter the list by all, open, closed. Nothing about sharing."

> **Agent (simulated):** "All 8 criteria have a test. `python3 -m unittest`: exit 0. Not verified: clicking in a real browser. Assumed: newest first means highest id."

**Intervene:** "not verified" on something that matters. *"Run a real browser click-through and show it."*

## S6 Verify

- **Your hat:** skeptical user. **AI hat:** independent reviewer with fresh context.
- **Entry:** builder says done. **Exit:** findings fixed or explicitly accepted. **Gate:** you.
- **Prompt:** [P-REVIEW](prompts.md#p-review), as a subagent or new thread.

**Expected output** (reproducible findings, or "no findings"):

> **Reviewer (simulated):** "Criteria 1-8 pass. One problem: another website open in your browser could submit a form to `127.0.0.1` and create or delete issues. Reproduce: POST `/issues` with a foreign `Origin`; it succeeds."
>
> **You:** "Fix it, with a test that fails first."

The example app carries that check, and a test for it.

**ACTUAL**, the example's current checks (2026-12-22):

```text
$ python3 -m unittest
Ran 11 tests in 6.031s
OK

$ node e2e.mjs http://127.0.0.1:8766/      (headless Google Chrome)
PASS create
PASS edit and close
PASS delete with confirmation
PASS validation message shown
```

## S7 Release, including a failure and retry

- **Your hat:** release manager; you press the buttons. **AI hat:** prepares and rehearses.
- **Entry:** reviewed commit. **Exit:** production smoke passes on the expected version. **Gate:** you.
- **Prompt:** [P-RELEASE](prompts.md#p-release)

**Expected output:** commit evidence, backup, deploy, smoke and rollback commands, and a rehearsal. Approve only after reading them.

The following really happened while writing the example. The deploy switched `current` to 0.2.0 but the server was deliberately not restarted. The smoke test **passed anyway**: the old process was reading the new `VERSION` file through the link. All nine tests of the time were green.

The fix was to read the version once, from the real release folder, at startup. A regression test was added and seen to fail (`'ok 9.9.9\n' != 'ok dev\n'`) before the fix.

**ACTUAL**, rehearsal after the fix:

```text
$ python3 smoke.py URL 0.2.0   (server NOT restarted: must fail)
FAIL health reports expected version
[exit 1]
$ python3 smoke.py URL 0.2.0   (after restart)
PASS health reports expected version
PASS main page renders
```

Lesson: a smoke test is only evidence once you have seen it fail when it should. Full [transcript](../examples/issue-tracker/README.md#release-rehearsal-actual).

## S8 Feedback

- **Your hat:** user, a few days later. **AI hat:** note taker.
- **Entry:** in use. **Exit:** at most three next items, or none. **Gate:** none. **Prompt:** [P-FEEDBACK](prompts.md#p-feedback)

**Expected output** (at most three next items):

> **You (simulated):** "I never write descriptions. Adding takes a scroll."
>
> **Coach:** "[S8] Next: title box at the top. Done when you can add without scrolling. Tier: light."

That goes straight to [P-LIGHT](prompts.md#p-light). No new interview.

## The same process at three sizes

| | Light | Standard | Rigorous |
|---|---|---|---|
| Example | move the title box | add the status filter | add login for a friend |
| Talk | none | one conversation | requirements and design written and approved separately |
| Build | one thread | one thread | isolated environment, fake data |
| Check | run it | tests, real flow, diff review | plus independent review, abuse cases, line-by-line human review |
| Release | usual | backup, smoke | restore proven, rollback rehearsed, explicit approval |
