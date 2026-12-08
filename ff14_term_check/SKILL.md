# FF14 Term Check Before Translating

## Trigger on any FF14 term, not only translation jobs

- Run this check whenever an FF14 term in English, or a Japanese rendering of one, will appear in your reply, in any context such as plugin explanations, blog articles, guides, chat and summaries of English sources.

- Run it before translating, not after drafting, and especially when the only source at hand is an English web page, plugin description or search result.

- Treat system and category words as terms too, such as Deep Dungeon, Variant Dungeon, duty, trial and raid names, job names, action names, item names, place names, status names and content names.

## Search the local database first

- Search the terminology database at `~/workspace/reference/ff14-term-db/ff14_term_db.json` with the helper `python3 ~/workspace/custom-skills/ff14_term_check/scripts/search_term.py "<term>"` and read its output before choosing a Japanese rendering.

- Search the full English phrase first, then its distinctive constituent words, because a system term may not exist as a standalone entry.

- Read category and kind fields and place name suffixes in the hits, because system terms often appear there, for example the category FF14ディープダンジョン and place entries ending in [ディープダンジョン] for The Palace of the Dead, Heaven-on-High, Eureka Orthos and Pilgrim's Traverse.

- Use the Japanese value from a matching entry exactly as written, including katakana, middle dots and official abbreviations, and reuse that same rendering every time the term repeats in the reply.

## When the database has no answer

- Fall back to an official Japanese source, such as the official job guide, the official site or Lodestone, when the database has no matching entry.

- Say plainly that the database had no entry and name the fallback source you used, instead of presenting a literal translation as if it were official.

- Never coin a literal translation of an FF14 proper noun or system term from its English words, such as rendering Deep Dungeon as 深層ダンジョン, without first completing the searches above.

## Verify before sending

- Scan the finished reply for every FF14 term you rendered into Japanese and confirm each one was checked in this pass, not remembered from the English source.

- Correct any unchecked rendering before sending, and when the user corrects a term, re-run the search for that term and for neighbouring terms from the same passage, because one literal translation usually means others are nearby.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Combine this check with the game_plugin_csv_localization skill for plugin CSV files, where this skill supplies the official terminology and that skill supplies the blank and column rules.
