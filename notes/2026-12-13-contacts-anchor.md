# The Contact Card Anchor

*Elepod pod ontology — concept summary, 2026-12-13*

## The question

On export, the Apple Contacts connector stamped each card with `X-TPOD-PERSON-IRI`, the person's IRI, so that re-importing the card would update that person rather than create a duplicate (open item Apple Contacts #2). But an IRI means something only in the user's own copy of the app: other people's IRIs are minted locally, and `:Self` is never exposed and is the same in every copy. A card that reached another user's app could be matched to the wrong person, and the user's own card could be matched to the receiving user themselves. The `TPOD` in the field name was also unconfirmed.

## What was decided

- **The fields are named `X-ELEPOD-…`.** `X-ELEPOD-PERSON-IRI` holds the person's IRI.
- **An instance id goes beside the IRI.** `X-ELEPOD-INSTANCE` holds a random identifier for the user's copy of the app, the same on all of their devices and after a restore from backup. The anchor is honored only when the instance id matches. A card from another copy of the app is imported as an unanchored card, matched to a person only once the user confirms it.
- **The user's own card carries no anchor.** Neither field is written on the card exported for `:Self`. On import, the app recognizes the user's own card as the one the address book marks as the user's own (Apple Contacts' My Card), and otherwise handles it like any unmatched card.

## Still open

How an exported value's vCard label is chosen (Apple Contacts #1).

## Files changed

- `notes/apple-contacts-connector.md`: the Anchor Strategy section and the summary table
- `notes/open-items.md`: Apple Contacts #2 removed, and the items after it renumbered
