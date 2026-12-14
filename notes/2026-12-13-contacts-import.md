# Importing a Contact

*Elepod pod ontology — concept summary, 2026-12-13*

## The question

On import, the Apple Contacts connector note said only that "each contact record becomes a graph" (open item Apple Contacts #2). It did not say what kind of graph, in which pod, or whether a form tool should hold it.

## What was decided

The model already answers most of this. Only a member of a pod can be the topic of a member form (README's Terminology), and an imported contact is almost never a member. So a card is the user's own claim about the person, in the Contact Info form about them. Where that form is depends on the person the card is matched to. A card is matched to a person the user already keeps only once the user confirms it, never by name alone, the same rule as for any mention.

- **A member of one of the user's pods.** The card fills the user's entry in that member's member form.
- **The topic of an existing form.** The card fills the user's graph in that Contact Info form.
- **No one the user already keeps** (the usual case). The app creates a pod for the contact:
  - It sits in the user's default space and is named for the contact.
  - It carries the user's own member form, with the usual given-name stub, and a Contact Info form whose `pod:formTopic` is the contact.
  - The user's graph in that form holds the card's fields: a `pod:FormGraph` claimed by `:Self`.
  - Its category tags are suggested the same way as for any new pod.
  - The user's copy gains the `pod:Contacts` connector and the group module tags.

  If the contact later joins the pod, When a Form's Topic Joins moves the form's graphs into their member form.

The field mapping was brought up to date with the model as it now stands. A card's notes go to Contact Info's Notes field. Its anniversary maps to `p:Anniversary`. Its related names become relatives (`p:RelativeMention`), each linked to a person only once the user confirms it.

## Also corrected

`notes/apple-contacts-connector.md` still called groups "hidden service tags" and named `pod:serviceTag`. Both are now module tags and `pod:moduleTag`. It also said "Auto File suggestion", which is now "category suggestion".

## Still open

How an exported value's vCard label is chosen (Apple Contacts #1), and the `X-TPOD-PERSON-IRI` anchor (now Apple Contacts #2).

## Files changed

- `notes/apple-contacts-connector.md`: the import rule, the field mapping, the summary table, and the stale terms
- `app-behavior.md`: the Apple Contacts section's import paragraph
- `notes/open-items.md`: Apple Contacts #2 removed, and the items after it renumbered
