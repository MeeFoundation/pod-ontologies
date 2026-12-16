---
id: http://www.example.org/elepod/pods/pod-65
title: "Emergency"
type: pod-databook
version: 2.0.0
created: 2026-12-15
description: >
  Pod DataBook for the "Emergency" pod (category tag: podcat:Emergency), in Alice's default pod space: the Walker household's emergency plan. Dave created the pod and shared it with Alice and Sophia, so it is a three-member pod with member entries about :Dave, :Self and :Sophia_Walker, and one form tool whose topic is the plan itself (:Walker_Emergency_Plan), to which each member contributes one graph.
pod:
  categoryTag:
    - "podcat:Emergency"
  creator: ":Dave"
  owner: ":Dave"
  member:
    - id: "http://www.example.org/elepod/graphs/graph-128"
      claimant: ":Self"
      subject: ":Self"
      shape: "pshapes:ContactInfoShape"
    - id: "http://www.example.org/elepod/graphs/graph-130"
      claimant: ":Dave"
      subject: ":Dave"
      shape: "pshapes:ContactInfoShape"
    - id: "http://www.example.org/elepod/graphs/graph-131"
      claimant: ":Sophia_Walker"
      subject: ":Sophia_Walker"
      shape: "pshapes:ContactInfoShape"
  tool:
    - id: "http://www.example.org/elepod/tools/tool-48"
      type: "form"
      formTopic: ":Walker_Emergency_Plan"
      graph:
        - id: "http://www.example.org/elepod/graphs/graph-129"
          claimant: ":Dave"
          shape: "emergencyshapes:EmergencyPlanShape"
        - id: "http://www.example.org/elepod/graphs/graph-132"
          claimant: ":Self"
          shape: "emergencyshapes:EmergencyPlanShape"
        - id: "http://www.example.org/elepod/graphs/graph-133"
          claimant: ":Sophia_Walker"
          shape: "emergencyshapes:EmergencyPlanShape"
---

## Graphs

<a id="graph-128"></a>
### Graph 128

#### Overview

This graph captures Alice's own bare identity claim (just her given name) — her `member` entry, satisfying `ContactInfoShape`, the `podcat:Emergency` template's `pod:memberShape`. Alice is both the claimant and the subject.

#### Graph

```turtle
<!-- databook:id: emergency-alice-member-graph -->
<!-- databook:graph: http://www.example.org/elepod/graphs/graph-128#graph -->
@prefix : <http://www.example.org/elepod#> .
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

This graph is Dave's part of the Walker household's emergency plan — the household's own part, which Dave wrote when he created the pod. The plan, `:Walker_Emergency_Plan`, is the form tool's topic, so it is named here and in each member's graph about it, and the app shows the three graphs merged as one plan. Dave adds a contact, their neighbor Karen Lee, whose name he typed and whose match he has not confirmed, so her `emergency:EmergencyContact` carries a name and a phone number and no `mention:person`; two meeting places, one near the house and one out of town; an evacuation plan, since the house is in Paradise, California, where a wildfire can close the roads; and where the shutoffs are. He also adds his own `emergency:CoveredPerson` entry. Validated by `EmergencyPlanShape` (`other/shacl/emergency-shacl.ttl`). Dave is the claimant.

#### Graph

```turtle
<!-- databook:id: emergency-dave-plan-graph -->
<!-- databook:graph: http://www.example.org/elepod/graphs/graph-129#graph -->
@prefix : <http://www.example.org/elepod#> .
@prefix persona: <http://mee.foundation/ontologies/persona#> .
@prefix emergency: <http://mee.foundation/ontologies/emergency#> .
@prefix med: <http://mee.foundation/ontologies/medical#> .
@prefix mention: <http://mee.foundation/ontologies/mention#> .
@prefix prov: <http://www.w3.org/ns/prov#> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:Walker_Emergency_Plan rdf:type owl:NamedIndividual ,
               emergency:EmergencyPlan .
:Dave rdf:type owl:NamedIndividual ,
               persona:Person .

:Walker_Emergency_Plan
    emergency:covers :Walker_Emergency_Covered_Dave ;
    emergency:contact :Walker_Emergency_Contact_Karen ;
    emergency:meetingPlace "The mailbox at the end of our driveway" ,
                           "The Chico Mall parking lot, by the north entrance" ;
    emergency:evacuationPlan "Leave by the Skyway toward Chico; if it is closed, take Clark Road south. Alice collects Sophia from school; Dave takes Ginger in his carrier. The go-bag is on the hall closet shelf." ;
    emergency:utilityShutoffs "Gas: the meter on the north side of the house, a quarter turn with the wrench hanging beside it. Water: the main valve in the box by the street. Electric: the main breaker in the garage panel." .

:Walker_Emergency_Covered_Dave rdf:type owl:NamedIndividual ,
               emergency:CoveredPerson ;
    emergency:person :Dave ;
    med:medicalHistoryNote "High blood pressure; takes lisinopril daily." .

:Walker_Emergency_Contact_Karen rdf:type owl:NamedIndividual ,
               emergency:EmergencyContact ;
    mention:nameAsWritten "Karen Lee" ;
    emergency:relationship "Neighbor" ;
    emergency:contactPhone "+15305550143" ;
    emergency:priority "2"^^xsd:positiveInteger .
```

<a id="graph-130"></a>
### Graph 130

#### Overview

This graph captures Dave's own bare identity claim (just his given name) — his `member` entry, claimed from his own instance of the app. Dave is both the claimant and the subject.

#### Graph

```turtle
<!-- databook:id: emergency-dave-member-graph -->
<!-- databook:graph: http://www.example.org/elepod/graphs/graph-130#graph -->
@prefix : <http://www.example.org/elepod#> .
@prefix cco: <https://w3id.org/cco-domains/cco/> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix persona: <http://mee.foundation/ontologies/persona#> .

:Dave rdf:type owl:NamedIndividual ,
               persona:Person .

:Dave <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → GivenName
    rdf:type cco:ent00000002 ;  # GivenName
    <https://w3id.org/cco-domains/cco/ont00001765> "Dave"  # has text value
] .
```

<a id="graph-131"></a>
### Graph 131

#### Overview

This graph captures Sophia's own bare identity claim (just her given name) — her `member` entry, claimed from her own instance of the app when she joined the pod her father shared with her. Like her member entry in the Soccer Carpool pod, it is a claim she makes about herself; elsewhere she is mostly the subject of her parents' claims. Sophia is both the claimant and the subject.

#### Graph

```turtle
<!-- databook:id: emergency-sophia-member-graph -->
<!-- databook:graph: http://www.example.org/elepod/graphs/graph-131#graph -->
@prefix : <http://www.example.org/elepod#> .
@prefix cco: <https://w3id.org/cco-domains/cco/> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix persona: <http://mee.foundation/ontologies/persona#> .

:Sophia_Walker rdf:type owl:NamedIndividual ,
               persona:Person .

:Sophia_Walker <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → GivenName
    rdf:type cco:ent00000002 ;  # GivenName
    <https://w3id.org/cco-domains/cco/ont00001765> "Sophia"  # has text value
] .
```

<a id="graph-132"></a>
### Graph 132

#### Overview

This graph is Alice's part of the household's emergency plan: her own `emergency:CoveredPerson` entry, with her allergy, and a contact, her mother Paula, whose match she has confirmed as `:Paula_Arnold`. Alice is the claimant.

Paula's phone number is a copied value. Paula gave it in her own member entry in the *Medical* pod about Ginger (graph 57), which Alice and Paula share, and Alice copied it into the plan. A contact's phone is a literal the contact holds directly, with no node of its own to carry an origin, so an `rdf:Statement` reifying the triple carries `prov:wasDerivedFrom` naming graph 57 (README's Graphs section). Unlike the example's other copies, this one is made with a warning: Dave and Sophia are members of this pod but not of the *Medical* pod, so the app told Alice that the copy would show them the number, and she went ahead (app-behavior.md's Copying Content Between Pods).

#### Graph

```turtle
<!-- databook:id: emergency-alice-plan-graph -->
<!-- databook:graph: http://www.example.org/elepod/graphs/graph-132#graph -->
@prefix : <http://www.example.org/elepod#> .
@prefix persona: <http://mee.foundation/ontologies/persona#> .
@prefix emergency: <http://mee.foundation/ontologies/emergency#> .
@prefix med: <http://mee.foundation/ontologies/medical#> .
@prefix mention: <http://mee.foundation/ontologies/mention#> .
@prefix prov: <http://www.w3.org/ns/prov#> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:Walker_Emergency_Plan rdf:type owl:NamedIndividual ,
               emergency:EmergencyPlan .
:Self rdf:type owl:NamedIndividual ,
               persona:Person .

:Paula_Arnold rdf:type owl:NamedIndividual ,
               persona:Person .

:Walker_Emergency_Plan
    emergency:covers :Walker_Emergency_Covered_Alice ;
    emergency:contact :Walker_Emergency_Contact_Paula .

:Walker_Emergency_Covered_Alice rdf:type owl:NamedIndividual ,
               emergency:CoveredPerson ;
    emergency:person :Self ;
    med:allergy "Shellfish" .

:Walker_Emergency_Contact_Paula rdf:type owl:NamedIndividual ,
               emergency:EmergencyContact ;
    mention:nameAsWritten "Paula Arnold" ;
    mention:person :Paula_Arnold ;  # confirmed by Alice
    emergency:relationship "Grandmother" ;
    emergency:contactPhone "+19165550172" ;
    emergency:priority "1"^^xsd:positiveInteger .

# The phone number's origin: a literal held directly by the contact has no node of
# its own, so a statement reifying the triple records where it was copied from.
[] rdf:type rdf:Statement ;
    rdf:subject :Walker_Emergency_Contact_Paula ;
    rdf:predicate emergency:contactPhone ;
    rdf:object "+19165550172" ;
    prov:wasDerivedFrom <http://www.example.org/elepod/graphs/graph-57> .  # where Paula claimed it
```

<a id="graph-133"></a>
### Graph 133

#### Overview

This graph is Sophia's part of the household's emergency plan: her own `emergency:CoveredPerson` entry, with her allergy and her asthma, which match the care summary her parents keep for her (graph 26). Sophia states them herself, from her own instance of the app, so the facts about her health in the plan are her claim, not her parents'. Sophia is the claimant.

#### Graph

```turtle
<!-- databook:id: emergency-sophia-plan-graph -->
<!-- databook:graph: http://www.example.org/elepod/graphs/graph-133#graph -->
@prefix : <http://www.example.org/elepod#> .
@prefix persona: <http://mee.foundation/ontologies/persona#> .
@prefix emergency: <http://mee.foundation/ontologies/emergency#> .
@prefix med: <http://mee.foundation/ontologies/medical#> .
@prefix mention: <http://mee.foundation/ontologies/mention#> .
@prefix prov: <http://www.w3.org/ns/prov#> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:Walker_Emergency_Plan rdf:type owl:NamedIndividual ,
               emergency:EmergencyPlan .
:Sophia_Walker rdf:type owl:NamedIndividual ,
               persona:Person .

:Walker_Emergency_Plan
    emergency:covers :Walker_Emergency_Covered_Sophia .

:Walker_Emergency_Covered_Sophia rdf:type owl:NamedIndividual ,
               emergency:CoveredPerson ;
    emergency:person :Sophia_Walker ;
    med:allergy "Penicillin" ;
    med:medicalHistoryNote "Mild persistent asthma; carries an albuterol inhaler." .
```
