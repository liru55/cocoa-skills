# Delegated Work Verification

Delegated work fails silently when an agent ends with no report and the caller assumes the work happened. Require a written result and filesystem evidence for every delegation, and treat a missing result as work not done.

## Give every delegation a completion contract

- Name the result file path in the delegation request and require the agent to write it before ending.

- List the evidence the result must contain, such as files changed, build output, and measured numbers.

- State what counts as done in the request, and state that an empty result or a missing result counts as not done.

- Ask for a short status note at each checkpoint on long work, naming what finished, what is still running, and what is blocked.

- Keep the delegation small enough that one result file can describe it, and split larger work into separate delegations with separate results.

## Verify before you believe a report

- Read the result file first, and check the filesystem for the changes it claims before reporting completion to the user.

- Re-run the key check yourself when the claim matters, such as a build, a test run, or a measured number.

- Compare each claimed number with the actual output it came from, and do not repeat a number you have not seen in that output.

- Treat an agent that ended with no report as work not done, and redo the work or re-delegate it with the same contract.

- Record a redo as a redo in your status to the user, and name what the first attempt left undone.

## Keep progress visible during long work

- Send a short status update at each checkpoint, even when nothing finished, so the user can see the work is moving.

- Name the current step, the next step, and the next time you will report, in each update.

- Report a blocked step as blocked with the reason, and do not wait for the user to ask before saying so.

- When a delegation ends silently, say so plainly in the next status update instead of presenting partial progress as completion.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Do small work directly instead of delegating it, when the delegation and verification would cost more than the work itself.

- Ask the agent to report a partial result with its evidence when it cannot finish, so the next attempt starts from verified ground instead of from zero.
