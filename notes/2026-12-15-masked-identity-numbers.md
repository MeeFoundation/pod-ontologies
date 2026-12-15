# Masked Government Identity Numbers

*2026-12-15. Settles open item Assistant 1, "Which values besides credentials are withheld from the model".*

Credentials stay fully withheld from the Assistant's language model. Government identity numbers get a middle tier: **masked by default, revealed on request**.

- **The fixed list.** A Social Security number (`cco:ent00000008`), a driver's license number (`cco:ent00000065`) and a passport number (`cco:ent00000066`). The list lives in assistant.md's Each Turn's Context, naming those three designator classes; no ontology annotation marks them. No other value is masked (open item Assistant 3 asks about card and account numbers).
- **Masked.** Such a value reaches the context, and every action result, as a placeholder plus its last four characters, enough to tell two records apart and for the user to confirm which is meant.
- **Revealed on request.** A new action, `reveal_value`, returns the full value for one turn. The Assistant calls it only when the user's own message asks for that number itself. The app cannot check that intent, so it logs each reveal in the activity log, where the user can see it; the entry has no Undo, since a reveal changes nothing.
- **Filing without revealing.** A plan step names a masked value by its id, and the app writes the full value when the step runs, so the Assistant can copy a number into another pod without seeing it.
- **Typed numbers are recorded.** A number the user types into the Assistant chat has already reached the model by the user's choice, so the Assistant records it like any claim. This is what keeps assistant.md's auto-filing example, the daughter's Social Security number, working, and is the difference from a typed password, which is never recorded from the chat.
- **ACRs.** A new row: seeing the full value of a government identity number is allowed only when the user's message asks for it, each reveal logged, in the first release and later.

Withholding the numbers outright was rejected because the Assistant could then never answer a query for one. Leaving them unmasked was rejected because they would reach the model, and the third party that may host it, every time a pod holding one is read for any reason.

Written into assistant.md's [Each Turn's Context](../assistant.md#each-turns-context), [Undo and the Activity Log](../assistant.md#undo-and-the-activity-log), the Assistant Instructions text, [Direct Actions](../assistant.md#direct-actions) and [Assistant Control Rules](../assistant.md#assistant-control-rules).
