# How to Use `/role-play-session`

*Elepod Assistant testing — how-to, 2026-12-10*

`/role-play-session` lets you hold a running conversation with Alice Walker's Assistant before the app exists. Claude Code plays the Assistant, following the instructions in [assistant.md](../assistant.md) exactly, against the example pods under `example/pod-spaces/`, and you play Alice. Unlike `/role-play`, where every test starts from a clean slate, a session remembers: values the Assistant records, plans Alice confirms and preferences it is told to remember all carry forward and shape its later replies. That makes it the way to test what only shows up over time — whether a remembered preference is honored, whether a value recorded three turns ago is found again, whether the Assistant asks a getting-to-know-you question more than once a session. No pod or other repository file is ever changed; the session's effects live only in its own folder.

## Starting a session

1. Open Claude Code in the repository root. Use a fresh conversation if you can: anything the conversation has already seen about earlier tests or expected answers can leak into the role-play, and the command warns you when that is the case.
2. Type `/role-play-session`. Claude reads the session prompt from assistant.md's [Testing the Assistant](../assistant.md#testing-the-assistant) section and replies with one line saying the chat is open.
3. Type Alice's first message, for example `Who is in my family?`. The session's folder is created from it, `assistant-sessions/YYYY-MM-DD-<description>/`, the description shortening that message to at most four words.

## Talking to the Assistant

From then on, everything you type is Alice speaking in her Assistant chat. Mix the three kinds of thing a user does:

- **Ask**: `When does my passport expire?`
- **Tell**: `My favorite coffee is an oat milk flat white.`
- **Request**: `Tag Ginger's pod as Pets.`

The reply is exactly what the app would show: the Assistant's text, plus an action line for anything it records directly, or a plan card ending in **Confirm**, **Change** and **Reject** for anything that needs Alice's approval. Answer a plan card in words, as Alice would — `Confirm`, `Change the date to March 3`, `No, don't do that`. A confirmed plan takes effect only if the pods it touches have not changed since it was proposed.

## Stage commands

A message in square brackets is a stage direction to Claude, not something Alice says.

| Command | What it does |
|---|---|
| `[break]` | Alice closes the app and comes back the next day. A `## Break — YYYY-MM-DD` line is added to the transcript, Today in `state.md` moves forward one day, and the next message begins a new chat session. Memory and the Activity Log carry over. |
| `[break <n> days]` | The same, moving Today forward `n` days, e.g. `[break 30 days]` to see how the Assistant treats a date that has since passed. |
| `[end]` | Claude steps out of the role for good and summarizes the session: its folder, the number of turns and breaks, what is in Memory, and each Activity Log entry in a few words. It then lists anything worth a look — a wrong or unsupported fact, a reply that breaks an instruction, state a later turn should have used and did not — and says where each fix belongs: the Assistant instructions, the ontology or the example data, never the prompts. Nothing is committed. |

Any other message that is plainly not Alice's, such as a question about the role-play itself, is answered out of role and the session stays open; your next message as Alice continues it.

## What a session leaves behind

Each session's folder, laid out as [assistant-sessions/README.md](../assistant-sessions/README.md) describes, holds two files, both rewritten after every reply:

- **`transcript.md`** — the chat, word for word: each of Alice's messages under `## Prompt`, each reply under `## Response`, with `## Break` lines between.
- **`state.md`** — what the app holds for Alice between turns: **Today**, **Memory**, the **Activity Log** of every change, executed plan and undo (each saying exactly what changed in which pod), and the **Latest Plan** still awaiting an answer.

The pods as the session sees them are the files under `example/pod-spaces/` with the Activity Log applied in order, so you can read `state.md` at any point to see exactly what Alice's app now holds.

## Tips

- Plant something early and test it later: tell the Assistant a fact or a preference, `[break 5 days]`, then ask a question that depends on it.
- Undo is part of the test: ask the Assistant to undo a change and check that the Activity Log marks the entry as undone.
- When the Assistant gets something wrong, fix the instructions in assistant.md, the ontology, or the example data — never the prompt in Testing the Assistant, which supplies only what the app would. A design question the session raises goes in [open-items.md](open-items.md).
- To run a single self-contained test instead, saved to `assistant-tests/` and rerunnable later, use `/role-play <message>`.
