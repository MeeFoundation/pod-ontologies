# Open Items

*Elepod pod ontology — design questions raised but not yet decided. Remove an item once it is settled; the dated concept notes record the decisions.*

## Apple Contacts connector

Raised 2026-11-20 while reviewing [apple-contacts-connector.md](apple-contacts-connector.md). Items 1 and 2 affect `app-behavior.md`'s Apple Contacts section as well as the note; item 3 affects the note alone.

### 1. Where an exported value's vCard label comes from

On export, the note and app-behavior.md both say that each vCard field value "carries the label of the graph it came from" (`work`, `home`, …). But no graph carries such a label: a graph has a `pod:shape`, a `pod:claimant` and (for a member graph) a `pod:subject`, and nothing else. The label has to come from something the model actually holds. Candidates:

- a category tag of the pod the graph sits in (`podcat:Work` → `work`), keeping in mind that category tags are per-member and a pod may carry several or none;
- the pod's own name, written as a custom `X-` label;
- a mix: the predefined vCard type where a tag maps to one, the pod name otherwise.

The same section should also say how "all of a person's graphs" are found. Those are the `pod:MemberGraph`s whose `pod:subject` is the person, plus the `pod:FormGraph`s under any tool whose `pod:formTopic` is the person, across every pod the user holds. It should also say whether graphs claimed by someone other than the user are merged in or left out.

### 2. What kind of graph an imported contact becomes, and in which pod

On import, the note says only that "each contact record becomes a graph". Under the current model, an imported contact is the user's own claim about someone who is usually not a pod member, which suggests:

- a pod of its own for the contact, carrying the user's `:Self` member entry, and, in the user's own copy, a `pod:Contacts` connector and the group module tags;
- the contact's data as a `pod:FormGraph` (claimant `:Self`) under a form tool whose `pod:formTopic` is the contact, rather than as a `pod:MemberGraph`, since the contact is not a member.

Still to decide:

- whether the connector should create a shared form tool for that graph at all, or the graph should sit directly in the pod's member content.

What happens when the contact later joins the pod is settled: app-behavior.md's When a Form's Topic Joins moves the form's graphs into the new member's member form.

### 3. The `X-TPOD-PERSON-IRI` anchor

The anchor stores a person's IRI, which means something only in the user's own copy of the app. `:Self` is never exposed, and other people's IRIs are minted locally. So:

- the note should say that re-identification works only when re-importing into that same copy;
- a card exported for the user themselves needs separate handling;
- `TPOD` in the field name should be confirmed or replaced.

## Connectors

Raised 2026-11-20 with the connector split ([2026-11-20-connectors.md](2026-11-20-connectors.md)).

### 4. How a member adds a connector by hand

A member gains a connector by Lazy Instantiation when a category tag they add declares one (`podcat:IdVerification` declares a `pod:Browser`), and the app adds a `pod:Browser` itself during the credential flows. Nothing settles how a member adds one deliberately, say to start syncing a pod with their address book. The Add Tool dialog offers tools only, and connectors are explicitly excluded from it. `app-behavior.md`'s Connectors section currently says a member adds one "from the pod's own menu", which was written without a decision. Options:

- a separate **Add Connector** action beside Add Tool;
- connectors offered in the Add Tool dialog, marked as the member's own;
- no per-pod action at all: a connector is switched on once per device (in settings, say), and the app attaches it to whichever pods it applies to.

Once decided, fix the wording in `app-behavior.md`.

### 5. What `pod:toolData` holds

`pod.png` draws a `toolData → TBD 0..1` arrow off `SecretPod`, documented for now as a documentation-only placeholder, like `pod:metaNote`. To decide:

- what it holds: a member's own data about the pod's shared tools (such as their own settings, or a draft not yet claimed), connector state, or both;
- its target type, and whether 0..1 means one node for all of the pod's tools or should be one per tool;
- whether it then becomes a real property in `pod.ttl`.

## Space placement

Raised 2026-11-25 when the space-placement rule was written into README.md's [Placing Pods in Spaces](../README.md#placing-pods-in-spaces): a pod sits in the space of the party whose life its category tag describes.

### 1. A proactive mode for the Assistant

Placement coaching (assistant.md's [Coaching and Auto-Filing](../assistant.md#coaching-and-auto-filing)) now reads the user's spaces, which the Assistant instructions list on every turn, and any of the user's pods. Undecided: whether a proactive mode, in which the Assistant reacts to the user's pod actions and not only to their messages, needs an ACR of its own.

## The pod graph

Raised 2026-11-26 when README.md's [The Pod Graph](../README.md#the-pod-graph) was written: every tool projects its content into the pod graph, deciding its own triple representation against the ontology suggested for it. Only `pod:Form`'s suggested vocabulary exists.

### 1. Suggested vocabulary for non-form tool content

To decide, for each of these, which classes and properties are suggested and whether they belong in `pod.ttl` or a peer ontology:

- the note: blocks, formatting, pod links and block links;
- the chat: its group-stream messages;
- a member's meta note, which projects into that member's own copy alone;
- `pod:Calendar`, `pod:Canvas` and `pod:Map`, once their data formats exist.

### 2. Example triples in the scaffolding

The example DataBooks carry no note or chat triples. To decide whether, once item 1 is settled, `pod-databook.md` should give them a place, either as a `tpod.tool` entry with a body section or by generating them from each pod's `X.md`, so that integrity checks and Assistant use cases can exercise them.

## Assistant

Raised 2026-11-28 in a design review of [assistant.md](../assistant.md).

### 1. Other members' content and the user's language model

Every pod the Assistant reads sends its members' graphs and its shared note to the user's chosen language model (assistant.md's [Each Turn's Context](../assistant.md#each-turns-context)), which a third party may host. A member who shared content within a pod did not thereby agree to that party seeing it. Candidates: a notice to every member that a member's agent may read the pod; a per-pod setting, set by an owner, that keeps agents out or limits them to the user's own content; a per-member choice to withhold one's own graphs from other members' agents. Undecided.

### 2. Which values besides credentials are withheld from the model

Passwords and other credentials never reach the model. Undecided: whether government identity numbers (a Social Security number, a passport number) should be withheld the same way, at the cost of the Assistant being unable to answer a query for one.

### 3. Naming a value in a member entry

Raised 2026-11-28 while emulating the Assistant against the example pods. When the Assistant names where a value is — in a saved notice, a plan step, or an answer the user has asked the source of — it names the pod and the form and field, but a value can sit in the user's own member entry (a `pod:MemberGraph`), which is not a form tool and has no form name. The example's Sophia Walker pod holds Alice's "has daughter" and family-network values there, beyond what its `pshapes:ContactInfoShape` names, and the emulated Assistant invented a "Family form" to cite them. To decide: what `read_pod` calls a member entry and its values (e.g. "your entry › Daughter"), how it labels a value its entry's shape does not name, and whether the instructions' wording about sources and recording should mention member entries explicitly.

### 4. Relationship facts with no form

Raised in the same session. A fact about a relationship itself — when two people met, when a friendship or partnership began — fits no form type, and `podcat:ImmediateFamily`'s template declares no form, so the recording rule sends it to the pod's note as unstructured text that later queries cannot read as a date. A wedding date is the one such fact with a form: `marriages:marriageDate` on the `marriages:MarriageRecord` form that `podcat:MarriageLicense`'s template declares. That form lives in a Marriage License pod, though, not in the spouse's person pod where the user is likely to mention it, so the Assistant would need to find that pod, or propose creating one, rather than record the date where it was said. To decide: whether relationship categories should declare a form (a relationship record with start date and kind), whether such a fact belongs in the user's member entry instead, or whether a note is the intended home; and, for a wedding date, whether the Assistant should route it to a Marriage License pod's form.

### 5. Whether a member entry is a home for direct recording

Raised in the same session. The direct-recording rule names "a field of a form the pod already carries", and `record_value` writes to "the user's own entry in a form". The user's own member entry has a shape (`pod:memberShape`) but is not a form tool, and it is visible to every member, so a write there would need a plan anyway. Undecided: whether the Assistant may write into the user's member entry at all — directly in a one-member pod, by plan otherwise — and if so, whether the instructions, the `record_value` row and the ACR table should say so.

### 6. A pet's medical facts with a field only in the pet's own pod

Raised 2026-11-29 by the role-play test "We just neutered Ginger". The fact that a pet has been spayed or neutered has a field, `pets:isSpayedOrNeutered`, on the `pets:Pet` form that `podcat:Pets`' template declares, and that form sits in the pet's pod in the user's default space. The placement rule, though, sends a pet's medical care to a pod in the pet's own space, whose `podcat:Medical`-style forms have no such field. The Assistant chose the existing field in the default space. To decide: whether a pet's procedures and medical status belong in the pet's own space, in which case they need a form there, or whether `pets:isSpayedOrNeutered` and similar attributes count as facts about the pet itself, as opposed to its medical care, and the placement rule should say so.

### 7. Names held only in `rdfs:label`

Raised 2026-12-10 by the role-play session "How many colleagues". The Assistant reads `rdfs:label` values like any other, so a label must say only what the user would have written. The example pods' labels have been reduced to plain names for that reason. The alternative, keeping labels away from the model altogether, would hide data that has no other home: an `o:Organization`'s name (`organization.ttl` has no name property), an `itineraries:Itinerary`'s title (`ItineraryShape` accepts `rdfs:label` as its title field), a `med:Medication`'s display name (the record otherwise names only its active ingredient), and the names of places such as a vault or an attic. To decide: whether each of these gets a real property of its own, leaving `rdfs:label` as a name for ontology tools and diagrams that `read_pod` and `search_pods` could then leave out.

### 8. Plan steps for user tags

The Assistant can search by the user's own user tags and sees them on each pod it reads, but no plan step adds or removes one, though the user can do both by hand and "whatever the user could do by hand" is the Assistant's bound. To decide: whether *add user tag* and *remove user tag* join the plan steps, whether a user tag, being secret, may instead change directly without a plan, and whether the Assistant should ever suggest one, given that user tags are the user's own vocabulary rather than the app's.

### 9. A person's likes and dislikes

Raised 2026-12-10 in the started-working-with-bugs-2 session, where "Paula likes Bugs" fit no field and went to Paula's Contact Info › Notes. No published property fits a one-way "person A likes person B": the Relationship vocabulary (`rel:`) has only `rel:enemyOf`, `rel:antagonistOf`, `rel:ambivalentOf` and `rel:wouldLikeToKnow`; schema.org has `knows` and `follows` but no likes, its `LikeAction` being an act rather than a relation; Activity Streams' `as:Like` and `as:Dislike` are activities; FOAF's `foaf:topic_interest` is interest in a topic; CCO has nothing, and the emotion classes in other OBO ontologies (NCIT and SIO "affection", NBO "liking") carry no relation to what the feeling is directed at. MFOEM was not checked. The likely answer is a property minted in a `persona-ext/` file (rule 3 of Where a New Term Goes), and, unlike Knows, the Assistant would never record its reverse. To decide: whether its range is a person or anything (the Bob Johnson pod's favorite drink suggests anything), whether `dislikes` comes with it, and whether Contact Info's free-text Notes field should count as a field the fact fits, which leaves a person pod's shared note almost unreachable under the recording rule.

### 10. A fact that bears on another pod's content

Raised 2026-12-10 in the ginger-sneezing-a-lot session. Alice said her vet had found Ginger allergic to chicken, and the Assistant recorded it in his medical history. But the Care & Feeding pod in Ginger's space, which Paula shares and feeds him from, names Purina Pro Plan and wet food, which may well contain chicken. The Assistant read that pod earlier in the session and said nothing. Every fact still has one home; the question is whether the Assistant should point out other content the fact may make wrong. To decide: whether it should flag such a conflict, and if so whether only in pods it has already read or after searching for them; whether to flag it in the reply that proposes the plan or only after it has run, given that the getting-to-know rule keeps anything else out of a reply that proposes a plan; and whether the flag is only a remark, or a plan step that edits the other pod, which reading one pod to change another would require.

## Mentions

Raised 2026-11-29 when `other/mentions.ttl` was added ([2026-11-29-person-mentions.md](2026-11-29-person-mentions.md)): a party a document names is a `mention:Mention` — a `mention:PersonMention` or a `mention:OrganizationMention` — the name as written plus an optional link confirmed by the user. The marriage, education and medical-appointment records and the directory profile use it.

### 1. Parents' names on identity documents

Should a birth certificate form gain the parents' names, decide whether they become mentions as they are on a marriage record.

## Files and attachments

Raised 2026-12-05 with the split between a graph's claimed files (source items asserted in it) and a pod's unclaimed `pod:attachment` values, and the carrier pattern for records, paper originals, scans and credentials ([2026-12-05-credentials-carriers-and-authority.md](2026-12-05-credentials-carriers-and-authority.md)).

### 1. Choosing a file or an attachment for a loose file

When a user, or the Assistant, adds a file that no form is asking for, something has to decide whether it is a claim (a source item asserted in the claimant's `pod:MemberGraph`) or an unclaimed `pod:attachment`. To decide: the rule of thumb, the default the app offers, and whether the Assistant asks or chooses.

### 2. The two scaffolding folder names

`_pod-files` and `_attachment-files` read alike, and only the first is the pod marker. To decide whether either should be renamed so the difference shows.

### 3. A note's block link to a file or an attachment

A note's block link resolves by the target's own IRI. A file's IRI is its source item's own locally minted IRI, and an attachment's the IRI of its source item. To settle what a link to a file shows once the graph holding it has been deleted, and whether an attachment's IRI is scoped to the pod.

### 4. A tool's backing blobs

A tool's own binary content (a canvas's image, say) is neither a file nor an attachment. Its disposition needs stating against both.

### 5. Typed source records for attachments, and content hashes

Every file in the example pods is now a typed `sources:SourceItem` in its graph, but attachments are still named only by the `_attachment-files` folder, and no example file carries a `sources:contentHash` (computing BLAKE3 needs a tool the repo does not yet use). To decide whether the examples should carry `pod:attachment` triples with typed source records, and content hashes for both.

## Pod categories

Raised 2026-12-08 during the review of the Personal categories ([2026-12-08-personal-categories-review.md](2026-12-08-personal-categories-review.md)).

### 1. IdVerification's label

`podcat:IdVerification`'s `skos:prefLabel` is "IdVerification", which reads as an identifier rather than a label. "ID Verification" would match the rest of the taxonomy, but the tag is drawn as `#IdVerification` in the example diagrams (PNG-1f), which are redrawn by hand, so renaming the label means redrawing them too.

### 2. A concept for medical specialists

A specialist (cardiologist, dermatologist) can be tagged `podcat:MedicalProvider` today, which brings no form. A `podcat:MedicalSpecialist` beside `podcat:PrimaryCarePhysician` could declare the same specialty form. Worth adding only if specialists are common enough to want that form from the tag.

## Medical records

Raised 2026-12-10 while gathering what the repo says about medical data ([2026-12-10-medical-records.md](2026-12-10-medical-records.md)).

### 1. Provider services as pod members

A hospital, clinic, lab, pharmacy or patient portal could join a patient's pod as an `s:ServiceProvider` and claim its own records, as a bank does. app-behavior.md's "Inviting Service Providers" section is still a placeholder. To decide: how such a service is invited, which pod or pods it joins in the patient's space, and which forms its graphs carry.

### 2. Platform health stores as connectors

Apple HealthKit or Android Health Connect would be a per-member `pod:Connector`, like `pod:Contacts`. To decide: whether to add it, which pods it reads into and writes from, and what it records in `pod:moduleTag`s.

### 3. Importing FHIR

FHIR RDF is not used as a vocabulary, but provider services and health stores deliver FHIR resources. To decide: the mapping from the common resources (`MedicationStatement`, `AllergyIntolerance`, `Condition`, `Immunization`, `Coverage`, `Observation`) to Elepod terms (the record classes in `other/medical.ttl`: `med:MedicationList`, `med:MedicalHistory`, `med:InsurancePolicy`, `med:Appointment`), and whether the original resource is kept as an unaltered `sources:SourceItem` file that is the structured record's authoritative source, as a verifiable credential is.

The approach under consideration ([2026-12-10-medical-records.md](2026-12-10-medical-records.md#bridging-fhir-the-approach-under-consideration)): FHIR stays a transport format, never aligned by `owl:equivalentClass`; the mapping is written as declarative rules shared by every provider service and health-store connector; each mapped record must conform to its `medshapes:` shape before it is written, recording a `sources:Extraction` with method `parser`; and FHIR's own provenance fields map onto `pod:claimant` (who asserts the record) and `sources:Extraction` (when and how it was read), not onto CCO processes. Also to decide: the rule language (RML over FHIR JSON, or SPARQL `CONSTRUCT` over FHIR JSON-LD), an engine light enough to run on a phone, and whether the same rules run in reverse to export records back to an EHR.

### 4. Which bytes each device keeps

Medical imaging runs to tens or hundreds of megabytes a year, where a lifetime of structured clinical data is a few megabytes ([2026-12-10-medical-records.md](2026-12-10-medical-records.md#storage-management)). A phone could keep every graph but fetch large files' bytes on demand by `sources:contentHash`, while a desktop keeps everything. To decide: the default policy (size threshold, media types, per-pod overrides), where a device fetches bytes from (the member's own devices, their backup service, other members over the PDN), how the Files area shows an item whose bytes are not on this device, and where storage.md and app-behavior.md should state it.

### 5. Medical imaging as a source kind

A DICOM study is a series of many images with media type `application/dicom`, so it fits neither `sources:Image` (`image/*`) nor `sources:Document`. To decide: whether `other/sources.ttl` gains a kind for it (one item per study, or per series), and how the radiologist's report, which is structured clinical data, relates to the study it describes.

### 6. Structured conditions and allergies

`med:condition` and `med:allergy` are free text, while medications are structured. To decide: whether they gain structure, and from what vocabulary. The candidate is [OGMS](http://obofoundry.org/ontology/ogms.html) (the Ontology for General Medical Science), built on BFO like DrOn, vendored as a small upper subset the way `project_files/dron-upper.ttl` is, with codes such as SNOMED CT cited rather than imported. A structured entry would remain a claim on a record (`med:MedicalHistory`), not a disease asserted to inhere in the patient.

## Form coverage

Raised 2026-12-10 while adding TTL-10 (see [2026-12-10-form-coverage.md](2026-12-10-form-coverage.md)).

### 1. Family relationships beyond mother and daughter

Contact Info's family fields are the four CCO kinship properties `persona.ttl` profiles: *has mother*, *is mother of*, *has daughter* and *is daughter of*. A user who says "Bob is my brother" or "Dave is Sophia's father" has no field for it. The rest of CCO's kinship set (father, son, sibling, spouse and their inverses) would need profiling in `persona.ttl` with `p:usesCCOProperty` and a field each on Contact Info. Still to decide is whether a form shows both directions of a pair or only one, and which way round, since the graph that records the link is about one of the two people.

### 2. A form suggestion on another member's text

Form Suggestions watch what the user types. Whether the app should also suggest a form for a fact in another member's chat message, which the user could then Tidy into a pod of their own, is not decided. Doing so would act on content the user did not write.

### 3. Facts an upper ontology can say but no form offers

Every fact a user states is a field of a registered form (TTL-10), so the forms close what can be entered, while OWL and the open shapes leave the data itself open. A term that CCO or another upper ontology defines, but that no shape names, cannot be entered. CCO's Skin Type (`cco:ont00000102`, a quality of a portion of skin, graded on the Fitzpatrick scale) is one: "my skin is fair" lands in the pod's note or in Contact Info's Notes field as prose that no query can read. Adding a field is a release-time change: profile the term in `persona.ttl` and add a field to the form it belongs to. To decide: whether that is the only route, or whether the app also lets a user or the Assistant state a fact with a term no form names — a generic "other attribute" field taking a profiled term and a value, a user-defined field kept in the member's own copy, or forms published in a `pod-category-ext/` bundle — and how TTL-10 treats a term entered that way.

This item is about a *property* no form offers. A *value* no graph names yet, such as a place the user has never mentioned, is settled: a pick-or-create field creates it (see [2026-12-11-forms-that-create-individuals.md](2026-12-11-forms-that-create-individuals.md)).

### 4. Party fields that name a person directly rather than through a mention

Raised 2026-12-11 while giving every individual-valued field a DASH editor. A document's witnesses, school, insurer and pharmacy are `mention:Mention`s: the name as written, linked to a `p:Person` or `o:Organization` only once the user confirms the match. Other party fields point straight at a `p:Person`: `marriages:spouse`, `med:hasPrimaryCarePhysician`, `med:covers`, the CCO kinship fields on Contact Info, and a social network's members. They are pick-or-create, so a new person is created by name with no confirmed match. To decide: whether these fields should take a mention as well, as `med:withProvider` already does (a `p:Person` or a mention), so that a name the user types is never silently turned into a person.

### 5. Coverage of a created individual's own fields

Raised 2026-12-11. TTL-10b checks that each predicate a graph uses is some field of its shape, not that each node's triples are fields of the sub-form that node was created with. A place's *located in* passes because the card's Kept in field uses the same predicate, whether or not the place itself was created through `pshapes:PlaceShape`. To decide: whether 10b should walk node by node, checking each created individual's triples against the shape that creates its class.
