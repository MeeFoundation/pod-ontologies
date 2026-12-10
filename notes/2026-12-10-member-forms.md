# Member Forms

*Elepod pod ontology — concept summary, 2026-12-10*

## The question

In a role-play session, Alice told the Assistant she had met Bugs Bunny at the office. Its plan created a pod tagged Colleagues and then had to add a Contact Info form by hand, because the Colleagues template declares no tool. Should the person-relationship templates declare a Contact Info form?

## What was decided

- **Templates stay as they are.** A pod's member graphs are themselves a form, a built-in one, so a person who is a member of the pod already has a place for every member's claims about them. A declared Contact Info form would give one claimant's claims about a member two places. The form is needed only when the pod is about someone who is *not* a member, and that's a fact about the pod, not its category, so the app or the Assistant adds it by hand.
- **Member form** names the built-in kind. Every pod has one member form for each member, holding every claimant's `pod:MemberGraph` about that member (`pod:subject`). A `pod:Form` tool is a **form**, or **other form** where the two need telling apart, with `pod:FormGraph`s about its `pod:formTopic`. Graph and form are different terms: a graph is one claimant's claims, and a form gathers every claimant's graph about one topic. A member form is not a tool: there is no `pod:tool` node for it and it has no id. README.md has a new Terminology section that defines all four terms.
- **The UI's Member Info area is renamed the Member Forms area.** app-behavior.md's permissions heading is now Tool & Member Form Permissions.
- **When a form's topic joins, its graphs move.** Each graph in a form whose topic is the joining person, and whose shape is the member shape, becomes a member graph in that person's member form, keeping its claimant. The form tool is then removed and block links to it are redirected. A form with any other shape stays. This is app-behavior.md's new When a Form's Topic Joins. It settles the open item about an imported contact who later joins.
- **The diagram legend changes.** The square is now "Other Form", the box holding the circle and octagon is "Member Forms", and the document icon is "File", since it marks a graph's files as well as attachments. integrity.md's PNG-8 and PNG-11 describe the new labels.

## Files changed

| File | Change |
|---|---|
| `README.md` | new Terminology section; "Member Forms area" in Tools; Contacts connector wording |
| `pod.ttl` | `pod:Tool` and `pod:MemberGraph` comments; versionIRI 10.14.0 |
| `app-behavior.md` | permissions heading renamed; new When a Form's Topic Joins |
| `assistant.md` | link to the renamed heading |
| `integrity.md` | PNG-8 and PNG-11 legend labels |
| `notes/open-items.md` | contact-joins question settled |
| 13 example diagrams | legends relabeled by hand |
