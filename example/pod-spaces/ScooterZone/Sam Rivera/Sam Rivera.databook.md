---
id: http://www.example.org/elepod/pods/pod-62
title: "Sam Rivera"
type: pod-databook
version: 1.0.0
created: 2026-12-14
description: >
  Pod DataBook for the "Sam Rivera" pod (category tag: podcat:Employees; user tag: "ScooterZone"). Alice tags the pod "ScooterZone", for the firm Sam works for, which is how her ScooterZone view gathers it. Sam works for ScooterZone, Inc., one of Acme's customers, and Alice works with Sam on Acme's business. Having met Sam and had an exchange with them, Alice keeps a pod about Sam. Like every pod about Acme's dealings with ScooterZone other than its relationship pod, it sits in Alice's pod space for ScooterZone, whose subject is :ScooterZone, tagged podcat:Employees: Sam is one of ScooterZone's employees, not Acme's. The ScooterZone pod, tagged podcat:Customers, stays in Alice's Acme space and links to this space. This is Sam's one pod, and Sam has no Colleagues pod in Alice's default space. Sam has no instance of the app, so it is a single-member pod: its one member entry is about :Self, and Alice's record of Sam is held by a form tool she added by hand, whose topic is :Sam_Rivera.
pod:
  categoryTag:
    - "podcat:Employees"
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
    id: "http://www.example.org/elepod/graphs/graph-123"
    claimant: ":Self"
    subject: ":Self"
    shape: "pshapes:ContactInfoShape"
  tool:
    - id: "http://www.example.org/elepod/tools/tool-46"
      type: "form"
      formTopic: ":Sam_Rivera"
      graph:
        - id: "http://www.example.org/elepod/graphs/graph-124"
          claimant: ":Self"
          shape: "pshapes:ContactInfoShape"
---

## Graphs

<a id="graph-123"></a>
### Graph 123

#### Overview

This graph is the pod's required `member` entry, claimed by and about Alice: her given name, which `ContactInfoShape`, the `podcat:Employees` template's member shape, requires, and her social network link to Sam, the record of her working relationship with someone at one of Acme's customers. Because this pod in her ScooterZone space holds that relationship, she keeps no Colleagues pod for Sam in her default space. Sam has no instance of the app and is not a member of the pod, so this is the only member entry.

#### Graph

```turtle
<!-- databook:id: sam-member-graph -->
<!-- databook:graph: http://www.example.org/elepod/graphs/graph-123#graph -->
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

    persona:hasSocialNetwork :Alice_Sam_Network .


:Alice_Sam_Network rdf:type owl:NamedIndividual ,
                            cco:ont00001183 ;  # Social Network
    rdfs:label "Alice Walker's Sam connection"@en ;
    persona:namedMember [  # confirmed → :Sam_Rivera
        rdf:type mention:PersonMention ;
        mention:nameAsWritten "Sam Rivera" ;
        mention:person :Sam_Rivera
    ] ;
    <http://purl.obolibrary.org/obo/BFO_0000115> :Sam_Rivera .  # has member part
```

<a id="graph-124"></a>
### Graph 124

#### Overview

This graph captures Alice's record of Sam Rivera, who works for ScooterZone, Inc., one of Acme's customers: Sam's given and family names, work email, employer and job title. Sam's employer is recorded here as a name, and the pod's placement in Alice's pod space for ScooterZone says the same: its `podcat:Employees` tag reads as ScooterZone's employees. Sam is not a member of the pod: Alice added this graph in a form tool she added herself, choosing the Contact Info template (`pshapes:ContactInfoShape`), since the `podcat:Employees` template declares no tool. Sam is therefore the pod's derived subject. Alice is the claimant.

#### Graph

```turtle
<!-- databook:id: sam-graph -->
<!-- databook:graph: http://www.example.org/elepod/graphs/graph-124#graph -->
@prefix : <http://www.example.org/elepod#> .
@prefix persona: <http://mee.foundation/ontologies/persona#> .
@prefix mention: <http://mee.foundation/ontologies/mention#> .
@prefix cco: <https://w3id.org/cco-domains/cco/> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .

:Sam_Rivera rdf:type owl:NamedIndividual ,
                     persona:Person ;
    rdfs:label "Sam Rivera"@en ;

    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → GivenName
        rdf:type cco:ent00000002 ;
        <https://w3id.org/cco-domains/cco/ont00001765> "Sam"
    ] ;

    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → FamilyName
        rdf:type cco:ent00000004 ;
        <https://w3id.org/cco-domains/cco/ont00001765> "Rivera"
    ] ;

    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → EmailAddress (work)
        rdf:type cco:ent00000024 ;
        <https://w3id.org/cco-domains/cco/ont00001765> "sam.rivera@scooterzone.example" ;
        persona:contactContext "work"
    ] ;

    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → OrganizationName
        rdf:type cco:ent00000047 ;
        <https://w3id.org/cco-domains/cco/ont00001765> "ScooterZone, Inc."
    ] ;

    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → JobTitle
        rdf:type persona:JobTitle ;
        <https://w3id.org/cco-domains/cco/ont00001765> "Procurement Manager"
    ] .
```
