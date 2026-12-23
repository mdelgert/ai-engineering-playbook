# Agent, subagent, thread or worktree?

Default: **one thread, one writing agent, your current checkout.** Add something only when a question below says so.

```text
1. Only thinking or deciding?                     -> ChatGPT. No coding agent.
2. Small, clear, reversible change?               -> one T3 thread. Nothing else.
3. Lots of searching, logs or test noise,
   and you only need the conclusion?              -> subagent (child) in that thread.
4. Need a judge who hasn't seen the reasoning?    -> fresh-context reviewer: a subagent,
                                                     or a delegated task on another model.
5. Separate outcome you'll steer yourself,
   or that outlives this conversation?            -> new independent thread + handoff.
6. Will it WRITE while something else writes,
   or must your uncommitted work stay untouched?  -> give that thread its own worktree.
7. Untrusted code, or unattended run?             -> container or VM. A worktree is not a sandbox.
```

## Child agent or independent thread

| | Child (subagent, delegated task) | Independent thread |
|---|---|---|
| Who reads the result | the parent agent | you |
| Context | gets a brief, returns a summary | own history; needs a handoff |
| Lifetime | the parent's task | until you settle it |
| Permissions in T3 | never above the parent's | you choose |
| Good for | research, exploration, review, noisy checks | features, bugs, release, long work |

A brief for a child states: goal, what's already ruled out, files to read, scope limits, and the output format with a length cap.

## Worktrees

Separate files, `HEAD` and index. **Not** separated: branches and repository config, ports, databases, containers, caches, credentials, network. So give each its own port and database file, copy only development settings, and before removing one check for uncommitted, unpushed and ignored files:

```sh
git worktree list
git worktree remove <path>   # refuses if there are modified or untracked files
git worktree prune
```

T3, Codex and Claude Code already create worktrees. Use theirs; don't script your own.

## Token efficiency

1. One task per thread. A new topic gets a new thread, started from a short written handoff.
2. Within a task, don't switch model, effort or tool set without reason: it can discard the prompt cache.
3. Keep `AGENTS.md` short: commands, gotchas, limits. Not a tour of the code. Evidence on whether such files help is mixed.
4. Point at files; don't paste them. Ask for summaries with a length cap.
5. Don't fan out to feel busy. Multi-agent runs cost several times the tokens, and coding parallelizes poorly. Start with zero or one child.
6. Lowest model and effort that passes your check. Raise it when it fails, not before.
7. Retry limit: two failed fixes, then stop and use [P-STUCK](prompts.md#p-stuck).

Sources: [research 01](research/01-process-and-models.md) and [03](research/03-security-qa-release.md).

## Don't rebuild what exists

| Need | Already built in |
|---|---|
| Threads, worktrees, diffs, checkpoints, PR watching, scheduling, delegation, remote access | T3 Code |
| Instruction files, skills, subagents, `/review`, `/code-review`, plan mode, hooks | Codex, Claude Code |
| Voice, Projects, memory, connected apps | ChatGPT |

Details and availability: [research 02](research/02-capabilities-and-integrations.md).
