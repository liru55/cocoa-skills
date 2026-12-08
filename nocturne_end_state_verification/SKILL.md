# Nocturne End-State Verification

## Define the end state before you act

- Write down the observable end state before you code the action, such as the player standing at the destination, the leve marked complete, the item count changed, or the dialogue advanced to the next page.

- Name the exact value you will read to prove that state, such as a position, a count, a quest flag, or a dialogue page, and name where that value comes from.

- Treat any action without a named end state as unfinished design, and do not start coding it until the end state is written down.

## Treat intermediate signals as not done

- Treat a window existing, a call returning, a status of executing, or a handler being scheduled as not done, because each of those can appear while the real work never happened.

- Check the end state after the action, and report success only when the check passes.

- Count the thing the user asked to count, such as high quality items, and read the count back from the game state instead of assuming the count from the request.

## Give every async operation a timeout and a log

- Give every async operation a timeout in seconds, and log one line when the timeout expires with the operation name, the expected end state, and the last observed state.

- Log one line when an operation starts and one line when its end state is confirmed, so a silent wait always leaves a trace.

- Never let an operation wait without a timeout, because a wrong lookup table or a mismatched name can then return executing forever with no error.

## Latch hands off after repeated no-effect attempts

- After a small number of consecutive attempts that change nothing observable, stop trying, log the stop, and leave the game state to the player.

- Check the precondition before each retry, such as whether the player is already standing on the destination shard, whether the item is still valid to hand over, or whether the target still exists.

- When a retry would repeat the same action against the same unchanged state, change the plan instead of repeating the action, such as re-reading the target or asking the scheduler for a fresh handler.

## Available connectors

- A read-only game-state connector or API, where one is available, for reading in-game state to check the end state.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Check the precondition before you start, such as whether the player is already at the destination, so a useless trip never starts.

- Prefer a fresh read of the game state over a cached value when you decide whether to retry, because a cached value can hide that the state already changed.

- Prefer one combined log line per operation over a log line per tick, so the log stays readable while the operation runs.
