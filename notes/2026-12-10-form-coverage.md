# Every Fact Has a Field

*Elepod pod ontology — concept summary, 2026-12-10*

## The question

A role-play session of the Assistant turned up a fact with nowhere to go. Alice said her new colleague Bugs knew her mother, Paula, and the Assistant wrote it into the note of Bugs's pod as prose, because the Contact Info form had no field for whom a person knows. The ontology can say it (`p:hasSocialNetwork` with its `BFO_0000115` members), and Alice's other pods already do. But no form showed it, so neither Alice nor the Assistant could have entered it.

The app shows structured content only through forms: each field is derived from one `sh:property` of the graph's own `pod:shape`, and the note and chat are prose. SHACL shapes are open, so a triple no field names still validates. The data could hold facts that no screen in the app would ever show.

## What was decided

**Every property a user can state is a field of some form.** integrity.md's new TTL-10 (`helpers/form-coverage.py`) enforces it from both sides:

- every property the ontologies declare or profile is a field of at least one form shape the Add Tool dialog offers;
- every predicate an example graph uses is a field of that graph's own form, and every designator it holds is of a class one of those fields names.

What the user never types is exempt: file metadata, service identity, the topic links a form writes for its own topic, reference data, and the value slot of a field (a designator's text, a measurement's number and unit). A person a field links to is shown as that person's card, with the Contact Info fields. A service member's graph is the identity the service presents, which the service writes.

When the check first ran, 23 properties were in no form and the example graphs held about 90 unshown facts. Closing the gap took:

| Form | Fields added |
|---|---|
| Contact Info | email, phone and web address (until now only a comment in the shape), each with its context and a phone's features; address; photo; Knows; mother and daughter; anniversary; personal info; notes |
| BHS member | the same email, phone, address and interest fields, through the shared field shapes |
| Organization | notes |
| Passport, Driver's License, Birth Certificate, Marriage Record | where the paper original or card is kept |
| every form with a time span | start and end date (`pshapes:TemporalIntervalShape`) |
| Health & Wellness | a height's value and unit |
| **Possessions** (new, declared by `podcat:Things`) | wallet; cards, each with where it is kept |
| **Personality Assessment** (new, declared by `podcat:Personality`) | framework, result and date of each assessment |

Two changes to the example data: Alice's phone number moved from her AT&T account form (graph 74) to her Contact Info entry in that pod (graph 11), and the Things pod's possessions moved from its member entry into a Possessions form (graph 22), with a new member stub (graph 118).

**A pod gains the form a fact needs, never unasked.** Any pod could already gain any kind of form, through Add Tool or the Assistant's "add form" plan step. What was missing was a rule saying so:

- The Assistant, told a fact whose pod has no form that fits but some kind of form does, proposes a plan that adds that form and records the fact in it. The note is the place only when no kind of form fits.
- The app, as the user types in a note or chat, offers a **form suggestion** beside a passage holding such a fact. Accepting runs Tidy on it.
- **Tidy** now works on any selected passage in the note or the chat, and applies the placement rules. A fact about the pod's own topic goes into a form in that pod; anything else goes, through Divide and Conquer for that passage, to the pod it belongs in, leaving a link behind.

## Where it lives

| File | What changed |
|---|---|
| `shacl/contactinfo-shacl.ttl` | new fields on `:ContactInfoShape`; the shared field shapes |
| `shacl/persona-shacl.ttl` | `:PossessionsShape`, `:PersonalityAssessmentShape`, `:TemporalIntervalShape`, `:MeasurementValueShape`; height value |
| `shacl/organization-shacl.ttl`, `other/shacl/identity-documents-shacl.ttl`, `other/shacl/marriages-shacl.ttl`, `pod-category-ext/shacl/boston-hub-society-shacl.ttl` | the fields above |
| `pod-category-templates.ttl` | Things and Personality declare their forms |
| `helpers/form-coverage.py`, `integrity.md` | TTL-10 |
| `helpers/validate.py`, `helpers/form-types.py` | the two new forms registered; untargeted field shapes recognized as components |
| `assistant.md` | the general rule for adding a form |
| `app-behavior.md` | Organize, Tidy, Form Suggestions |
| `README.md`, `core-files.md`, `example.md`, `CLAUDE.md` | Form Shapes table, the templates that declare a tool, the Things and AT&T graphs |
