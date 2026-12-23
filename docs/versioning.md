# Template or reference

| | Reference this repository (default for apps) | "Use this template" |
|---|---|---|
| What the app repo holds | short `AGENTS.md` and a `.playbook.yml` pin | a full copy, one new commit |
| Updates | change the pin after reading the diff | none arrive; no shared history to merge |
| Works offline | only what you copied | yes |
| Use when | you have several apps and one process | you want your own, diverging playbook |

If you generate from the template, delete `examples/` and `docs/research/` unless you want them, and set up branch protection, secret push protection and environments yourself. Don't assume settings are copied.

## Pin

Copy [`templates/playbook.yml`](../templates/playbook.yml) to `.playbook.yml` and record the tag **and** full commit SHA:

```sh
git ls-remote https://github.com/mdelgert/ai-engineering-playbook "refs/tags/v0.2.1*"
```

Use the line ending in `^{}` if present (the commit behind an annotated tag). Tags can be moved; the SHA can't. Never have agents follow `main` automatically: central instructions are part of your supply chain.

For a ChatGPT Project, upload `WORKFLOW.md` and `docs/prompts.md` from the pinned version. Copy any template an agent needs offline into the app repo and note the source SHA.

## Update

```sh
git clone https://github.com/mdelgert/ai-engineering-playbook && cd ai-engineering-playbook
git diff <old-sha> <new-tag> -- WORKFLOW.md docs templates
```

Read the [changelog](../CHANGELOG.md), apply what you want as a normal pull request, rerun your checks, change the pin, re-upload Project files. To roll back, restore the old pin and files.

Versions: **major** changes stage ids, prompt ids or gates; **minor** adds; **patch** corrects facts.
