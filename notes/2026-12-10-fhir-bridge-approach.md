# Bridging FHIR and Elepod's Medical Records

*Elepod pod ontology — concept summary, 2026-12-10*

## The question

When Elepod exchanges records with external electronic health record systems, those records arrive as HL7 FHIR. Elepod's medical records (`other/medical.ttl`) are built on BFO and CCO. This note records the approach under consideration for bridging the two. It refines open item 3 in [open-items.md](open-items.md#medical-records); nothing in the ontologies changes.

## The approach

- **FHIR is a transport format, never a vocabulary.** It is not aligned with Elepod's terms by `owl:equivalentClass`. FHIR is record- and message-centric, mixing the clinical facts with metadata about the record. OWL equivalence between that and a BFO-aligned model would make a reasoner draw wrong or inconsistent conclusions.
- **The mapping is written as declarative rules,** in RML over FHIR JSON or as SPARQL `CONSTRUCT` queries over FHIR JSON-LD, and not buried in connector code. One set of rules is shared by every provider service and health-store connector, and it can be reviewed and versioned like an ontology file.
- **A mapped record is validated before it is written.** It must conform to its `medshapes:` shape, the same check a form applies, and the import records a `sources:Extraction` with method `parser`.
- **The original stays.** The FHIR bundle is kept unaltered as a `sources:SourceItem` file, which `sources:authoritativeSource` names as the record's authoritative source, as a verifiable credential is.
- **Export is the reverse mapping,** if Elepod ever writes records back to an EHR.

## What Elepod does differently from a realist clinical model

A realist pipeline would split each resource into separate nodes. For a FHIR `Condition`, that means:

- the disease, as a disposition inhering in the patient;
- a diagnosis, as an information content entity about the disease;
- the act of observation that produced the diagnosis.

Elepod maps instead onto claim records:

- **An Elepod graph states its claimant's claims.** Each `med:` class is already a record, an information entity, not the disease itself. A `Condition` becomes a `med:condition` entry on a `med:MedicalHistory`.
- **Provenance already has homes.**
  - Who asserted the record is the graph's `pod:claimant`; a provider joining as an `s:ServiceProvider` claims its own graph.
  - When and how it was read in is a `sources:Extraction`.
  - Neither needs a CCO act of observation.
- **Forms stay renderable.** Every record is one shape the app renders as a form; a three-node split per fact would not be.
- **Names use Persona's own designator classes** (given name, family name and the rest, linked by *designated by*), not a generic CCO proper name.

## Still open

- **The rule language and the engine.** The reference RML engine runs on Java, which is heavy for a phone app; the rule format can be chosen without fixing the engine.
- **Which resources map where.** `MedicationStatement`, `AllergyIntolerance`, `Condition`, `Immunization`, `Coverage`, `Observation`.
- **Structured conditions and allergies** (open item 6). The candidate vocabulary is OGMS, the Ontology for General Medical Science, which is built on BFO like DrOn.

## References

- RML, the RDF Mapping Language: <https://rml.io/specs/rml/>
- OGMS: <http://obofoundry.org/ontology/ogms.html>
- HL7 FHIR–OMOP implementation guide, code mappings: <https://build.fhir.org/ig/HL7/fhir-omop-ig/en/codemappings.html>
