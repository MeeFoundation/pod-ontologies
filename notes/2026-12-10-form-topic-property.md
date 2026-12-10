# A Form's Record Points at the Form's Topic

*Elepod pod ontology — concept summary, 2026-12-10*

## The question

A form tool states what it is about once, in `pod:formTopic`, precisely so that its graphs cannot disagree about it. But several form shapes also have a field naming the same party from inside the record: the patient (`med:forPatient`) on the medication list, medical history, appointment and care summary shapes, and the resident (*has participant*, `BFO_0000057`) on the residence shape. A user could fill in a patient other than the form's topic, and the Assistant, in the ginger-sneezing-a-lot session, proposed a plan step setting the patient by hand. There were two places to say one fact, and nothing kept them equal.

## What was decided

- **`pod:topicProperty`**, a new annotation property in `pod.ttl` with domain `sh:NodeShape` and range `rdf:Property`, at most one per shape, names the property by which a shape's record points at the form's topic.
- **The app writes it, and the form shows no field for it.** Its value is the tool's `pod:formTopic`, set when the graph is created, so the form's topic and its record cannot name different parties.
- **The graph keeps the triple.** Every graph is self-contained, so one extracted graph still says whose record it is. Dropping `med:forPatient` would have lost that.
- **Five shapes carry it**: `medshapes:MedicationListShape`, `MedicalHistoryShape`, `AppointmentShape` and `CareSummaryShape` (`med:forPatient`), and `residenceshapes:ResidenceShape` (*has participant*). The resident is now required, exactly one, since the app always writes it.
- **A shape whose record is the topic itself needs none**: a vehicle, an account, a passport. `med:InsurancePolicyShape`'s `med:covers` is not a topic property either: a policy's topic is the policy, and the patients it covers are a field.
- **TTL-11** (`helpers/topic-property.py`) checks the example data, which is written by hand, against the rule.
- **The Assistant's form list leaves the field out**, so it never proposes a step to set it.
