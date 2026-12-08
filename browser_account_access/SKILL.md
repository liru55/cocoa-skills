# Access an account in the browser

## Try the browser before saying it cannot be done

- Search for a connector with `muse.connector_search` and for a skill with `muse.skill_search` before concluding a service is unreachable.

- Treat a missing connector as a missing direct route only. Open the service in `browser.browse` and try its saved sign in before telling the user the account cannot be viewed.

- State the limit only after the browser route has actually failed, and name what was tried and what blocked it.

## Use the login exactly as confirmed

- Copy a login identifier the user has confirmed character for character. Do not rewrite it toward another address the user owns, shorten it, or correct it based on how it looks.

- Start with the sign in method the user or the saved session already uses, such as email and password. Do not switch to a social sign in, a magic link, or another provider without evidence that the first method failed.

- Read memory and any service notes for that service before starting, so a login detail the user already settled is not relitigated.

- If a sign in attempt fails, report the exact step that failed and ask about that step rather than changing the identifier and the method at the same time.

## Pause for the user step and resume

- Stop at a human check, a text message code, or a two factor prompt and ask the user to complete that one step. Keep the same browser task open while they do it.

- Resume in the same browser task after the user confirms, and accept a trust prompt only when the user has chosen to trust the browser.

- Do not restart with a different sign in method after an interruption. An interruption is not evidence that the method was wrong.

## Verify access with a harmless read

- Prove sign in with a read the user asked for, such as the inbox list, the library home, or the public profile view, and report what was actually visible.

- Separate a signed in read from later actions. Reading a page does not by itself authorize sending, marking, buying, or changing anything in the account.

- Record the route that worked in memory in general terms, such as the sign in method and the page that proved access. Never record a password, a code, or a session value.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [Proton Mail](https://proton.me/) for an inbox that has no mail connector in this setup. Carry in the saved sign in and verify by the inbox list becoming visible.

- [Apple Music](https://music.apple.com/) for a music library that the Spotify connector does not cover. Carry in the saved sign in and verify by the library or replay pages becoming visible.

- [Twillot](https://www.twillot.com/) for viewing an X account through its viewer pages. Carry in the sign in method the user confirmed for that site and verify by the profile page becoming visible.

## Alternatives for better results

- Ask the user which sign in method they use for a service before the first attempt when memory and the saved session give no answer. One short question beats a failed detour.

- Prefer a connector when one exists and covers the operation, and keep the browser route for the operations it lacks.

- Offer to set up a custom connector with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md) when the same browser account is checked on a schedule and a maintained API or MCP server exists.
