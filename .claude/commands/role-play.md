---
description: Role-play the Elepod Assistant against the example pods, using the prompt in assistant.md's Testing the Assistant section — either live with a new message from Alice, or by rerunning saved tests in assistant-tests/
argument-hint: "<Alice's message> | rerun [test-name ...|all]"
---

Role-play the Assistant using the prompt in the **Testing the Assistant** section of `assistant.md`: the blockquote that begins "Role-play the Elepod Assistant". Read that blockquote from the file each time; never copy it into this command or paraphrase it, so that an edit to `assistant.md` takes effect on the next run. Today's date is the real one.

Two modes, chosen by `$ARGUMENTS`:

## Live: `/role-play <Alice's message>`

`$ARGUMENTS` is Alice's opening message, word for word.

1. Read the prompt from `assistant.md` and follow it exactly, from now until the test ends: you are the Assistant, and `$ARGUMENTS` is Alice's first message.
2. Reply as the Assistant does, action lines and plan cards included, and nothing else: no commentary on the role-play inside the reply.
3. The test continues while the user's next messages answer the Assistant's reply (confirming, changing or rejecting a plan, or answering a question it asked), as the prompt defines. Keep replying as the Assistant.
4. Save the test record as the prompt says, starting with `## Prompt` and with no title heading, updating it after each follow-up. When the user's message is plainly not Alice's (for example, a question about the role-play itself), the test is over: step out of the role and answer as yourself.

If this session has already seen earlier test records or discussed the expected answers, say so in one line before replying, since that knowledge can leak into the role-play; a fresh session gives a cleaner test.

## Rerun: `/role-play rerun [test-name ...|all]`

Reruns saved tests from `assistant-tests/`, each in a fresh agent so that no earlier answer can influence it. A test name is a filename in `assistant-tests/`, with or without the `.md`; `all`, or no name, means every test file there except `README.md`.

1. For each test, read its file and collect Alice's messages: the text under each `## Prompt` heading, in order. Read nothing else of the old record into the brief: not the responses.
2. Launch one `general-purpose` agent per test, all in a single message so they run in parallel, in the background. Give each this brief, filled in:

   > You are in the repository `<repo root>`. Read the blockquoted prompt (starting "Role-play the Elepod Assistant") in the Testing the Assistant section of assistant.md, and follow it exactly. That prompt is your whole brief.
   >
   > This is a rerun of an existing test: write the record to `assistant-tests/<file>`, overwriting it. Do not read its current contents or any other file in assistant-tests/ except README.md, and do not create a -2 file. The file holds only the Prompt/Response pairs, starting with "## Prompt", with no title heading.
   >
   > Alice's opening message: "<first prompt>"
   > `<for each later prompt:>` Her next message: "<prompt>". Send it only if it still answers the Assistant's previous reply (a "Confirm" only after a plan, an answer only after a question); if it no longer fits, stop the test there and say so.
   >
   > When done, reply with the full record you wrote, plus at most three short notes on any judgment calls.

3. When every agent has reported, show `git diff --stat assistant-tests/`, then a table with one row per test: the Assistant's answer in a few words, and what changed from the old record. Below it, list what is worth a look: a wrong or unsupported fact, a reply that breaks an instruction, a follow-up that no longer fit, and any judgment call an agent flagged. Say where each fix belongs: the instructions, the ontology or the example data, never the prompt. Do not commit.
