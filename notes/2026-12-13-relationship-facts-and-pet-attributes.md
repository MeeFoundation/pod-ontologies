# Relationship Facts, and a Pet's Own Attributes

*Elepod pod ontology — concept summary, 2026-12-13*

## Relationship facts with no form

**The question (Assistant #3).** A fact about a relationship itself, such as "we met in 2019" or "we got married in June 2010", fit no form, so the recording rule sent it to the pod's note as prose that no query could read as a date.

**Known since.** A new `persona-ext/` file, `persona-ext/acquaintance.ttl` (prefix `acq:`), defines one property, `acq:knownSince`. Its value is when the claimant came to know the person: an `xsd:date`, `xsd:gYearMonth` or `xsd:gYear`, as precisely as the user can say it. It goes in `persona-ext/` by rule 3 of Where a New Term Goes, because no published vocabulary dates an acquaintance. JSContact and vCard keep only recurring anniversaries (birth, death, wedding). `p:Anniversary` would also need a full date, and it means a date that recurs each year. The property is a field of Contact Info, "Known since", so it is recorded in the form about the person, or in the user's entry in that person's member form. Like every Contact Info value, it is the claimant's own claim, recorded from their side only: nothing is inferred about the other person knowing the user. How they met goes in the same form's Notes, in the user's words.

**A wedding date goes in the spouse's Contact Info.** Contact Info already has `p:Anniversary` of kind `wedding`, so a wedding date the user mentions is recorded there, in the pod about the spouse, where the user said it. The marriage record's `marriages:marriageDate` stays the field for the license's own details, entered from the document.

**Kinds of relationship need nothing new.** Category tags, Relatives and the people someone knows already say who someone is to the user.

**Example:** graph 04, Alice's entry in Bob's member form, gives `acq:knownSince "2019"^^xsd:gYear`.

## A pet's own attributes

**The question (Assistant #4).** That a pet has been spayed or neutered has a field, `pets:isSpayedOrNeutered`, on the Pet form of the pet's Pets pod in the default space. The placement rules, though, send a pet's medical care to the pet's own space.

**What a party is stays on their relationship pod's form, wherever the user learned it.** README's Placing Pods in Spaces gains a rule. A fact that a field of the relationship pod's own form records stays there, even when it came from the party's own affairs. That covers a person's name or birthday on Contact Info, and a pet's species, breed, birth date, weight, sex or spay/neuter status on the Pet form. A vet's news that a pet has been neutered updates the Pet form. What happens in the party's own life, such as visits, procedures, medications, medical history and insurance, goes in pods in their own space. The Assistant's instructions take the placement rules from README, so they follow.

## Files changed

- `persona-ext/acquaintance.ttl` (new, 1.0.0), and both catalogs
- `shacl/contactinfo-shacl.ttl`: the Known since field
- `helpers/validate.py`: the new ontology loaded
- Graph 04 (Bob Johnson pod)
- `README.md`: the `acq:` prefix, the Acquaintance Ontology section, and the placement rule
- `assistant.md`: the recording rule for relationship facts
- `example.md`, `CLAUDE.md`, `core-files.md`
- `notes/open-items.md`: Assistant #3 and #4 removed
- `notes/2026-12-16-terms-elepod-uses.md`: regenerated
