# Forms That Create What They Point At

*Elepod pod ontology — concept summary, 2026-12-11*

## The question

Could a user tell the Assistant "I moved my SSN card from my wallet to a filing cabinet in my bedroom" if they had never mentioned a filing cabinet or a bedroom?

The ontology already allowed it. A place is just an individual: a CCO Container, a BFO Site or a CCO Residential Facility, each `located in` (`BFO_0000171`) a larger place. The Marriage License pod already chains a vault, in an attic, in Alice's home. The forms didn't allow it. The card's *located in* field had only `sh:nodeKind sh:IRI` and no class, so the app's picker had nothing to list and no way to add a new place. No form had fields for a place's own name or enclosing place either, so under TTL-10 neither the user nor the Assistant could enter one.

## The larger issue

A survey of every field whose value is an individual, across all the shapes, found four kinds. Nothing in the shapes said which kind a field was:

| Kind | How its value comes to exist | Examples |
|---|---|---|
| Vocabulary | picked from a list, never created | vehicle make and type, species, dose form, a measurement's unit |
| Part | created with the record as a nested sub-form, owned by it | names and identifiers (*designated by*), dates, medications, an engine specification, a mention |
| Party | a person or organization, picked or created | spouse, primary care physician, kinship, a mention's confirmed person |
| Shared thing | a thing in its own right that several records may point at, picked or created | the place a card is kept in, the account a debit card draws on, the record a card carries |

The class constraints can't tell these apart. Most `sh:class` fields with no `sh:node` turned out to be Parts (a passport number, an expiration date), not references. Only the Shared thing kind, and the Party fields that point straight at a `p:Person`, had no way to create a value nobody had named yet. The place was the first case of a general gap.

## What was decided

**Each individual-valued field names its kind with a DASH editor.** TopBraid's DASH form vocabulary already defines what's needed, so the project reuses it instead of minting a term of its own: `dash:editor` on the `sh:property` constraint, with `dash:EnumSelectEditor` or `dash:AutoCompleteEditor` for Vocabulary, `dash:DetailsEditor` for Part, and `dash:InstancesSelectEditor` for Party and Shared thing. Every individual-valued field of every form now carries one (about 125 fields).

**An `InstancesSelectEditor` field is pick-or-create.** DASH defines no "may create" term, so the rule is the app's. The picker lists the individuals of the field's classes that the user's graphs already name, by label, and offers **New ⟨class⟩…**. That opens the shape targeting the class as a sub-form and mints a fresh IRI. Where several classes are allowed, or the class has only subclasses with shapes (a mention), the user picks which kind of thing to create first. The app always asks for a name.

**Places get a shape, not a class.** `pshapes:PlaceShape` targets Container, Site and Residential Facility. Its fields are a name and at most one enclosing place, itself pick-or-create, so one sentence can create a cabinet in a new bedroom in an existing home. The card's Kept in field and the four "Original kept in" fields on identity documents and the marriage record take a place of one of those three classes. `persona.ttl` profiles Site and Residential Facility.

**A created individual's own facts live in the graph that created it.** Any other graph that names it later re-asserts only its bare type, as self-containment already requires. A place therefore has one statement of its name and location and nothing to keep in step. Because of this, `PlaceShape` can't require a name: a graph that only points at a place holds no label for it.

**A move is a plan.** Moving a card replaces where it is kept, so the Assistant proposes it as a plan rather than recording it directly. `record_value`, and the set-value and add-value plan steps, accept a new individual as a pick-or-create field's value, with its own fields nested.

**Checks.** TTL-10c requires every individual-valued field of a form to name its editor. TTL-10d requires every pick-or-create field's classes to be targeted by some shape, directly or through a subclass. 10d's first run caught `med:withProvider`, whose `mention:Mention` alternative only its subclasses' shapes can create.

## Worked example

In graph 22, Alice's SSN card now sits in `:Alice_Bedroom_FilingCabinet`, which is in `:Alice_Bedroom`, which is in `:Alice_Home`. The cabinet and the bedroom are asserted in graph 22, and the home is re-asserted there by type only; its own facts stay in graph 115.

## Still open

Two items in [open-items.md](open-items.md): whether the Party fields that point straight at a `p:Person` should take a mention instead, and whether TTL-10b should check each created individual's triples against the shape that creates it, rather than predicate by predicate.
