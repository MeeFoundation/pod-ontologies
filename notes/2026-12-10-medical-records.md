# Medical Records, Human and Pet

*Elepod pod ontology — concept summary, 2026-12-10*

## The question

Medical information reaches a person in many shapes: a medication list typed in by a parent, a pet's prescription label, a scanned insurance card, a patient-portal export in HL7 FHIR, the health store on their phone. This note gathers in one place how Elepod represents human and pet medical records today, how that representation sits on BFO and CCO, which of the possible sources of the data are already provided for, and which questions are open. The decisions themselves live in README.md, other-ontologies.md and the `.ttl` files; this note points to them rather than restating them in full.

## (a) Internal representation

### Human medical records

Human medical data is spread across four places, each placed by CLAUDE.md's "Where a New Term Goes" rules.

| What | Term | File | Shape |
|---|---|---|---|
| Physical characteristics: height, eye color, hair color | CCO qualities on the `p:Person`: Height (`cco:ont00000967`) with a Ratio Measurement ICE and a CCO unit, Eye Color (`cco:ent00000040`) via *bearer of*, Scalp Hair → Hair Color via *has continuant part* | `persona.ttl` (CCO terms) | `pshapes:HealthWellnessShape`, all optional |
| A physician's specialty | `p:specialty` (free text, on the physician's own `p:Person`) | `persona.ttl` | `pshapes:PrimaryCarePhysicianShape`, paired with `pshapes:ContactInfoShape` |
| The claims needed to arrange an appointment for someone else | `ma:MedicalAppointmentRecord`: `ma:forPatient`, `ma:hasPrimaryCarePhysician`, `ma:currentMedication`, `ma:allergy`, `ma:medicalHistoryNote`, `ma:insurer`, `ma:insurancePolicyNumber`, `ma:insuranceGroupNumber`, `ma:preferredPharmacy` | `other/medical-appointments.ttl` | `mashapes:MedicalAppointmentRecordShape` |
| A health insurance card in the wallet | `p:PhysicalHealthInsuranceCard` (a `p:PhysicalCard`, CCO Material Artifact) | `persona.ttl` | — |

Points worth knowing:

- **`ma:MedicalAppointmentRecord` is a record individual, not facts on the patient.** The claims are properties of the record, which is why `persona.ttl` has no `hasX` link into it: two coordinating members share it and neither possesses it. The patient and physician are copied into the graph as bare named `p:Person` individuals so that the graph stays self-contained.
- **Medications, allergies and history are free-text strings.** `ma:currentMedication` ("Cetirizine 5mg daily"), `ma:allergy` ("Penicillin") and `ma:medicalHistoryNote` carry no drug, ingredient, dose or condition identity. The property's own comment says it may become a structured Medication class later.
- **Parties named on the record are mentions.** `ma:insurer` and `ma:preferredPharmacy` are `mention:OrganizationMention` nodes: the name as written, linked to an `o:Organization` only once the user confirms the match.
- **The shape requires very little.** It requires exactly one `ma:forPatient`, one `ma:insurer` and one `ma:insurancePolicyNumber`. Physician, history, group number and pharmacy are optional and single-valued; medications and allergies repeat.

### Pet medical records

Pet medications are fully structured, and are the project's one worked case of drug data on BFO.

- `pets:PetMedicationRecord` is the graph's record, carrying one or more `pets:hasMedication` → `pets:Medication`.
- A `pets:Medication` carries:
  - one or more `pets:hasActiveIngredient`, each a **ChEBI** class IRI (`CHEBI_2676` amoxicillin);
  - at most one `pets:hasDoseForm`, a **DrOn** dose-form class (`DRON_00000022` drug tablet);
  - exactly one `pets:hasDosageAmount`;
  - exactly one `pets:hasAdministration`;
  - optional free-text `pets:medicationBrandName`, `pets:medicationManufacturer` and `pets:medicationDuration`.
- `pets:DosageAmount` is a CCO Quality Specification (`cco:ont00000575`). Its bearer carries exactly one of *has decimal value* or *has integer value*, and *uses measurement unit* pointing at a CCO unit individual (Teaspoon, `cco:ont00001573`) only when the amount is a true measured quantity. A count of tablets has no unit, following UCUM's own stance that "tablet" is not a unit.
- `pets:MedicationAdministration` is a subclass of DrOn's *drug administration* (`DRON_00000031`), stretched from a single dose to a repeating course. It carries free-text `pets:medicationFrequencyPerDay` and exactly one BFO *occupies temporal region* link to a temporal interval with CCO start and end dates, the same pattern as address history. A missing end date means the medication is ongoing.
- The shapes are `petshapes:PetMedicationRecordShape`, `petshapes:MedicationShape`, `petshapes:DosageAmountShape` and `petshapes:MedicationAdministrationShape`, in `other/shacl/pets-shacl.ttl`. Spay/neuter status is a field on `pets:Pet` itself (`petshapes:PetShape`), not on the medical record.

### Relationship to BFO and CCO

- **CCO supplies the upper structure and the measurement machinery.** People, qualities (Height, Eye Color, Hair Color), measurement ICEs, information bearers, units of measure and temporal intervals all come from the CCO modules already vendored in `project_files/` and imported through `PersonOntology.ttl`.
- **CCO has no drug or clinical vocabulary,** so the project reaches for ontologies built on the same BFO foundation:
  - **DrOn** is described in other-ontologies.md as the only drug ontology actually built on BFO. Five upper-module classes are vendored in `project_files/dron-upper.ttl`: drug product, active ingredient, drug tablet, drug capsule and drug administration. DrOn's RxNorm-derived product classes (about 300 MB) are not vendored.
  - **ChEBI** class IRIs are cited directly and not imported, the same move DrOn itself makes.
  - `p:usesDrOnClass` and `p:usesChEBIClass` in `persona.ttl` record which of their classes the project uses, mirroring `p:usesCCOClass`.
- **Humans and pets are not modeled the same way.** The DrOn/ChEBI/CCO medication pattern lives in `other/pets.ttl` under the `pets:` namespace, so nothing about it is specific to pets except its name. Human medication data does not use it.

### FHIR

**FHIR RDF is not used anywhere in the project** (other-ontologies.md's [Reused External Vocabulary (Pets)](../other-ontologies.md#reused-external-vocabulary-pets), and comments on `pets:DosageAmount` and `pets:MedicationAdministration` in `other/pets.ttl`). The reasons recorded:

- **It is not aligned with BFO.** HL7's own documentation describes FHIR RDF as record- and transaction-oriented and says it "should not be directly interpreted as stating facts". That clashes with a model in which a graph states a claimant's claims about real entities.
- **It is large:** about 6 MB and over 1,000 classes.
- **It validates natively with ShEx, not SHACL,** while every form in Elepod is a SHACL shape the app renders directly.

FHIR's general shapes served only as informal inspiration: `Quantity` (value plus unit) for `pets:DosageAmount`, and `Timing.repeat.frequency` (frequency plus period) for `pets:MedicationAdministration`. UCUM was passed over in favor of CCO's own units.

`persona.ttl`'s ontology comment still lists "International standards alignment (Schema.org, FHIR, OpenID)" among its goals, which contradicts this.

### SHACL: how a medical form reaches a pod

Every medical form is a `pod:Form` declared by a template pod in `pod-category-templates.ttl`. A member gains it by Lazy Instantiation when they tag a pod with that category.

| Category tag | Template pod | Declared `pod:formShape` |
|---|---|---|
| `podcat:HealthWellness` | `ctpl:HealthWellnessTemplatePod` | `pshapes:HealthWellnessShape` |
| `podcat:PrimaryCarePhysician` | `ctpl:PrimaryCarePhysicianTemplatePod` | `pshapes:PrimaryCarePhysicianShape`, `pshapes:ContactInfoShape` |
| `podcat:MedicalAppointment` | `ctpl:MedicalAppointmentTemplatePod` | `mashapes:MedicalAppointmentRecordShape` |
| `podcat:PetMedications` | `ctpl:PetMedicationsTemplatePod` | `petshapes:PetMedicationRecordShape` |
| `podcat:Pets` (the pet itself, in the owner's space) | `ctpl:PetProfileTemplatePod` | `petshapes:PetShape` |

Every other health concept's template pod declares no form and names only `pshapes:ContactInfoShape` as its `pod:memberShape`:

- the human ones: `podcat:Medical`, `podcat:MedicalHistory`, `podcat:MedicalInsurance`, `podcat:MedicalProvider`, `podcat:Dental`, `podcat:Vision` and `podcat:MentalHealth` and their narrower concepts;
- the pet ones: `podcat:PetHealth`, `podcat:PetMedical`, `podcat:PetVeterinarians`, `podcat:PetVetVisits`, `podcat:PetVaccinations`, `podcat:PetDevices` and `podcat:PetInsurance`.

So medical history, insurance policies, vaccinations and vet visits currently have a category tag but no form.

## (b) Sources of the data

### Provided for today

- **Manual entry in a form.** The app derives each form's fields from its SHACL shape (app-behavior.md's [Form Fields from SHACL Shapes](../app-behavior.md#form-fields-from-shacl-shapes)). Every medical graph in the example was entered this way, by Alice.
- **Telling the Assistant.** A claim ("Sophia is allergic to penicillin") is recorded by the Assistant into the right pod and form, following the placement rules (assistant.md's [What the User Types](../assistant.md#what-the-user-types) and [How to Organize Information](../assistant.md#how-to-organize-information)). Open-items Assistant 6 records one case the rules do not yet settle: a pet's spay/neuter status.
- **A scan or photo of a document.** A file is a `sources:SourceItem` asserted in a graph and claimed by that graph's claimant. An attachment is held by `pod:attachment`, with no claimant. A structured record read out of a file records a `sources:Extraction` (method `manual`, `ocr`, `llm` or `parser`), and `sources:authoritativeSource` names which carrier wins when they disagree (other-ontologies.md's [Sources Ontology](../other-ontologies.md#sources-ontology)).
- **A signed credential.** Through the `pod:Browser` connector, an issuer's verifiable credential is kept unaltered as a file and may be parsed into a record, the credential remaining its authoritative source (app-behavior.md's [Browser Extension](../app-behavior.md#browser-extension)). Nothing medical uses this yet; a vaccination certificate or an insurance credential would.

### Mechanisms that exist but have not been applied to medicine

- **A provider as a pod member.** An organization's own service joins a pod as an `s:ServiceProvider` member, reaches it through the Pod Interface like any other member, and claims its own graph, attributed to the `s:providedBy` organization (app-behavior.md's [Services](../app-behavior.md#services) and [Pod Interface](../app-behavior.md#pod-interface)). The Citibank pod is the worked case: graph 76 is the bank's own claimed record about Alice. A hospital, clinic, lab, pharmacy or patient portal would join the same way, and its records would arrive as its claims, alongside the patient's own claims and never merged with them. app-behavior.md's "Inviting Service Providers" section is still a placeholder.
- **A platform health store as a connector.** A capability on the member's own device (Apple HealthKit, Android Health Connect) fits `pod:Connector`, as `pod:Contacts` does for the address book. It would never be a member, would belong to one member's copy of the pod alone, would never be sent on a share, and would keep its sync bookkeeping in `pod:moduleTag`s under its own namespace (app-behavior.md's [Connectors](../app-behavior.md#connectors)). No `pod:Connector` subclass for it exists yet.
- **FHIR as an input format.** Rejecting FHIR RDF as a vocabulary does not stop the app from reading FHIR. Both a provider service and a health-store connector would receive FHIR (HealthKit's clinical records are FHIR resources) and translate them at the boundary, as the Contacts connector maps vCard onto Persona terms. No mapping is defined: which FHIR resources (`MedicationStatement`, `AllergyIntolerance`, `Condition`, `Immunization`, `Coverage`, `Observation`) map to which Elepod terms, and what is kept as an unaltered source file beside the structured record.

## (c) What the main docs already cover

- **README.md**
  - [Personal Categories](../README.md#personal-categories): the Health & Wellness branch (Medical with History, Insurance, Provider, Primary Care Physician and Medical Appointment; Dental; Vision; Fitness; Mental Health), the authoritative descriptions of each, and `podcat:Legal`'s healthcare proxy.
  - [Pet Categories](../README.md#pet-categories): Health → Medical (Veterinarians, Vet Visits, Medications, Vaccinations, Devices) and Insurance; a pet's medical life sits in the pet's own space.
  - [The Placement Rules](../README.md#the-placement-rules): a patient's health pods go in the patient's space, and a provider pod goes with the person the provider treats.
  - [Possession-Related Classes and Properties](../README.md#possession-related-classes-and-properties): `p:PhysicalHealthInsuranceCard`.
  - [Persona Ontology Files](../README.md#persona-ontology-files): `pshapes:HealthWellnessShape` and `pshapes:PrimaryCarePhysicianShape`.
  - [Form Shapes](../README.md#form-shapes): the Health & Wellness, Primary Care Physician, Medical Appointment and Pet Medications rows.
  - [Service Ontology](../README.md#service-ontology): `s:ServiceProvider` and `s:providedBy`.
- **other-ontologies.md**
  - [Pets Ontology](../other-ontologies.md#pets-ontology): Medication-Related Classes and Properties, Reused External Vocabulary (DrOn, ChEBI, CCO units, and the FHIR decision), and the shapes.
  - [Medical Appointments Ontology](../other-ontologies.md#medical-appointments-ontology).
  - [Mentions Ontology](../other-ontologies.md#mentions-ontology) and [Sources Ontology](../other-ontologies.md#sources-ontology).
- **app-behavior.md:** Lazy Instantiation, Form Fields from SHACL Shapes, Services, Pod Interface and Connectors.
- **notes/open-items.md:** Assistant 6 (a pet's spay/neuter status), Pod categories 2 (a concept for medical specialists), and the Medical records section added with this note.

## (d) Examples in example.md

| Pod | Space | Category tag | Graphs | What it shows |
|---|---|---|---|---|
| *Sophia's Health* | Sophia Walker | `podcat:HealthWellness` | 17 (form), 35 (member) | Height with a measurement in inches, eye color and hair color as CCO qualities |
| *Jane Starostina* | Sophia Walker | `podcat:PrimaryCarePhysician` | 25 (form), 34 (member) | A physician with `p:specialty` "Endocrinology" |
| *Appointment* | Sophia Walker | `podcat:MedicalAppointment` | 26 (form), 28 and 30 (members) | Alice and Dave's shared `ma:MedicalAppointmentRecord`: free-text medications and allergy, the insurer and pharmacy as mentions; `sophia-insurance-card.png` as an attachment |
| *Marcus Bell* | Alice Walker (default) | `podcat:PrimaryCarePhysician` | 109, 110 | Alice's own doctor (Internal Medicine) |
| *Ruth Alvarez* | Paula Arnold | `podcat:PrimaryCarePhysician` | 111, 112 | Paula's doctor (Geriatrics); with the two above, shows three PCP pods that only their spaces tell apart |
| *Medical* | Ginger | `podcat:PetMedications` | 32 (form), 33 and 57 (members) | Ginger's structured medications: Clavamox (two ChEBI ingredients, a DrOn tablet, an integer dose, a dated course) and glucosamine (a decimal teaspoon dose, ongoing); shared with Paula |
| *Untitled-1* | Ginger | `podcat:PetCareAndFeeding` | 58, 59 (members), 60 (form) | Care and feeding, not medical; shown for contrast |
| *Things* | Alice Walker (default) | `podcat:Things` | 22 | `:Alice_HealthInsuranceCard`, a `p:PhysicalHealthInsuranceCard` located in her wallet |

The walk-throughs are in example.md's [Taking Care of Sophia](../example.md#taking-care-of-sophia), [Caring for Ginger](../example.md#caring-for-ginger), [Placing Pods in Spaces](../example.md#placing-pods-in-spaces) (the primary care physicians) and [Possessions (Things)](../example.md#possessions-things). The diagrams are `example/images/medical.png` and `example/images/sophia.png`.

**What the examples do not show:**

- no medical data that arrived from a provider service or a health-store connector;
- no structured human medication;
- no medical credential;
- no extraction from the insurance-card scan (it is an attachment, unclaimed);
- no medical history, insurance policy, vaccination or vet-visit pod.

## Open questions

Recorded in [open-items.md](open-items.md#medical-records):

1. Structured human medications.
2. Provider services as pod members.
3. Platform health stores as connectors.
4. Importing FHIR.
5. The FHIR claim in `persona.ttl`.
