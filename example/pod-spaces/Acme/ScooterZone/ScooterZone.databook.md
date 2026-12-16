---
id: http://www.example.org/elepod/pods/pod-63
title: "ScooterZone"
type: pod-databook
version: 1.0.0
created: 2026-12-14
description: >
  Pod DataBook for the "ScooterZone" pod (category tag: podcat:Customers; user tag: "Acme"). ScooterZone, Inc. is one of Acme's customers, so the pod sits in Alice's pod space for Acme, where "Acme's Customers" reads true, and it is the pod a Customers search in that space finds. This is ScooterZone's one pod in the Acme space, its relationship pod; every other pod about Acme's dealings with ScooterZone goes in Alice's pod space for ScooterZone, whose subject is :ScooterZone. She keeps two there: Sam Rivera's pod, tagged podcat:Employees, and RocketScooter, Acme's project for ScooterZone, tagged podcat:Projects(org). This pod stays in the Acme space, where the app shows a link to the ScooterZone space beside it. It is a one-member pod with one member entry about :Self, plus one form tool about :ScooterZone itself, the customer's own o:Organization profile, which Alice added with the Organization form (oshapes:OrganizationShape).
pod:
  categoryTag:
    - "podcat:Customers"
  space:
    id: "http://www.example.org/elepod/spaces/space-3"
    name: "Acme"
    root: "podcat:Organization"
    subject: ":Acme"
  creator: ":Self"
  owner: ":Self"
  userTag:
    - "Acme"
  member:
    id: "http://www.example.org/elepod/graphs/graph-125"
    claimant: ":Self"
    subject: ":Self"
    shape: "pshapes:ContactInfoShape"
  tool:
    - id: "http://www.example.org/elepod/tools/tool-47"
      type: "form"
      formTopic: ":ScooterZone"
      graph:
        - id: "http://www.example.org/elepod/graphs/graph-126"
          claimant: ":Self"
          shape: "oshapes:OrganizationShape"
---

## Graphs

<a id="graph-125"></a>
### Graph 125

#### Overview

This graph is the pod's one required `member` entry, claimed by and about Alice. It carries her given name, satisfying the `ContactInfoShape` that `ctpl:CustomersTemplatePod` sets as `pod:memberShape`. The pod's own subject, Acme's customer ScooterZone, Inc., is carried by its tool graph (graph 126) rather than by this member stub.

#### Graph

```turtle
<!-- databook:id: alice-scooters-member-graph -->
<!-- databook:graph: http://www.example.org/elepod/graphs/graph-125#graph -->
@prefix : <http://www.example.org/elepod#> .
@prefix cco: <https://w3id.org/cco-domains/cco/> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix persona: <http://mee.foundation/ontologies/persona#> .

:Self rdf:type owl:NamedIndividual ,
               persona:Person .

:Self <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → GivenName
        rdf:type cco:ent00000002 ;
        <https://w3id.org/cco-domains/cco/ont00001765> "Alice"
    ] .
```

<a id="graph-126"></a>
### Graph 126

#### Overview

This graph captures ScooterZone, Inc., one of Acme's customers, as an `o:Organization` in its own right: the pod's tool graph, and what its derived subject resolves to (see integrity.md's YAML-4). Because that subject, `:ScooterZone`, is also the subject of Alice's pod space for ScooterZone, the app shows an "Open space: ScooterZone" link beside this pod. Alice self-enters the record, since ScooterZone is not a PDN-interoperable node, so she is the claimant even though the graph is about ScooterZone.

#### Graph

```turtle
<!-- databook:id: alice-scooters-org-profile-graph -->
<!-- databook:graph: http://www.example.org/elepod/graphs/graph-126#graph -->
@prefix : <http://www.example.org/elepod#> .
@prefix o: <http://mee.foundation/ontologies/organization#> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:ScooterZone rdf:type owl:NamedIndividual ,
                   o:Organization ;
    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → OrganizationName
        rdf:type <https://w3id.org/cco-domains/cco/ent00000047> ;
        <https://w3id.org/cco-domains/cco/ont00001765> "ScooterZone, Inc."
    ] ;

    o:numMembers 350 ;
    o:hasWebsite "https://scooterzone.example"^^xsd:anyURI .
```
