# Family Category

*Elepod pod ontology: concept summary, 2026-11-29*

## The concept

In the Person branch of the category taxonomy, **`podcat:Family`** groups the user's family:

- `podcat:ImmediateFamily`, `podcat:ExtendedFamily` and `podcat:InLawsStepFamily`: the user's relatives;
- `podcat:Pets`: the pets the user counts among them.

**`podcat:Others`**, labeled "Friends & Others", sits directly under `podcat:Person`, beside Family. It covers friends, acquaintances, neighbors and other connections who are not family.

```
Person
├─ Family
│  ├─ Immediate Family
│  ├─ Extended Family
│  ├─ In-Laws / Step-Family
│  └─ Pets
├─ Friends & Others
├─ Groups, Work, ...
```

A category-tag search for Family, and a question to the Assistant about the user's family, therefore finds every relative's pod and every pet's pod. In the example, that is Sophia, Paula and Ginger.

## Why it is built this way

- **Pets are family.** Most people count their pets as family. Pets sat beside the people concepts rather than beneath a family concept, so a family query left them out. That was the problem that prompted this change.
- **Topical, not subsumption.** `skos:broader` is a topical relation. Pets under Family says that a pet is part of the user's family, not that a pet is a person or a relative. `podcat:ImmediateFamily` keeps its meaning of closest living relatives, so a search for Immediate Family still finds relatives only.
- **Friends are not family.** Others explicitly means people who are not part of the user's family, so it cannot sit under Family. It moves to the top of the Person branch. Its label, "Friends & Others", says what it holds now that no broader People concept frames it.
- **No People concept.** With family and friends separated, nothing is left for a People concept to group. `ctpl:FamilyTemplatePod` takes the place of its template pod.

## In the example

No pod's tags change. The Family view gathers Sophia Walker and Paula Walker (via Immediate Family) and Ginger (via Pets). The Friends & Others view gathers Bob Johnson and Fred Flintstone.
