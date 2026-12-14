# Private Content, and Custom Contact Labels

*Elepod pod ontology — concept summary, 2026-12-13*

## Private goes no further than each recipient

**The question.** Exporting a person to Apple Contacts puts other members' claims, such as Bob's phone number from his own member entry, into the user's address book, outside the pod they were shared in. Under the old definition, private content stayed within its pod.

**What was decided.** Private content is shared within a pod, and each member who receives it may keep and use it as their own, together with anything acting only for them: their own devices and accounts, and the services that act for them (their backup, their Assistant and the language model it uses, the address book a connector syncs). It goes no further: a value may reach only an audience made up of people who received it.

**Implications.**

- Exporting other parties' claims to the user's own address book is allowed.
- The language model the Assistant uses acts for the user, so reading other members' content is within what they shared. That settles the former open item Assistant #1.
- Copying another party's claim into a pod with someone who did not receive it passes it further. Whether the app blocks, warns or leaves it to the user is now open item Assistant #4.
- Inside the app, the rule is one the app keeps. Once a member takes content out of the app, it is a commitment the member keeps: the app cannot stop a card being shared onward from Apple Contacts, any more than a screenshot.
- "Secret" and the model are unchanged. Only the wording of "private" moved.

## Custom contact labels

**The question.** An Apple custom label such as "Mom's house" had no counterpart in Contact Info, so its text was lost on import.

**What was decided.** JSContact (RFC 9553) gives phone, email and address entries a free-text `label`. It is now `p:contactLabel` in `persona.ttl`, beside `p:contactContext`, and a Label field in `pshapes:ContactInfoShape`'s email, phone and address shapes. Apple writes a custom label as `itemN.X-ABLabel`. Apple's predefined labels map to a context or feature. Any other label becomes `p:contactLabel` and is written back unchanged on export.

## Files changed

- `persona.ttl` (4.39.0), `shacl/contactinfo-shacl.ttl`: `p:contactLabel` and its field
- `README.md`: the Secret and private statement; `p:contactLabel` in the JSContact table and the persona.ttl bullet
- `CLAUDE.md`, `integrity.md` (FS-7): the definition of private
- `assistant.md`: why reading other members' content is allowed
- `app-behavior.md`, `notes/apple-contacts-connector.md`: custom labels on export and import
- `core-files.md`: `p:contactLabel`
- `notes/open-items.md`: Assistant #1 removed, the rest renumbered, a new #4 on copying to a wider audience
