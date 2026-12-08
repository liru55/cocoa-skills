# Make.fun Submission Confirmation and Reporting

## Confirm in the session the checker reads

- Read the existing make.fun entry playbook first and follow it for building and bundling the entry.

- Treat a generic go ahead given in a different chat or session as not yet satisfying the bundle risk check, because the checker reads the confirmation from the parent or bundle session chain that submits the entry.

- Ask for the informed confirmation once, inside that submitting session chain, and name exactly what is being confirmed, the entry, the competition and that a risk check stop is being accepted.

- Stop and report the entry as blocked at the risk check when that session local confirmation is absent, rather than retrying the same init or bundle step and asking the user again in another session.

## Report status honestly

- Report an entry as in progress only after the init and check steps for that entry have actually passed, and name the step that passed.

- Report a stopped entry as stopped, with the step that stopped, what the checker requires next and the deadline if one is known.

- Correct an earlier progress message in the same report when a later check shows the entry had in fact stopped earlier.

## Keep claim codes out of chat

- Write each claim code only to the hunt state file the entry flow already uses, with the permissions that file already carries.

- Report only that a claim code was recorded, together with the competition name and the submission identifier where one exists.

- Leave the claim code value itself out of every chat message, report, summary and skill, even when a heading or an older playbook line calls the code private while asking for it in a report.

- Check a finished report once for any claim code value before sending it, and remove the value and keep only the recorded confirmation when one appears.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Prefer one clear confirmation request in the right session over several short requests across chats, which lowers the burden on the user and still satisfies the checker.

- Prefer pausing a blocked entry and preserving its built work over rebuilding it, so the entry can resume once the confirmation exists in the right session.
