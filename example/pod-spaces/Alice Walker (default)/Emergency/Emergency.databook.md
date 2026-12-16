---
id: http://www.example.org/tpod/pods/pod-65
title: "Emergency"
type: pod-databook
version: 1.0.0
created: 2026-12-15
description: >
  Pod DataBook for the "Emergency" pod (category tag: podcat:Emergency), in Alice's default pod space: her own emergency plan and what responders need to know about her health. It is a one-member pod with one member entry about :Self and one form-tool graph whose topic is :Self.
tpod:
  categoryTag:
    - "podcat:Emergency"
  creator: ":Self"
  owner: ":Self"
  member:
    id: "http://www.example.org/tpod/graphs/graph-128"
    claimant: ":Self"
    subject: ":Self"
    shape: "pshapes:ContactInfoShape"
  tool:
    - id: "http://www.example.org/tpod/tools/tool-48"
      type: "form"
      formTopic: ":Self"
      graph:
        - id: "http://www.example.org/tpod/graphs/graph-129"
          claimant: ":Self"
          shape:
            - "emergencyshapes:EmergencyPlanShape"
            - "medshapes:MedicalHistoryShape"
---

## Graphs

<a id="graph-128"></a>
### Graph 128

#### Overview

This graph captures Alice's own bare identity claim (just her given name) — the pod's one required `member` entry, satisfying `ContactInfoShape`, the `podcat:Emergency` template's `pod:memberShape`. Alice is both the claimant and the subject.

#### Graph

```turtle
<!-- databook:id: emergency-alice-member-graph -->
<!-- databook:graph: http://www.example.org/tpod/graphs/graph-128#graph -->
@prefix : <http://www.example.org/tpod#> .
@prefix cco: <https://w3id.org/cco-domains/cco/> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix persona: <http://mee.foundation/ontologies/persona#> .

:Self rdf:type owl:NamedIndividual ,
               persona:Person .

:Self <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → GivenName
    rdf:type cco:ent00000002 ;  # GivenName
    <https://w3id.org/cco-domains/cco/ont00001765> "Alice"  # has text value
] .
```

<a id="graph-129"></a>
### Graph 129

#### Overview

This graph is Alice's emergency plan, the content of the one form tool `podcat:Emergency`'s template declares, which carries two shapes. The `emergency:EmergencyPlan` (`EmergencyPlanShape`, `other/shacl/emergency-shacl.ttl`) says whom to call and what the household does: Dave first, then her mother Paula, each an `emergency:EmergencyContact` — a `mention:PersonMention` Alice has confirmed as `:Dave` and `:Paula_Arnold` — with a relationship, a phone number and a priority; two meeting places, one near the house and one out of town; an evacuation plan, since the house is in Paradise, California, where a wildfire can close the roads; and where the shutoffs are. The `med:MedicalHistory` (`MedicalHistoryShape`, `other/shacl/medical-shacl.ttl`) says what responders need to know about her: an allergy and a condition. Both records name `:Self` — `emergency:forPerson` and `med:forPatient`, each its shape's `pod:topicProperty` — which the app writes from the tool's `pod:formTopic` and shows no field for (integrity.md's TTL-11). Alice is the claimant.

Both phone numbers are copied values, the reason a plan like this can stand on its own without drifting from the pods it gathers from. Dave gave his in his own member entry in the *Appointment* pod about Sophia (graph 28), and Paula hers in hers in the *Medical* pod about Ginger (graph 57), and Alice copied each into the plan. A contact's phone is a literal the contact holds directly, with no node of its own to carry an origin, so an `rdf:Statement` reifying each triple carries `prov:wasDerivedFrom` naming the graph where its party claimed it (README's Graphs section). The app copied them without a warning: this pod's only member is Alice, who received both numbers already, so no one new sees them; and when either number changes, the app offers to update every copy (app-behavior.md's Copying Content Between Pods).

#### Graph

```turtle
<!-- databook:id: emergency-alice-plan-graph -->
<!-- databook:graph: http://www.example.org/tpod/graphs/graph-129#graph -->
@prefix : <http://www.example.org/tpod#> .
@prefix persona: <http://mee.foundation/ontologies/persona#> .
@prefix emergency: <http://mee.foundation/ontologies/emergency#> .
@prefix med: <http://mee.foundation/ontologies/medical#> .
@prefix mention: <http://mee.foundation/ontologies/mention#> .
@prefix prov: <http://www.w3.org/ns/prov#> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:Self rdf:type owl:NamedIndividual ,
               persona:Person .

:Dave rdf:type owl:NamedIndividual ,
               persona:Person .

:Paula_Arnold rdf:type owl:NamedIndividual ,
               persona:Person .

:Alice_Emergency_Plan rdf:type owl:NamedIndividual ,
               emergency:EmergencyPlan ;
    emergency:forPerson :Self ;
    emergency:contact :Alice_Emergency_Contact_Dave ,
                      :Alice_Emergency_Contact_Paula ;
    emergency:meetingPlace "The mailbox at the end of our driveway" ,
                           "The Chico Mall parking lot, by the north entrance" ;
    emergency:evacuationPlan "Leave by the Skyway toward Chico; if it is closed, take Clark Road south. Alice collects Sophia from school; Dave takes Ginger in her carrier. The go-bag is on the hall closet shelf." ;
    emergency:utilityShutoffs "Gas: the meter on the north side of the house, a quarter turn with the wrench hanging beside it. Water: the main valve in the box by the street. Electric: the main breaker in the garage panel." .

:Alice_Emergency_Contact_Dave rdf:type owl:NamedIndividual ,
               emergency:EmergencyContact ;
    mention:nameAsWritten "Dave Walker" ;
    mention:person :Dave ;  # confirmed by Alice
    emergency:relationship "Husband" ;
    emergency:contactPhone "+19165550198" ;
    emergency:priority "1"^^xsd:positiveInteger .

:Alice_Emergency_Contact_Paula rdf:type owl:NamedIndividual ,
               emergency:EmergencyContact ;
    mention:nameAsWritten "Paula Arnold" ;
    mention:person :Paula_Arnold ;  # confirmed by Alice
    emergency:relationship "Mother" ;
    emergency:contactPhone "+19165550172" ;
    emergency:priority "2"^^xsd:positiveInteger .

# Each phone number's origin: a literal held directly by the contact has no node of
# its own, so a statement reifying the triple records where it was copied from.
[] rdf:type rdf:Statement ;
    rdf:subject :Alice_Emergency_Contact_Dave ;
    rdf:predicate emergency:contactPhone ;
    rdf:object "+19165550198" ;
    prov:wasDerivedFrom <http://www.example.org/tpod/graphs/graph-28> .  # where Dave claimed it

[] rdf:type rdf:Statement ;
    rdf:subject :Alice_Emergency_Contact_Paula ;
    rdf:predicate emergency:contactPhone ;
    rdf:object "+19165550172" ;
    prov:wasDerivedFrom <http://www.example.org/tpod/graphs/graph-57> .  # where Paula claimed it

:Alice_Medical_History rdf:type owl:NamedIndividual ,
               med:MedicalHistory ;
    med:forPatient :Self ;
    med:allergy "Penicillin" ;
    med:condition "Mild asthma" ;
    med:medicalHistoryNote "Carries an albuterol inhaler in her purse." .
```
