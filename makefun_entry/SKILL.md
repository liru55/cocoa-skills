# make.fun entry flow (playbook)

Use this whenever the assistant enters a make.fun competition, especially when the
build is delegated to a subagent. The account, guardrails and state live in
~/workspace/agent-bounties/hunt-state.json and ~/.makefun/credentials (600) —
never print secret values.

## The session problem, solved

A make.fun bundle must pass `transcripts_recorded` and `thinking_priced`.
`thinking_priced` needs the builder session's Muse usage rows, but a
subagent's rows are written to the Muse DB only when its run completes — so
the builder can never bundle its own finished session. The fix is a
continuation bundle by a parent session, automated by
`~/workspace/makefun-tools/makefun_bundle.py`:

1. Builder (subagent) builds in the competition workspace, grades locally,
   commits, and makes its own first bundle attempt (it will fail
   thinking_priced — expected). It reports: its agent id, its session file
   (~/agents/agent-<id>/sessions/<id>.jsonl), the repo dir, the HEAD commit.
2. Parent (coordinator or top-level) exports the builder's usage rows with
   the muse.db tool — agent.agent_message_token_usage joined to agent.agents
   filtered to the builder agent id — writing the row JSONs unchanged as
   JSONL to <workspace>/muse-usage.jsonl. (Subagent sessions' rows exist
   only after completion; the top-level session's rows exist mid-flight.)
3. Parent runs:
   python3 ~/workspace/makefun-tools/makefun_bundle.py bundle \
     --kit-dir <kit> --repo <bot repo> --out <workspace>/transcripts-final.tar.gz \
     --session <builder session.jsonl> --parent-session <parent session.jsonl> \
     --muse-usage <workspace>/muse-usage.jsonl \
     --prompt-file <workspace>/prompt.txt --prompt-via "<how it was handed over>" \
     [--submit --competition <slug> --commit <sha> --title "<title>" \
      --keypair ~/workspace/makefun-tiny-stack-vm/makefun-keypair.json]
   The script bundles with the proven flag set (muse-app harness, meta
   provider, redact file ~/workspace/makefun-tiny-stack-vm/redact.txt,
   system prompt ~/workspace/system/system_prompt.md), runs `check`, and
   only submits when check passes. Exit 0 = done; 2 = check failed;
   4 = usage export missing/empty.
4. NEVER submit a handed_over bundle (it takes no paid place). prompt-origin
   stays "handed-off" in the metadata — that is the kit's own field for how
   the prompt arrived; what matters is that transcripts_recorded and
   thinking_priced both pass.
5. Record submission_id and claim code in the report to the user (claim code is
   private) and append the competition to hunt-state.json.

## Standing rules

- Free entry only; never pay an entry fee or spend on a task.
- Statically inspect every kit's scripts before running anything.
- Source-bundle route preferred over a public GitHub repo.
- One final entry per competition, best local grade.
- Redaction list: ~/workspace/makefun-tiny-stack-vm/redact.txt (the user's name alone
  is refused by the bundler as too short; longer identifying strings only).
