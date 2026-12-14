# Copying Content to a Wider Audience

*Elepod pod ontology — concept summary, 2026-12-13*

## The question

Private content may go only to people who received it. Copying another party's claim into a pod with someone who never received it passes it further. Open item Assistant #4 asked whether the app should block such a copy, warn about it, or leave it to the user; whether the Assistant ever proposes one; and whether a copied value keeps its original claimant.

## What was decided

- **A copy is the copier's own claim.** It is written into the member's own graph in the destination pod. A claim stands only in the graph of the party making it, and once the member shows the value to someone new, the member is the one saying it.
- **A copy records its origin.** A value copied from another party's claim carries `prov:wasDerivedFrom`, naming the graph in which that party claimed it. A copy of a copy names the same graph, so the record survives any number of copies, including one routed through a pod only the member holds. A copy of the member's own claim records nothing. The record sits on the value's node, or on an `rdf:Statement` reifying the triple when the value is a literal its subject holds directly. `prov:wasDerivedFrom` was added to `project_files/prov-upper.ttl`.
- **The app warns, then allows.** The original audience is the members of the pod holding the origin graph. A copy into a pod whose members all fall within it is written without remark. Otherwise the app names who shared the value and who will see it for the first time, and writes it once the member confirms. If the origin graph is gone, every other member of the destination counts as new. Blocking was rejected: the member could retype the value, which would skip the warning and drop the origin record.
- **The Assistant proposes such a copy only when asked.** Its plan step carries the same warning, and it never makes the copy as its own recommendation.

## Files changed

- `project_files/prov-upper.ttl` (1.3.0): `prov:wasDerivedFrom`
- `README.md`: Copied values, in the Graphs section
- `app-behavior.md`: a new Copying Content Between Pods section
- `assistant.md`: the plan step's warning, and proposing only when asked
- `notes/open-items.md`: Assistant #4 removed
