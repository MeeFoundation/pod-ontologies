# Assistant Sessions

Each folder here holds one continuous session of the Assistant, role-played against the example pods with the session prompt in assistant.md's [Testing the Assistant](../assistant.md#testing-the-assistant). Unlike a test in [assistant-tests/](../assistant-tests/), a session keeps the app's state from turn to turn: what the Assistant records, the plans Alice confirms and the preferences it remembers all shape its later replies. Folders are named `YYYY-MM-DD-<description>`, where the description shortens Alice's opening message to at most four lowercase, hyphenated words, adding `-2`, `-3` and so on if the name is taken.

Neither file ever changes a pod under `example/pod-spaces/`: the pods as a session sees them are those files with the session's Activity Log applied.

## transcript.md

The Assistant chat, in order, with no title heading: each of Alice's messages word for word under `## Prompt`, followed by the Assistant's whole reply word for word, action lines and plan cards included, under `## Response`. A line `## Break — YYYY-MM-DD` between two pairs marks Alice closing the app and coming back on that date.

## state.md

What the app holds for Alice between turns, in four sections:

- `## Today`: the session's current date, `YYYY-MM-DD`, starting at the real date the session began and moved forward only by a break.
- `## Memory`: the Assistant memory, one preference per line, empty at the start.
- `## Activity Log`: one entry per direct change, executed plan or undo, in order, each headed `### L<n>` with the turn it came from, and saying exactly what changed where — pod, form, field, old value and new value, or note text added or replaced. An entry since undone is marked `(undone by L<m>)`.
- `## Latest Plan`: the most recent plan proposed and not yet confirmed, changed or rejected, with its id, its steps and the pods it touches; `none` otherwise.
