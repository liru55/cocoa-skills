# Localize a Game Plugin CSV from Reference Files

## Learn the style from the references

- Read the target CSV and every reference CSV the user supplies with `muse.read` before translating anything.

- Infer the house style from the references, including which kinds of entries they translate, which they leave blank, and how short labels differ from full sentences.

- Build terminology from the references and from the official target language terms for the game the plugin belongs to, and reuse the same rendering every time a term repeats.

## Decide what stays blank

- Leave an entry blank when the references leave the same kind of entry blank, even when a translation would be easy.

- Leave slash commands, code parameters, placeholders and author credits untranslated, following the pattern the references set.

- Leave proper names, product names and short job or stat abbreviations untranslated when the references keep them in the original language.

- Copy a row that is already in the target language into the target column unchanged, and translate only the foreign language part of a mixed row.

## Fill only the target column

- Write each translation into the target column the user named and take the source text from the column they named, which in these files is the column just before the target.

- Change no other column, no row order and no row count, so the file still loads exactly as it did before.

- Preserve interface identifiers that follow the visible text, such as the parts after ## or ### markers, character for character.

- Keep proper names that the user must type as command parameters (for example action or duty names inside quotes in command examples such as /pvpac "Glare IV") in English, even when an official Japanese name exists; translating them breaks the command. The user reverted a full term-database audit of DailyRoutines on 2026-11-16 for exactly this reason.

- Keep numbers, values and state words inside debug or status strings unchanged while translating the words around them.

## Verify and report the counts

- Read the finished file back with `muse.read` and confirm the source column and every other column match the original.

- Count the rows translated and the rows left blank, and group the blank rows by kind so the user can spot a wrong call quickly.

- Report the counts, the kinds left blank and any row where the reference style gave no clear answer.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask the user for one more reference file when the supplied references disagree on a term or on what stays blank, rather than guessing a new house rule.

- Translate one small file first and let the user react to it before applying the style to a larger batch in the same session.
