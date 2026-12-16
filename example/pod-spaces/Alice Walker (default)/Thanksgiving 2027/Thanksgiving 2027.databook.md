---
id: http://www.example.org/elepod/pods/pod-66
title: "Thanksgiving 2027"
type: pod-databook
version: 1.0.0
created: 2026-12-15
description: >
  Pod DataBook for the "Thanksgiving 2027" pod (category tag: podcat:Holidays), in Alice's default pod
  space: the Thanksgiving dinner Alice and Dave host at their home on November 25, 2027. Alice created the pod and made
  Dave a second owner, then shared it with Paula and Fred, so it is a four-member pod with member
  entries about :Self, :Dave, :Paula_Arnold and :Fred_Flintstone, each a given-name stub. The
  podcat:Holidays template declares no tool, so the pod carries no form; its content is its note,
  which all four edit, a chat Alice added, and three attachments. Neither the note nor the chat
  has a tool entry here, and the chat's messages are not carried in this scaffolding.
pod:
  categoryTag:
    - "podcat:Holidays"
  creator: ":Self"
  owner:
    - ":Self"
    - ":Dave"
  member:
    - id: "http://www.example.org/elepod/graphs/graph-134"
      claimant: ":Self"
      subject: ":Self"
      shape: "pshapes:ContactInfoShape"
    - id: "http://www.example.org/elepod/graphs/graph-135"
      claimant: ":Dave"
      subject: ":Dave"
      shape: "pshapes:ContactInfoShape"
    - id: "http://www.example.org/elepod/graphs/graph-136"
      claimant: ":Paula_Arnold"
      subject: ":Paula_Arnold"
      shape: "pshapes:ContactInfoShape"
    - id: "http://www.example.org/elepod/graphs/graph-137"
      claimant: ":Fred_Flintstone"
      subject: ":Fred_Flintstone"
      shape: "pshapes:ContactInfoShape"
---

## Graphs

<a id="graph-134"></a>
### Graph 134

#### Overview

This graph captures Alice's own bare identity claim (just her given name) — her `member` entry, satisfying `ContactInfoShape`, the `podcat:Holidays` template's `pod:memberShape`. Alice is both the claimant and the subject.

#### Graph

```turtle
<!-- databook:id: thanksgiving-alice-member-graph -->
<!-- databook:graph: http://www.example.org/elepod/graphs/graph-134#graph -->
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

<a id="graph-135"></a>
### Graph 135

#### Overview

This graph captures Dave's own bare identity claim (just his given name) — his `member` entry, claimed from his own instance of the app. Dave is the pod's second owner, but that is recorded in the pod's `owner` values, not here. Dave is both the claimant and the subject.

#### Graph

```turtle
<!-- databook:id: thanksgiving-dave-member-graph -->
<!-- databook:graph: http://www.example.org/elepod/graphs/graph-135#graph -->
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

<a id="graph-136"></a>
### Graph 136

#### Overview

This graph captures Paula's own bare identity claim (just her given name) — her `member` entry, claimed from her own instance of the app after Alice shared the pod with her. Paula is both the claimant and the subject.

#### Graph

```turtle
<!-- databook:id: thanksgiving-paula-member-graph -->
<!-- databook:graph: http://www.example.org/elepod/graphs/graph-136#graph -->
@prefix : <http://www.example.org/elepod#> .
@prefix cco: <https://w3id.org/cco-domains/cco/> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix persona: <http://mee.foundation/ontologies/persona#> .

:Paula_Arnold rdf:type owl:NamedIndividual ,
                            persona:Person .

:Paula_Arnold <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → GivenName
    rdf:type cco:ent00000002 ;  # GivenName
    <https://w3id.org/cco-domains/cco/ont00001765> "Paula"  # has text value
] .
```

<a id="graph-137"></a>
### Graph 137

#### Overview

This graph captures Fred's own bare identity claim (just his given name) — his `member` entry, claimed from his own instance of the app after Alice shared the pod with him. Fred is both the claimant and the subject.

#### Graph

```turtle
<!-- databook:id: thanksgiving-fred-member-graph -->
<!-- databook:graph: http://www.example.org/elepod/graphs/graph-137#graph -->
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
