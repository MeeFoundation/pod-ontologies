---
id: http://www.example.org/elepod/pods/pod-64
title: "RocketScooter"
type: pod-databook
version: 1.0.0
created: 2026-12-14
description: >
  Pod DataBook for the "RocketScooter" pod (category tag: podcat:Projects(org); user tag: "ScooterZone"). The pod holds Acme's RocketScooter project for ScooterZone, Inc., one of Acme's customers, and Alice works on it with Sam Rivera, ScooterZone's procurement manager. It sits in Alice's pod space for ScooterZone, whose subject is :ScooterZone, not in her Acme space: ScooterZone's one pod in the Acme space is its relationship pod, tagged podcat:Customers, and every other pod about Acme's dealings with ScooterZone goes in the ScooterZone space, where its tag reads as ScooterZone's projects. It is a one-member pod with a single member entry about :Self; the podcat:Projects(org) template declares no tool, so the pod carries its note alone.
pod:
  categoryTag:
    - "podcat:Projects(org)"
  space:
    id: "http://www.example.org/elepod/spaces/space-5"
    name: "ScooterZone"
    root: "podcat:Organization"
    subject: ":ScooterZone"
  creator: ":Self"
  owner: ":Self"
  userTag:
    - "ScooterZone"
  member:
    id: "http://www.example.org/elepod/graphs/graph-127"
    claimant: ":Self"
    subject: ":Self"
    shape: "pshapes:ContactInfoShape"
---

## Graphs

<a id="graph-127"></a>
### Graph 127

#### Overview

This graph is the pod's required `member` entry, claimed by and about Alice: her given name, which `ContactInfoShape`, the `podcat:Projects(org)` template's member shape, requires, and her social network link to Sam Rivera, who works on the rollout with her from the ScooterZone side. The project itself is in the pod's note. Sam has no instance of the app and is not a member of the pod, so this is the only member entry, and the pod's derived subject is `:Self`.

#### Graph

```turtle
<!-- databook:id: rocketscooter-member-graph -->
<!-- databook:graph: http://www.example.org/elepod/graphs/graph-127#graph -->
@prefix : <http://www.example.org/elepod#> .
@prefix persona: <http://mee.foundation/ontologies/persona#> .
@prefix mention: <http://mee.foundation/ontologies/mention#> .
@prefix cco: <https://w3id.org/cco-domains/cco/> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .

:Self rdf:type owl:NamedIndividual ,
               persona:Person .

:Sam_Rivera rdf:type owl:NamedIndividual ,
                     persona:Person .

:Self <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → GivenName (ContactInfoShape)
        rdf:type cco:ent00000002 ;
        <https://w3id.org/cco-domains/cco/ont00001765> "Alice"
    ] ;

    persona:hasSocialNetwork :Alice_RocketScooter_Network .


:Alice_RocketScooter_Network rdf:type owl:NamedIndividual ,
                                      cco:ont00001183 ;  # Social Network
    rdfs:label "Alice Walker's RocketScooter team"@en ;
    persona:namedMember [  # confirmed → :Sam_Rivera
        rdf:type mention:PersonMention ;
        mention:nameAsWritten "Sam Rivera" ;
        mention:person :Sam_Rivera
    ] ;
    <http://purl.obolibrary.org/obo/BFO_0000115> :Sam_Rivera .  # has member part
```
