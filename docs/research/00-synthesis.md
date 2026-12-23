# Synthesis (2026-12-22)

Three research passes, each by a separate agent: [process and models](01-process-and-models.md), [capabilities and integrations](02-capabilities-and-integrations.md), [security, QA and release](03-security-qa-release.md). Each labels evidence against opinion and lists sources with dates and what could not be read.

## Disagreements and how this playbook decides

| Question | Tension | Decision here (judgement) |
|---|---|---|
| Do stages help? | Spec tools offer phased flows; a large pull-request study found spec-like artifacts (mostly issue links, not those tools) did not reduce defects; interviews report benefits at a cost | Stages are questions. Combine S1-S4; separate and write them down only for rigorous work |
| Separate judge? | A vendor harness gained from a separate evaluator at much higher cost, and it mattered less as models improved | Independent review from standard tier up; not for light |
| Context files | Studies variously find higher cost, better efficiency, or no correctness effect | Keep `AGENTS.md` minimal |
| Multi-agent | Vendors encourage delegation and also warn about its cost | One writer; children for reading and review |
| Self-testing | One vendor says its newest model tests by itself; another says its small model may need telling | Require evidence from every model |
| Human review | One experiment made it optional; other guidance wants a person to approve | You approve releases and all rigorous changes |
| Stopping injection | Classifier approval versus human approval versus "filters can be beaten" | Limit access; treat filters as noise reduction |
| ChatGPT custom MCP plans | A help article says Business and Enterprise/Edu; staff forum posts say "all eligible users" | Unverified; copy-paste is the default |

## What the evidence does not cover

- No study compared combined with separated stages, or risk-tiered with uniform process.
- Nothing studied voice-first planning or T3 Code.
- No integration was tested end to end.
- Many pages were read through a summarizing fetch tool; check exact figures against the source before quoting.
