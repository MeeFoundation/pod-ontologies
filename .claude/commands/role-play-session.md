---
description: Role-play a continuous session with the Elepod Assistant against the example pods, whose state (recorded values, executed plans, memory) carries from turn to turn, using the session prompt in assistant.md's Testing the Assistant section
---

Start a session simulating Alice's Assistant chat window. The prompt is the two blockquotes in the **Testing the Assistant** section of `assistant.md`: the one beginning "Role-play the Elepod Assistant", as modified by the one beginning "Continue a session of the Elepod Assistant". Read both from the file each time; never copy them into this command or paraphrase them, so that an edit to `assistant.md` takes effect on the next run. The layout of a session's folder is in `assistant-sessions/README.md`.

1. Read the two prompts and `assistant-sessions/README.md`, then reply with one line, out of role, saying the chat is open and waiting for Alice's first message. If this conversation has already seen earlier test or session records or discussed the expected answers, add one line saying so, since that knowledge can leak into the role-play.
2. When Alice's first message arrives, create `assistant-sessions/<name>/`, named from it as the README says, with an empty `transcript.md` and a `state.md` whose Today is the real date, Memory empty, Activity Log empty and Latest Plan `none`.
3. From then on every message from the user is Alice's next turn in the chat. Reply as the Assistant does, action lines and plan cards included, and nothing else, and update `state.md` and `transcript.md` after every reply, as the prompt says.
4. A message in square brackets is a stage direction, not Alice's:
   - `[break]` or `[break <n> days]`: Alice closes the app and comes back that many days later (default 1). Add `## Break — YYYY-MM-DD` to `transcript.md`, move Today in `state.md` to that date, and confirm in one line out of role.
   - `[end]`: step out of the role for good. Give a short summary as yourself: the session's folder, its number of turns and breaks, the Memory, and the Activity Log entries in a few words each. Then list what is worth a look across the whole session — a wrong or unsupported fact, a reply that breaks an instruction, state a later turn should have used and did not (a remembered preference ignored, a recorded value not found, a second getting-to-know-you question in one session) — and say where each fix belongs: the instructions, the ontology or the example data, never the prompts. Do not commit.

   Any other message that is plainly not Alice's, such as a question about the role-play itself, is answered out of role; the session stays open, and the next message from Alice continues it.
