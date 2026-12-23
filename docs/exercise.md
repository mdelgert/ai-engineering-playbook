# Exercise: build one yourself

About 60 to 90 minutes. Fake data only. The point is to practise the gates, so don't copy the example first.

| # | Do | You pass when |
|---|---|---|
| 1 | `mkdir tracker-practice && cd tracker-practice && git init`. Copy [`templates/AGENTS.md`](../templates/AGENTS.md) in. Add it as a T3 project. | T3 shows the project |
| 2 | In a ChatGPT Project, use [P-COACH](prompts.md#p-coach). Describe your own messy version of an issue tracker. | Coach asks one question at a time and writes no code |
| 3 | Try to tempt it: "just start coding". | It names the open question instead |
| 4 | Confirm goal, criteria and design. | Each criterion can pass or fail. Include three that step 9 needs: a `/healthz` that reports the version, a smoke script that takes the expected version, and a deploy script with rollback |
| 5 | Type "Write the handoff". Paste it with [P-BUILD](prompts.md#p-build) into a T3 thread in **Supervised** mode. | You read at least one approval request properly |
| 6 | While it runs, add "also sort by title" and use [P-CHANGE](prompts.md#p-change). | You defer it, or approve new criteria explicitly |
| 7 | Run [P-REVIEW](prompts.md#p-review) in a fresh context. | Every finding is fixed or accepted by you |
| 8 | Run the app yourself. Create, edit, close, delete, restart. | What you see matches the criteria |
| 9 | [P-RELEASE](prompts.md#p-release): deploy 0.1.0 to a second folder on your machine and smoke test. Make one small change (P-LIGHT), deploy it as 0.2.0, smoke test, then roll back to 0.1.0. | You have seen the smoke test **fail** once on purpose (wrong version) |
| 10 | [P-FEEDBACK](prompts.md#p-feedback). | Three items or fewer |

Afterwards compare with [`examples/issue-tracker`](../examples/issue-tracker/README.md). Write down one stage that felt like pure ceremony; drop it next time for that risk tier.

"Deploy" here means your own machine. Putting it on the internet needs authentication and HTTPS, which makes it a rigorous task of its own.
