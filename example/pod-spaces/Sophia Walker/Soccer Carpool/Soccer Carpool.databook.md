---
id: http://www.example.org/elepod/pods/pod-67
title: "Soccer Carpool"
type: pod-databook
version: 1.0.0
created: 2026-12-16
description: >
  Pod DataBook for the "Soccer Carpool" pod (category tag: podcat:SportsEntertainment; user tag:
  "Sophia"), in Alice's pod space for Sophia: two families, the Walkers and the Flintstones,
  carpooling Sophia and Pebbles to their weekly after-school soccer match. Fred drives both girls
  from school to the field, and Alice or Dave drives them home. Alice created the pod and made Fred
  a second owner, then shared it with Dave, Fred, Sophia and Pebbles, so it is a five-member pod
  with member entries about :Self, :Dave, :Fred_Flintstone, :Sophia_Walker and
  :Pebbles_Flintstone, each a given-name stub claimed by its own member. Besides its note, it
  carries a calendar holding the weekly match and a map showing each member's live position from
  one hour before each match until one hour after it. Neither the calendar's entries nor the map's
  content are carried in this scaffolding.
pod:
  categoryTag:
    - "podcat:SportsEntertainment"
  space:
    id: "http://www.example.org/elepod/spaces/space-1"
    name: "Sophia Walker"
    root: "podcat:Person"
    subject: ":Sophia_Walker"
  creator: ":Self"
  owner:
    - ":Self"
    - ":Fred_Flintstone"
  userTag:
    - "Sophia"
  member:
    - id: "http://www.example.org/elepod/graphs/graph-138"
      claimant: ":Self"
      subject: ":Self"
      shape: "pshapes:ContactInfoShape"
    - id: "http://www.example.org/elepod/graphs/graph-139"
      claimant: ":Dave"
      subject: ":Dave"
      shape: "pshapes:ContactInfoShape"
    - id: "http://www.example.org/elepod/graphs/graph-140"
      claimant: ":Fred_Flintstone"
      subject: ":Fred_Flintstone"
      shape: "pshapes:ContactInfoShape"
    - id: "http://www.example.org/elepod/graphs/graph-141"
      claimant: ":Sophia_Walker"
      subject: ":Sophia_Walker"
      shape: "pshapes:ContactInfoShape"
    - id: "http://www.example.org/elepod/graphs/graph-142"
      claimant: ":Pebbles_Flintstone"
      subject: ":Pebbles_Flintstone"
      shape: "pshapes:ContactInfoShape"
  tool:
    - id: "http://www.example.org/elepod/tools/tool-49"
      type: "calendar"
    - id: "http://www.example.org/elepod/tools/tool-50"
      type: "map"
---

## Graphs

<a id="graph-138"></a>
### Graph 138

#### Overview

This graph captures Alice's own bare identity claim (just her given name) — her `member` entry, satisfying `ContactInfoShape`, the `podcat:SportsEntertainment` template's `pod:memberShape`. Alice created the pod and is one of its two owners, which is recorded in the pod's `owner` values, not here. Alice is both the claimant and the subject.

#### Graph

```turtle
<!-- databook:id: carpool-alice-member-graph -->
<!-- databook:graph: http://www.example.org/elepod/graphs/graph-138#graph -->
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

<a id="graph-139"></a>
### Graph 139

#### Overview

This graph captures Dave's own bare identity claim (just his given name) — his `member` entry, claimed from his own instance of the app after Alice shared the pod with him. Dave is both the claimant and the subject.

#### Graph

```turtle
<!-- databook:id: carpool-dave-member-graph -->
<!-- databook:graph: http://www.example.org/elepod/graphs/graph-139#graph -->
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

<a id="graph-140"></a>
### Graph 140

#### Overview

This graph captures Fred's own bare identity claim (just his given name) — his `member` entry, claimed from his own instance of the app after Alice shared the pod with him. Alice made Fred the pod's second owner, one for each family, which is recorded in the pod's `owner` values, not here. Fred is both the claimant and the subject.

#### Graph

```turtle
<!-- databook:id: carpool-fred-member-graph -->
<!-- databook:graph: http://www.example.org/elepod/graphs/graph-140#graph -->
@prefix : <http://www.example.org/elepod#> .
@prefix cco: <https://w3id.org/cco-domains/cco/> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix persona: <http://mee.foundation/ontologies/persona#> .

:Fred_Flintstone rdf:type owl:NamedIndividual ,
                          persona:Person .

:Fred_Flintstone <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → GivenName
    rdf:type cco:ent00000002 ;  # GivenName
    <https://w3id.org/cco-domains/cco/ont00001765> "Fred"  # has text value
] .
```

<a id="graph-141"></a>
### Graph 141

#### Overview

This graph captures Sophia's own bare identity claim (just her given name) — her `member` entry, claimed from her own instance of the app after Alice shared the pod with her. Sophia is both the claimant and the subject.

#### Graph

```turtle
<!-- databook:id: carpool-sophia-member-graph -->
<!-- databook:graph: http://www.example.org/elepod/graphs/graph-141#graph -->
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

<a id="graph-142"></a>
### Graph 142

#### Overview

This graph captures Pebbles's own bare identity claim (just her given name) — her `member` entry, claimed from the instance of the app she uses on her own phone, which she set up to join this pod: the example's one graph Pebbles claims. Pebbles is both the claimant and the subject.

#### Graph

```turtle
<!-- databook:id: carpool-pebbles-member-graph -->
<!-- databook:graph: http://www.example.org/elepod/graphs/graph-142#graph -->
@prefix : <http://www.example.org/elepod#> .
@prefix cco: <https://w3id.org/cco-domains/cco/> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix persona: <http://mee.foundation/ontologies/persona#> .

:Pebbles_Flintstone rdf:type owl:NamedIndividual ,
                             persona:Person .

:Pebbles_Flintstone <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → GivenName
    rdf:type cco:ent00000002 ;  # GivenName
    <https://w3id.org/cco-domains/cco/ont00001765> "Pebbles"  # has text value
] .
```
