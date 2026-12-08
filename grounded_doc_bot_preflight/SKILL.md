# Grounded Document Bot Preflight

## Build the regression set first

- Collect real user phrasings before tuning retrieval, including the exact wording that failed in live testing.

- Include all hiragana names, katakana variants of the same name, names with spaces, and form names written in both prefix and suffix order.

- Include questions whose answers live inside bullet lists, questions that need a structured table, and questions the bot must refuse because the source withholds them as spoilers.

- Keep the expected source passage or table beside each query so a pass means the right evidence was found, not only that an answer sounded plausible.

## Normalise for matching only

- Normalise kana variation, long vowel marks and spaces in the matching key while keeping the displayed name and the stored source text unchanged.

- Add alias keys for form names in both orders instead of relying on one canonical string.

- Tokenise Japanese by segmentation or character n grams rather than whitespace alone, because whitespace splitting silently misses most Japanese queries.

- Test the score threshold against short all hiragana names before shipping, and lower or rescale it when a real name falls just under the cutoff.

## Check excerpt and source integrity

- Split source documents so bullet items survive chunking and reach the model, instead of splitting only on blank lines.

- Dedupe repeated passages before prompting and check that citations point at distinct evidence.

- Verify structured data against the correct source table for the actual variant in use, and record row and species counts after any replacement so a vanilla table is never shipped for a modified game.

- Re-run the regression set after every data replacement, not only after code changes.

## Ground the fallback and the retries

- Try exact and alias matching first, and use a model based fallback only when that matching misses.

- Ground every fallback answer in retrieved passages and refuse when no passage supports the answer, rather than answering from model memory.

- Retry a provider overload with a downgrade or fallback model path, and distinguish an overload from an invalid key in the error the user sees.

- Keep secrets only in the server side environment file with restricted permissions, never in the repository or in chat output.

## Make event handling idempotent

- Key each outbound reply to the triggering event and record it before sending, so a duplicate event delivery produces one visible post.

- Test thread creation and forum auto reply paths with a doubled event, and confirm the second delivery is dropped.

- Restrict auto replies to newly created threads in the intended channels, and ignore bot messages, with cooldowns and truncation for long inputs.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ship behind a small live test with the user only after the regression set passes, so remaining failures are new classes rather than repeats of known ones.

- Add each newly reported failure phrasing to the regression set before fixing it, so the fix is proved against the report that exposed it.
