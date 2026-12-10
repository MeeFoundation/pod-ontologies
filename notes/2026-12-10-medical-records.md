# Medical Records, Human and Pet

*Elepod pod ontology — concept summary, 2026-12-10*

## The question

Medical information reaches a person in many shapes: a medication list typed in by a parent, a pet's prescription label, a scanned insurance card, a patient-portal export in HL7 FHIR, the health store on their phone. This note gathers in one place how Elepod represents human and pet medical records today, how that representation sits on BFO and CCO, which of the possible sources of the data are already provided for, and which questions are open. The decisions themselves live in README.md, other-ontologies.md and the `.ttl` files; this note points to them rather than restating them in full.

## Internal representation

### One medical ontology for people and pets

Medical records live in `other/medical.ttl` (`med:`), shared by people and pets: the patient named by `med:forPatient` is a `p:Person` or a `pets:Pet`, and nothing else in the file depends on which. Its shapes are in `other/shacl/medical-shacl.ttl` (`medshapes:`). Each record is a record individual, not facts on the patient, which is why neither `persona.ttl` nor `other/pets.ttl` carries a `hasX` link into it; the patient and any physician are copied into the graph as bare named individuals so that the graph stays self-contained.

| Record | Holds | Shape | Declared by |
|---|---|---|---|
| `med:MedicationList` | `med:forPatient`, one or more `med:hasMedication` | `medshapes:MedicationListShape` | `podcat:PetMedications` |
| `med:MedicalHistory` | free-text `med:allergy`, `med:condition`, `med:medicalHistoryNote` | `medshapes:MedicalHistoryShape` | `podcat:MedicalHistory` |
| `med:InsurancePolicy` | `med:insurer` (a mention), `med:insurancePolicyNumber`, `med:insuranceGroupNumber`, `med:covers` (repeatable) | `medshapes:InsurancePolicyShape` | `podcat:MedicalInsurance` |
| `med:Appointment` | `med:forPatient`, `med:withProvider` (a `p:Person` or a mention), `med:appointmentTime`, `med:appointmentLocation`, `med:appointmentReason` | `medshapes:AppointmentShape` | `podcat:MedicalAppointment` |
| `med:CareSummary` | what carers share: patient, `med:hasPrimaryCarePhysician`, medications, allergies, history note, insurance, `med:preferredPharmacy` | `medshapes:CareSummaryShape` | `podcat:MedicalAppointment` (one form, both shapes) |

Elsewhere:

| What | Term | File | Shape |
|---|---|---|---|
| Physical characteristics: height, eye color, hair color | CCO qualities on the `p:Person`: Height (`cco:ont00000967`) with a Ratio Measurement ICE and a CCO unit, Eye Color (`cco:ent00000040`) via *bearer of*, Scalp Hair → Hair Color via *has continuant part* | `persona.ttl` (CCO terms) | `pshapes:HealthWellnessShape`, all optional |
| A physician's specialty | `p:specialty` (free text, on the physician's own `p:Person`) | `persona.ttl` | `pshapes:PrimaryCarePhysicianShape`, paired with `pshapes:ContactInfoShape` |
| A health insurance card in the wallet | `p:PhysicalHealthInsuranceCard` (a `p:PhysicalCard`, CCO Material Artifact) | `persona.ttl` | — |
| What a pet is (species, breed, weight, spay/neuter status) | `pets:Pet` | `other/pets.ttl` | `petshapes:PetShape` |

Points worth knowing:

- **Medications are structured; allergies, conditions and history are free text.** Free-text values carry no allergen or condition identity; a structured condition is deferred.
- **Parties named on a record are mentions.** `med:insurer` and `med:preferredPharmacy` are `mention:OrganizationMention` nodes: the name as written, linked to an `o:Organization` only once the user confirms the match.
- **The care summary repeats facts the other records hold separately,** because carers arranging appointments need them together in one form.

### Medications

Medications are the project's worked case of drug data on BFO.

- A `med:MedicationList` or `med:CareSummary` carries one or more `med:hasMedication` → `med:Medication`.
- A `med:Medication` carries:
  - one or more `med:hasActiveIngredient`, each a **ChEBI** class IRI (`CHEBI_2676` amoxicillin);
  - at most one `med:hasDoseForm`, a **DrOn** dose-form class (`DRON_00000022` drug tablet);
  - exactly one `med:hasDosageAmount`;
  - exactly one `med:hasAdministration`;
  - optional free-text `med:medicationBrandName`, `med:medicationManufacturer` and `med:medicationDuration`.
- `med:DosageAmount` is a CCO Quality Specification (`cco:ont00000575`). Its bearer carries exactly one of *has decimal value* or *has integer value*, and *uses measurement unit* pointing at a CCO unit individual (Teaspoon, `cco:ont00001573`; Milligram, `cco:ont00001413`) only when the amount is a measured quantity. A count of tablets has no unit, following UCUM's own stance that "tablet" is not a unit.
- `med:MedicationAdministration` is a subclass of DrOn's *drug administration* (`DRON_00000031`), stretched from a single dose to a repeating course. It carries free-text `med:medicationFrequencyPerDay` and exactly one BFO *occupies temporal region* link to a temporal interval with CCO start and end dates, the same pattern as address history. A missing end date means the medication is ongoing.
- The component shapes are `medshapes:MedicationShape`, `medshapes:DosageAmountShape` and `medshapes:MedicationAdministrationShape`.

### Relationship to BFO and CCO

- **CCO supplies the upper structure and the measurement machinery.** People, qualities (Height, Eye Color, Hair Color), measurement ICEs, information bearers, units of measure and temporal intervals all come from the CCO modules already vendored in `project_files/` and imported through `PersonOntology.ttl`.
- **CCO has no drug or clinical vocabulary,** so the project reaches for ontologies built on the same BFO foundation:
  - **DrOn** is described in other-ontologies.md as the only drug ontology actually built on BFO. Five upper-module classes are vendored in `project_files/dron-upper.ttl`: drug product, active ingredient, drug tablet, drug capsule and drug administration. DrOn's RxNorm-derived product classes (about 300 MB) are not vendored.
  - **ChEBI** class IRIs are cited directly and not imported, the same move DrOn itself makes.
  - `p:usesDrOnClass` and `p:usesChEBIClass` in `persona.ttl` record which of their classes the project uses, mirroring `p:usesCCOClass`; they are asserted on `other/medical.ttl`'s header, which imports `project_files/dron-upper.ttl`.
- **Humans and pets are modeled the same way.** The DrOn/ChEBI/CCO pattern is in `other/medical.ttl`, and the patient may be either.

### FHIR

**FHIR RDF is not used anywhere in the project** (other-ontologies.md's [Reused External Vocabulary (Medical)](../other-ontologies.md#reused-external-vocabulary-medical), and the header of `other/medical.ttl`). The reasons recorded:

- **It is not aligned with BFO.** HL7's own documentation describes FHIR RDF as record- and transaction-oriented and says it "should not be directly interpreted as stating facts". That clashes with a model in which a graph states a claimant's claims about real entities.
- **It is large:** about 6 MB and over 1,000 classes.
- **It validates natively with ShEx, not SHACL,** while every form in Elepod is a SHACL shape the app renders directly.

FHIR's general shapes served only as informal inspiration: `Quantity` (value plus unit) for `med:DosageAmount`, and `Timing.repeat.frequency` (frequency plus period) for `med:MedicationAdministration`. UCUM was passed over in favor of CCO's own units.

`persona.ttl`'s ontology comment says the same: contact details align with JSContact (RFC 9553), and FHIR RDF is not used.

**FHIR is not used anywhere in Elepod today, but it almost certainly will be if Elepod starts exchanging records with external electronic health record (EHR) systems.** FHIR is how those systems expose a patient's records: through patient-access APIs, patient portals, and the clinical records in platform health stores. So whatever connects Elepod to them, a provider service or a health-store connector, will have to read FHIR and map it onto Elepod's terms, and possibly write Elepod's records back out as FHIR. The decision above is about Elepod's own representation: a pod's graphs state claims in BFO/CCO-aligned terms and never in FHIR RDF. It does not rule out FHIR at the boundary. The record classes in `other/medical.ttl` are what that mapping targets. How the bridge is drawn is open item 3.

#### Bridging FHIR: the approach under consideration

This refines open item 3; nothing in the ontologies changes.

- **FHIR is a transport format, never a vocabulary.** It is not aligned with Elepod's terms by `owl:equivalentClass`. FHIR is record- and message-centric, mixing clinical facts with metadata about the record. OWL equivalence between that and a BFO-aligned model would make a reasoner draw wrong or inconsistent conclusions.
- **The mapping is written as declarative rules,** in RML over FHIR JSON or as SPARQL `CONSTRUCT` queries over FHIR JSON-LD, and not buried in connector code. One set of rules is shared by every provider service and health-store connector, and it can be reviewed and versioned like an ontology file.
- **A mapped record is validated before it is written.** It must conform to its `medshapes:` shape, the same check a form applies, and the import records a `sources:Extraction` with method `parser`.
- **The original stays.** The FHIR bundle is kept unaltered as a `sources:SourceItem` file, which `sources:authoritativeSource` names as the record's authoritative source, as a verifiable credential is.
- **Export is the reverse mapping,** if Elepod ever writes records back to an EHR.

A realist clinical pipeline would split each resource into separate nodes. For a FHIR `Condition`, those would be the disease as a disposition inhering in the patient, a diagnosis as an information content entity about it, and the act of observation that produced the diagnosis. Elepod maps onto claim records instead:

- **An Elepod graph states its claimant's claims.** Each `med:` class is already a record, an information entity, not the disease itself. A `Condition` becomes a `med:condition` entry on a `med:MedicalHistory`.
- **Provenance already has homes.**
  - Who asserted the record is the graph's `pod:claimant`; a provider joining as an `s:ServiceProvider` claims its own graph.
  - When and how it was read in is a `sources:Extraction`.
  - Neither needs a CCO act of observation.
- **Forms stay renderable.** Every record is one shape the app renders as a form; a three-node split per fact would not be.
- **Names use Persona's own designator classes** (given name, family name and the rest, linked by *designated by*), not a generic CCO proper name.

Still open:

- **The rule language and the engine.** The reference RML engine runs on Java, which is heavy for a phone app; the rule format can be chosen without fixing the engine.
- **Which resources map where:** `MedicationStatement`, `AllergyIntolerance`, `Condition`, `Immunization`, `Coverage`, `Observation`.
- **Structured conditions and allergies** (open item 6). The candidate vocabulary is OGMS, the Ontology for General Medical Science, which is built on BFO like DrOn.

References:

- RML, the RDF Mapping Language: <https://rml.io/specs/rml/>
- OGMS: <http://obofoundry.org/ontology/ogms.html>
- HL7 FHIR–OMOP implementation guide, code mappings: <https://build.fhir.org/ig/HL7/fhir-omop-ig/en/codemappings.html>

### SHACL: how a medical form reaches a pod

Every medical form is a `pod:Form` declared by a template pod in `pod-category-templates.ttl`. A member gains it by Lazy Instantiation when they tag a pod with that category.

| Category tag | Template pod | Declared `pod:formShape` |
|---|---|---|
| `podcat:HealthWellness` | `ctpl:HealthWellnessTemplatePod` | `pshapes:HealthWellnessShape` |
| `podcat:PrimaryCarePhysician` | `ctpl:PrimaryCarePhysicianTemplatePod` | `pshapes:PrimaryCarePhysicianShape`, `pshapes:ContactInfoShape` |
| `podcat:MedicalHistory` | `ctpl:MedicalHistoryTemplatePod` | `medshapes:MedicalHistoryShape` |
| `podcat:MedicalInsurance` | `ctpl:MedicalInsuranceTemplatePod` | `medshapes:InsurancePolicyShape` |
| `podcat:MedicalAppointment` | `ctpl:MedicalAppointmentTemplatePod` | `medshapes:CareSummaryShape`, `medshapes:AppointmentShape` |
| `podcat:PetMedications` | `ctpl:PetMedicationsTemplatePod` | `medshapes:MedicationListShape` |
| `podcat:Pets` (the pet itself, in the owner's space) | `ctpl:PetProfileTemplatePod` | `petshapes:PetShape` |

Every other health concept's template pod declares no form and names only `pshapes:ContactInfoShape` as its `pod:memberShape`:

- the human ones: `podcat:Medical`, `podcat:MedicalProvider`, `podcat:Dental`, `podcat:Vision` and `podcat:MentalHealth` and their narrower concepts;
- the pet ones: `podcat:PetHealth`, `podcat:PetMedical`, `podcat:PetVeterinarians`, `podcat:PetVetVisits`, `podcat:PetVaccinations`, `podcat:PetDevices` and `podcat:PetInsurance`.

So vaccinations, vet visits, pet insurance and dental, vision and mental-health insurance currently have a category tag but no form; the insurance ones could reuse `medshapes:InsurancePolicyShape`.

## Sources of the data

### Provided for today

- **Manual entry in a form.** The app derives each form's fields from its SHACL shape (app-behavior.md's [Form Fields from SHACL Shapes](../app-behavior.md#form-fields-from-shacl-shapes)). Every medical graph in the example was entered this way, by Alice.
- **Telling the Assistant.** A claim ("Sophia is allergic to penicillin") is recorded by the Assistant into the right pod and form, following the placement rules (assistant.md's [What the User Types](../assistant.md#what-the-user-types) and [How to Organize Information](../assistant.md#how-to-organize-information)). Open-items Assistant 6 records one case the rules do not yet settle: a pet's spay/neuter status.
- **A scan or photo of a document.** A file is a `sources:SourceItem` asserted in a graph and claimed by that graph's claimant. An attachment is held by `pod:attachment`, with no claimant. A structured record read out of a file records a `sources:Extraction` (method `manual`, `ocr`, `llm` or `parser`), and `sources:authoritativeSource` names which carrier wins when they disagree (other-ontologies.md's [Sources Ontology](../other-ontologies.md#sources-ontology)).
- **A signed credential.** Through the `pod:Browser` connector, an issuer's verifiable credential is kept unaltered as a file and may be parsed into a record, the credential remaining its authoritative source (app-behavior.md's [Browser Extension](../app-behavior.md#browser-extension)). Nothing medical uses this yet; a vaccination certificate or an insurance credential would.

### Mechanisms that exist but have not been applied to medicine

- **A provider as a pod member.** An organization's own service joins a pod as an `s:ServiceProvider` member, reaches it through the Pod Interface like any other member, and claims its own graph, attributed to the `s:providedBy` organization (app-behavior.md's [Services](../app-behavior.md#services) and [Pod Interface](../app-behavior.md#pod-interface)). The Citibank pod is the worked case: graph 76 is the bank's own claimed record about Alice. A hospital, clinic, lab, pharmacy or patient portal would join the same way, and its records would arrive as its claims, alongside the patient's own claims and never merged with them. app-behavior.md's "Inviting Service Providers" section is still a placeholder.
- **A platform health store as a connector.** A capability on the member's own device (Apple HealthKit, Android Health Connect) fits `pod:Connector`, as `pod:Contacts` does for the address book. It would never be a member, would belong to one member's copy of the pod alone, would never be sent on a share, and would keep its sync bookkeeping in `pod:moduleTag`s under its own namespace (app-behavior.md's [Connectors](../app-behavior.md#connectors)). No `pod:Connector` subclass for it exists yet.
- **FHIR as an input format.** Rejecting FHIR RDF as a vocabulary does not stop the app from reading FHIR. Both a provider service and a health-store connector would receive FHIR (HealthKit's clinical records are FHIR resources) and translate them at the boundary, as the Contacts connector maps vCard onto Persona terms. No mapping is defined: which FHIR resources (`MedicationStatement`, `AllergyIntolerance`, `Condition`, `Immunization`, `Coverage`, `Observation`) map to which Elepod terms, and what is kept as an unaltered source file beside the structured record.

## Storage management

Medical records vary in size by three orders of magnitude depending on whether imaging is included. A pod is held in the app's own store on the member's own devices (storage.md's [Where pod content lives](../storage.md#where-pod-content-lives)), and a phone has far less room than a desktop. So how much of a record each device keeps is a real design question.

### How large medical records are

The figures below are industry and benchmark estimates gathered on 2026-12-10, not measurements made in this project.

**Structured clinical data (FHIR, C-CDA).** Demographics, encounters, vitals, lab results, conditions, medications and clinical notes, without image binaries.

| Form | Typical size |
|---|---|
| Uncompressed FHIR R4 JSON, lifetime history | about 650 KB–1.3 MB per patient (Synthea synthetic patients, roughly 500–600 FHIR resources each); a working range of 500 KB–3.5 MB |
| Older patients with chronic conditions and decades of visits | 3–5 MB or more of raw JSON |
| The same bundle compressed | gzip shrinks FHIR JSON by 80–90%, to about 100–200 KB; columnar formats (Parquet, Avro) go further |
| One C-CDA document (such as a Continuity of Care Document, XML) | 50–500 KB uncompressed |

**Unstructured data and medical imaging (scans, PDFs, DICOM).** In real hospital electronic health records, structured text is under 20% of the volume. Scanned documents and images, including those embedded as base64 in FHIR `Binary` or `DocumentReference` resources, make up the rest.

| Item | Typical size |
|---|---|
| An active hospital patient, per year | about 80 MB: roughly 4 MB of text and 76 MB of imaging |
| One chest X-ray | about 15 MB |
| One 3D mammogram | about 300 MB |
| One whole-slide digital pathology image | more than 3 GB |

Pet records are far smaller in practice: a medication list, vaccination certificates and the occasional radiograph.

### What each kind becomes in a pod

- **Structured clinical data becomes graphs.** Once mapped onto Elepod terms (open item 3), a lifetime of structured data is a few megabytes of triples, small enough for any device. RDF is wordier than the JSON it comes from, so the graphs may be larger than the source bundle. If the original FHIR bundle or C-CDA document is also kept as an unaltered `sources:Document` file, its authoritative source, the record is stored twice; at these sizes that costs little.
- **Scanned documents and PDFs become `sources:Document` or `sources:Image` files.** Each is typically hundreds of kilobytes to a few megabytes, the same scale as the insurance-card scan and the identity-document scans already in the example.
- **Medical imaging has no source kind yet.** A DICOM study is not one file: it is a series of many images, with media type `application/dicom` rather than `image/*`, so it fits neither `sources:Image` nor `sources:Document` cleanly. Its useful text is the radiologist's report, which is structured clinical data. The pixels add the bulk.

### Different devices, different holdings

Structured data and imaging can be treated differently on different platforms:

- **Every device holds all structured data.** It is small, it is what the forms render, and it is what the Assistant reads and searches.
- **A desktop holds everything,** imaging included.
- **A phone can omit the imaging bytes.** It keeps the graph that asserts each image, and with it the image's `sources:mediaType`, `sources:byteSize`, `sources:contentHash` and any `sources:extractedText` (such as the report). It fetches the bytes only when the member opens the image, from another of the member's own devices or from their backup service.

What makes this safe is already in the model:

- **Content addressing.** A source item is immutable and stored under its BLAKE3 `sources:contentHash`, so a device can drop the bytes and fetch them again later, and verify on arrival that they are the same bytes. Nothing can diverge.
- **Metadata separate from bytes.** `sources:byteSize` lets the app decide whether to fetch before fetching, and the graph is complete whether or not the bytes are present.
- **It is a property of a device, not of the pod.** The pod's content is identical on every device and for every member; only which bytes are stored locally differs. Like views, which bytes a device keeps is app-level and is not modeled in the ontologies. Nothing in `pod.ttl` or `other/sources.ttl` needs to change.

A per-device policy could be:

- a size threshold above which a phone fetches on demand (a scanned page stays local, an X-ray does not);
- media-type rules (`application/dicom` is always on demand on a phone);
- per-pod overrides ("keep this pod's images on this phone");
- an indicator in the Files area marking an item whose bytes are not on this device.

### Constraints

- **The bytes must exist somewhere the member can reach.** storage.md allows no cloud copy except a backup service the member has invited. A member whose only device is a phone either keeps imaging on the phone, invites a backup service to hold it, or does not import it.
- **Sharing multiplies storage.** A file travels with the graph that holds it, so every member of a pod receives each imaging study in it. The same per-device policy applies to them, but where a member who joined on a phone fetches bytes from (another member's device over the PDN, or only their own devices) is not defined.
- **Imports should not pull imaging by default on a phone.** A provider service or health-store connector importing a patient's history to a phone should fetch structured data and leave imaging, or embedded base64 binaries, for a device with room, or for when the member opens them.

## What the main docs already cover

- **README.md**
  - [Personal Categories](../README.md#personal-categories): the Health & Wellness branch (Medical with History, Insurance, Provider, Primary Care Physician and Medical Appointment; Dental; Vision; Fitness; Mental Health), the authoritative descriptions of each, and `podcat:Legal`'s healthcare proxy.
  - [Pet Categories](../README.md#pet-categories): Health → Medical (Veterinarians, Vet Visits, Medications, Vaccinations, Devices) and Insurance; a pet's medical life sits in the pet's own space.
  - [The Placement Rules](../README.md#the-placement-rules): a patient's health pods go in the patient's space, and a provider pod goes with the person the provider treats.
  - [Possession-Related Classes and Properties](../README.md#possession-related-classes-and-properties): `p:PhysicalHealthInsuranceCard`.
  - [Persona Ontology Files](../README.md#persona-ontology-files): `pshapes:HealthWellnessShape` and `pshapes:PrimaryCarePhysicianShape`.
  - [Form Shapes](../README.md#form-shapes): the Health & Wellness, Primary Care Physician, Medical History, Medical Insurance, Medical Appointment and Pet Medications rows.
  - [Service Ontology](../README.md#service-ontology): `s:ServiceProvider` and `s:providedBy`.
- **other-ontologies.md**
  - [Medical Ontology](../other-ontologies.md#medical-ontology): the record classes, medications, Reused External Vocabulary (DrOn, ChEBI, CCO units, and the FHIR decision), and the shapes.
  - [Pets Ontology](../other-ontologies.md#pets-ontology): what a pet is.
  - [Mentions Ontology](../other-ontologies.md#mentions-ontology) and [Sources Ontology](../other-ontologies.md#sources-ontology).
- **app-behavior.md:** Lazy Instantiation, Form Fields from SHACL Shapes, Services, Pod Interface and Connectors.
- **notes/open-items.md:** Assistant 6 (a pet's spay/neuter status), Pod categories 2 (a concept for medical specialists), and the Medical records section added with this note.

## Examples in example.md

| Pod | Space | Category tag | Graphs | What it shows |
|---|---|---|---|---|
| *Sophia's Health* | Sophia Walker | `podcat:HealthWellness` | 17 (form), 35 (member) | Height with a measurement in inches, eye color and hair color as CCO qualities |
| *Jane Starostina* | Sophia Walker | `podcat:PrimaryCarePhysician` | 25 (form), 34 (member) | A physician with `p:specialty` "Endocrinology" |
| *Appointment* | Sophia Walker | `podcat:MedicalAppointment` | 26 (form), 28 and 30 (members) | Alice and Dave's shared `med:CareSummary` (structured albuterol and cetirizine, allergy, insurance, the insurer and pharmacy as mentions) and a `med:Appointment` with Dr. Starostina; `sophia-insurance-card.png` as an attachment |
| *Marcus Bell* | Alice Walker (default) | `podcat:PrimaryCarePhysician` | 109, 110 | Alice's own doctor (Internal Medicine) |
| *Ruth Alvarez* | Paula Arnold | `podcat:PrimaryCarePhysician` | 111, 112 | Paula's doctor (Geriatrics); with the two above, shows three PCP pods that only their spaces tell apart |
| *Medical* | Ginger | `podcat:PetMedications` | 32 (form), 33 and 57 (members) | Ginger's `med:MedicationList`: Clavamox (two ChEBI ingredients, a DrOn tablet, an integer dose, a dated course) and glucosamine (a decimal teaspoon dose, ongoing); shared with Paula |
| *Untitled-1* | Ginger | `podcat:PetCareAndFeeding` | 58, 59 (members), 60 (form) | Care and feeding, not medical; shown for contrast |
| *Things* | Alice Walker (default) | `podcat:Things` | 22 | `:Alice_HealthInsuranceCard`, a `p:PhysicalHealthInsuranceCard` located in her wallet |

The walk-throughs are in example.md's [Taking Care of Sophia](../example.md#taking-care-of-sophia), [Caring for Ginger](../example.md#caring-for-ginger), [Placing Pods in Spaces](../example.md#placing-pods-in-spaces) (the primary care physicians) and [Possessions (Things)](../example.md#possessions-things). The diagrams are `example/images/medical.png` and `example/images/sophia.png`.

**What the examples do not show:**

- no medical data that arrived from a provider service or a health-store connector;
- no medical credential;
- no extraction from the insurance-card scan (it is an attachment, unclaimed);
- no medical history, insurance policy, vaccination or vet-visit pod.

## Open questions

Recorded in [open-items.md](open-items.md#medical-records):

1. Provider services as pod members.
2. Platform health stores as connectors.
3. Importing FHIR.
4. Which bytes each device keeps.
5. Medical imaging as a source kind.
6. Structured conditions and allergies.
