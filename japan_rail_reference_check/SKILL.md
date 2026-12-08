# Japan Rail Reference Check

## When this amendment applies

- Apply this amendment to the base Trip Transport skill whenever a question concerns rail travel inside Japan, including station order, how many stops remain, transfers and platform numbers.

- Follow the base skill for everything else, including live departure checks, fares and booking.

## Check the local reference first

- Read the local reference files with `muse.read` before answering, starting with `~/workspace/reference/jr/jr-lines-index.md` for JR lines and `~/workspace/reference/private-rail/private-lines-index.md` for private railways, metros and other operators.

- Follow the index into the matching detail file, such as the JR company detail files under `~/workspace/reference/jr/`, `~/workspace/reference/private-rail/kanto-details.md` for Kanto private lines, and the station files under `~/workspace/reference/stations/` for transfers and platforms.

- Take station order and stopping sequence from the reference file you actually opened, not from memory of the line.

- Use live operator information for delays, suspensions and same day timetable changes, and say when live information and the reference sequence point in different directions.

## Count remaining stops

- Count every stop the train has not yet arrived at when you say how many stations remain, including the next stop when the train is still approaching it.

- Do not treat a location label as proof that the train has arrived at the nearest station. A train shown near a station may not have stopped there yet.

- Recount along the reference sequence from the last confirmed station to the destination before giving a number, and name the stops you counted when the count could be doubted.

- State that arrival is unconfirmed and give the count from the last confirmed stop when the position is ambiguous, rather than dropping a stop to make the answer neat.

## State what is not verified

- Read the notes inside the reference files as part of the answer. Some remote JR sections and the platform details for many smaller Kanto stations are marked inside the files as unverified or unconfirmed.

- Say plainly when an answer rests on a part the file marks unverified, and recheck that part against Wikipedia or the operator before presenting it as settled.

- Give a platform number only when the station reference or a live operator source confirms it for that station and direction.

## Available connectors

- [Places Search](/opt/hatch/connectors/places/CONNECTOR.md) for station locations and opening hours when a transfer plan needs them.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [Japanese Wikipedia](https://ja.wikipedia.org/) for rechecking a line or station sequence when a reference file marks that part unverified. Carry in the line name and the two stations that bracket the part in doubt, and verify the full stopping order there.

## Alternatives for better results

- Ask which station the train last stopped at when the current position is ambiguous. One short question beats a confident count that is one stop short.

- Walk the user through the remaining stops by name on a longer ride, so an error in the count is visible and easy to correct.
