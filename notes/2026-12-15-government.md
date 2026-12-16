# Government as a leaf

*Elepod pod categories — concept summary, 2026-12-15*

## The question

Once IDs & Legal became an area, Government sat beneath it with a Federal / State / Local level below that: IDs & Legal → Government → Federal → Passports. Did Government, and the level under it, still carry their weight?

## What was decided

- **Federal, State and Local are removed.** They sorted pods by which level of government issued them, which is how governments organize themselves, not how a person looks for a document: one looks for "my passport", not "my federal documents". The split was also specific to the United States, and it put the most-used documents three levels below their area.
- **The five document concepts sit directly beneath IDs & Legal**: Social Security Numbers, Passports, Birth Certificates, Driver's Licenses and Marriage Licenses, with their templates and forms unchanged.
- **Government stays, as a leaf**, for dealings with government agencies that no more specific category covers, one pod per program or matter: benefits such as Social Security and Medicare, voter registration, jury duty, permits, local courts and town services. It points to the document concepts beside it and to Taxes, and Taxes points back.
- **The rule for surrendered and expired documents** moves from Government's description to IDs & Legal's, since it applies to the documents now beneath IDs & Legal directly.
- **One diagram instead of two**: `gov-federal.png` and `gov-state.png` give way to `ids-legal.png`, a view of IDs & Legal drawing all five document pods. The example now has 13 diagrams.

## Changes

- `pod-categories.ttl`, `pod-category-templates.ttl`: three concepts and their templates removed, five concepts moved, and the IDs & Legal, Government and Taxes descriptions.
- `README.md`: the IDs & Legal block, the Taxes pointer, the template count (now 132), and the tag-kind examples in the subject tables, which also now read Money rather than Finances.
- `example.md`: the summary table and the identity-document sections, now carrying one image.
- `integrity.md`: the diagram list, its count, and PNG-10's diagram table.
- `CLAUDE.md`, `core-files.md`, `other-ontologies.md`: the diagram count, the template count, and the Marriage Licenses parent.
