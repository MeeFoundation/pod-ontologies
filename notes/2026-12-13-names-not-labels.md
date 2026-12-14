# Names, Not Labels

*Elepod pod ontology — concept summary, 2026-12-13*

## The question

Should `rdfs:label` hold content? The Assistant read labels like any other value, so the example pods' labels had been cut down to plain names. Leaving labels out of what the model sees would have been cleaner, except that four kinds of thing had no other place to put their name. An `o:Organization` had no name property. An `itineraries:Itinerary`'s title was its `rdfs:label`, which `ItineraryShape` accepted as a field. A `med:Medication` was otherwise named only by its active ingredient. A place's name was an `rdfs:label` field on `pshapes:PlaceShape`.

## What was decided

**`rdfs:label` and `rdfs:comment` carry no content.** Nothing a user writes is held by either, and no form offers either as a field. `read_pod` and `search_pods` leave both out of what they send to the language model. An individual may still carry an `rdfs:label` for ontology tools and diagrams, but only one that repeats a name it already has. Labels on ontology terms (classes, properties, concepts) are unaffected.

**Every name is a designator, and no new property was minted.** CCO's *designated by* (`cco:ont00001879`) already carries every person's name, so the same pattern now carries the rest:

| Kind | Designator | Shape field |
|---|---|---|
| `o:Organization` | OrganizationName (`cco:ent00000047`), the class Contact Info already uses for an employer's name | Name, on `oshapes:OrganizationShape` |
| `med:Medication` | CCO Designative Name (`cco:ont00000003`) | Name, on `medshapes:MedicationShape` |
| a place (Container, Site, Residential Facility) | CCO Designative Name | Name, on `pshapes:PlaceShape` (it was `rdfs:label`) |
| `itineraries:Itinerary` | CCO Designative Name | Name, on `itineraryshapes:ItineraryShape` (it was `rdfs:label`) |

An itinerary's free-text description moved from `rdfs:comment` to a CCO note it is *described by* (`cco:ont00001917`), the pattern `OrganizationShape`'s Notes field already uses. `ItineraryShape` now requires a name, a note, or both. `persona.ttl` profiles Designative Name.

**A graph that only refers to an organization re-asserts its bare type.** Citibank's own member graph (27) carries its name. Alice's notes about the bank (77) and the bank's record about Alice (76) no longer repeat it. The Boston Hub Society's name sits in its member graph (01) and not in its profile (92). The pod-level validation merges a pod's graphs, and two name nodes would break the at-most-one constraint.

**Example names say what the user would write**: "Vault", "Attic", "Home", "Filing cabinet", "Bedroom", "Wallet", "Amoxicillin/clavulanate" (the brand, Clavamox, stays in `med:medicationBrandName`).

**No graph carries an `rdfs:comment`.** The example graphs carried 34 of them. Every one but one was narration for readers of the scaffolding ("Alice Walker's persona for her 1:1 relationship with Bob", "2 puffs — a count of inhaler actuations…"), repeated facts other triples already held ("Hair color: Brown"), or explained an IRI. They are now Turtle `#` comments, which are not triples, and no content triple changed. The exception was the Care & Feeding form (graph 60), whose entire content, Ginger's feeding and care instructions, was held only in an `rdfs:comment` on him. `petshapes:PetCareAndFeedingShape` gains the one field that form exists for, Care instructions, a CCO note the pet is *described by*, and the instructions moved into it.

**A service has no name of its own.** Every service in the example is either an `s:ServiceProvider` with an `s:providedBy` organization, which has a real name, or an `s:WebsiteService` with an `s:siteDomain`. The app and `read_pod` show a service member by the organization's name, or else by the domain. The five service labels ("Citibank consumer banking service", "Facenook", …) were dropped.

## Enforcement

The new integrity check, TTL-12 (`helpers/label-content.py`):
- **12a.** No shape names `rdfs:label` or `rdfs:comment` as an `sh:path`.
- **12b.** No example graph carries an `rdfs:comment`.
- **12c.** An organization, itinerary, medication or place that carries `rdfs:label` also carries its name designator in the same graph.
- **12d.** No service carries `rdfs:label`.

Against the data as it stood before this change, the check reports 23 violations of 12c, 34 of 12b and 5 of 12d. TTL-10 no longer exempts `rdfs:comment`, so a comment in a graph would also fail 10b as a field no form offers.

## Files changed

- `organization.ttl` 1.12.0, `other/medical.ttl` 1.4.0, `other/itineraries.ttl` 1.6.0, `persona.ttl` 4.38.0
- `shacl/organization-shacl.ttl`, `shacl/persona-shacl.ttl`, `other/shacl/medical-shacl.ttl`, `other/shacl/itineraries-shacl.ttl`, `other/shacl/pets-shacl.ttl`
- Graphs 01, 22, 26, 27, 32, 60, 69, 76, 77, 91, 92, 94, 96, 101, 103, 105, 115, and every other graph that carried an `rdfs:comment` (now `#` comments only)
- `helpers/label-content.py` (new), `helpers/form-coverage.py` (`rdfs:comment` no longer exempt)
- `notes/2026-12-13-terms-elepod-uses.md` regenerated
- `README.md` (Names, not labels; Organization; Service Ontology; PlaceShape; Form Shapes table), `other-ontologies.md`, `assistant.md` (Each Turn's Context), `app-behavior.md` (pick-or-create picker), `example.md` (graph 22 snippet), `integrity.md` (TTL-12), `core-files.md`, `notes/open-items.md`
