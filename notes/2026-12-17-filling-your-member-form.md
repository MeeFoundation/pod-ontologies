# Filling Your Member Form

*Elepod app behavior — concept summary, 2026-12-17*

## The question

When a member creates or joins a pod, they gain an entry in their own member form, whose shape requires at least a given name. Who fills it in, and can the member bring in more of their contact info from their other pods without retyping it?

## What was decided

- **Only the required fields are filled automatically.** The app fills each field the member shape requires (a given name for every core template; possibly more for a category extension's shape) from the member's own claims about themselves in other pods' member forms, using the value they claim most often, and the most recent one on a tie. With no such claim, the field is left for them to type.
- **More comes only on request.** A **Fill from my other pods** action on the member form lists each field of the graph's `pod:shape` that the member has claimed about themselves elsewhere, and only those; a field the destination shape lacks is never offered. Differing values (an old and a new email) are listed side by side with the pods they come from. Only what the member ticks is written.
- **Only the member's own claims are sources.** Other parties' claims about them are never offered, so these copies carry no `prov:wasDerivedFrom` and never trigger the audience warning of Copying Content Between Pods.
- **Why minimal.** A member form is shared content: every field reaches every member, and every member invited later. The dialog says so, so sharing more than the required fields is always a deliberate choice.
- **The copies are ordinary own claims**, so Editing a Claim Made in Several Pods finds them when a value changes later.

## Where it lives

app-behavior.md's Filling Your Member Form, after Copying Content Between Pods. Joining a Pod and Wikilink-Triggered Pod Creation link to it. No ontology, shape or DataBook changes.
