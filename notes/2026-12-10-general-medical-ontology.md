# One Medical Ontology for People and Pets

*Elepod pod ontology — concept summary, 2026-12-10*

## The decision

Medical records are modeled by one `other/` peer ontology, `other/medical.ttl` (prefix `med:`, both in Turtle and in the docs), with its shapes in `other/shacl/medical-shacl.ttl` (`medshapes:`). People and pets share it: a record names its patient with `med:forPatient`, which takes a `p:Person` or a `pets:Pet`.

## Why one ontology

- **A record about an appointment should describe an appointment.** What two carers share to arrange appointments for a patient is mostly facts about the patient: medications, allergies, history, insurance, physician, pharmacy. Those facts are a care summary, and the appointment itself (when, with whom, where, why) is a record of its own.
- **The same facts have categories of their own.** `podcat:MedicalHistory` and `podcat:MedicalInsurance` each need a form, and the vocabulary those forms need is the vocabulary the care summary uses.
- **Medications have one model.** The structured DrOn/ChEBI/CCO medication pattern has nothing pet-specific in it, so a person's medications and a pet's are recorded the same way.
- **A FHIR mapping needs targets.** When Elepod imports records from external health systems, each common FHIR resource needs one Elepod class to map onto. The record classes are those targets.
- **One file per domain.** `other/banking.ttl` already holds two record classes; the domain here is "medical", and every term's subject is a record, so it belongs in `other/` (CLAUDE.md's rule 1).

## The record classes

| Class | What it holds | Form declared by |
|---|---|---|
| `med:MedicationList` | the medications one patient takes or has taken | `podcat:PetMedications` |
| `med:MedicalHistory` | allergies, conditions and a history note, all free text | `podcat:MedicalHistory` |
| `med:InsurancePolicy` | insurer (a mention), policy and group numbers, the patients covered | `podcat:MedicalInsurance` |
| `med:Appointment` | patient, provider, time, location, reason | `podcat:MedicalAppointment` |
| `med:CareSummary` | what carers share: patient, primary care physician, medications, allergies, history note, insurance, preferred pharmacy | `podcat:MedicalAppointment`, on the same form as the appointment |

Medications are structured: `med:Medication`, with ChEBI active ingredients, a DrOn dose form, a `med:DosageAmount` (a CCO Quality Specification with the value and optional unit on an information bearer) and a `med:MedicationAdministration` (DrOn drug administration over a BFO temporal interval). `other/medical.ttl` imports `project_files/dron-upper.ttl`.

## What stays elsewhere

- **`other/pets.ttl`** keeps what a pet *is*: name, species, breed, birth date, body weight, sex and spay/neuter status, and care and feeding.
- **`persona.ttl`** keeps what describes a person themselves: a physician's `p:specialty`, the CCO physical characteristics the Health & Wellness form records, and `p:PhysicalHealthInsuranceCard`.

## In the example

- The *Appointment* pod in Sophia's space holds one form with both shapes: a `med:CareSummary` for Sophia (two structured medications, an allergy, insurance, the insurer and pharmacy as mentions) and a `med:Appointment` with her primary care physician.
- The *Medical* pod in Ginger's space holds a `med:MedicationList` whose patient is Ginger.

## Still open

Structured conditions and allergies, a form for vaccinations and vet visits, and reuse of `medshapes:InsurancePolicyShape` by the dental, vision, mental-health and pet insurance categories. The medical-records questions in [open-items.md](open-items.md#medical-records) (provider services, health-store connectors, the FHIR mapping, device storage, imaging) are unchanged.
