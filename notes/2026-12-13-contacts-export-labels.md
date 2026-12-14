# Exporting a Contact: Labels and Claims

*Elepod pod ontology — concept summary, 2026-12-13*

## The question

On export, the Apple Contacts connector note and app-behavior.md said each vCard value "carries the label of the graph it came from" (`work`, `home`). No graph carries such a label, so open item Apple Contacts #1 asked where the label should come from: a category tag of the pod, the pod's name, or a mix. It also asked how a person's graphs are found, and whether graphs claimed by someone other than the user are merged in.

## What was decided

- **The label comes from the value, not the graph.** Contact Info already labels each value with `p:contactContext` (`work`, `home`, `other`, and `billing`/`delivery` on addresses) and, on a phone, `p:phoneFeature`. These are JSContact (RFC 9553) fields, which map onto vCard's `TYPE` in both directions: `work`→`work`, `home`→`home`, `mobile`→`cell`, `other` or none → no type. Category tags and pod names play no part.
- **Labels the model lacks.** An Apple custom label such as "Mom's house" imports as `other`, and its text is lost. `billing` and `delivery` export as custom labels. `text`, `video` and `textphone` have no vCard 3.0 type and are left off the card. The graph keeps them, since a re-imported value already held writes nothing.
- **A person's graphs** are the `pod:MemberGraph`s whose `pod:subject` is the person, plus the `pod:FormGraph`s under any tool whose `pod:formTopic` is the person, across every pod the user holds. Only values with a vCard counterpart are exported, each once.
- **Other parties' claims are included.** What a person says about themselves is often the most current thing the user knows. On re-import, a value already held in any graph writes nothing, and only new or edited values become the user's own claim. A deleted value that another party claims stays in their claim and returns on the next export.

## Files changed

- `notes/apple-contacts-connector.md`: Level 1's export text, the re-import rules, a Labels table, the vCard limits, and the summary table
- `app-behavior.md`: the Apple Contacts section's export sentence
- `notes/open-items.md`: the Apple Contacts section removed, its last item settled, and the Connectors items renumbered
