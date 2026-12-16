---
id: http://www.example.org/elepod/pods/pod-60
title: "Raj Patel"
type: pod-databook
version: 1.0.0
created: 2026-12-14
description: >
  Pod DataBook for the "Raj Patel" pod (category tag: podcat:Employees; user tag: "Acme"). Raj is one of Alice's coworkers at Acme. Alice keeps a pod space for Acme, so Raj's pod sits there, tagged podcat:Employees, beside her own Alice Walker pod, and it is Raj's one pod: Alice works with him and has met him, but he has no Colleagues pod in her default space, since Colleagues holds only the work people none of her organization spaces holds. Raj has no instance of the app, so it is a single-member pod: its one member entry is about :Self, and Alice's record of Raj is held by a form tool she added by hand, whose topic is :Raj_Patel.
pod:
  categoryTag:
    - "podcat:Employees"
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
    id: "http://www.example.org/elepod/graphs/graph-119"
    claimant: ":Self"
    subject: ":Self"
    shape: "pshapes:ContactInfoShape"
  tool:
    - id: "http://www.example.org/elepod/tools/tool-44"
      type: "form"
      formTopic: ":Raj_Patel"
      graph:
        - id: "http://www.example.org/elepod/graphs/graph-120"
          claimant: ":Self"
          shape: "pshapes:ContactInfoShape"
---

## Graphs

<a id="graph-119"></a>
### Graph 119

#### Overview

This graph is the pod's required `member` entry, claimed by and about Alice: her given name, which `ContactInfoShape`, the `podcat:Employees` template's member shape, requires, and her social network link to Raj, the record of her working relationship with him. Because this pod in her Acme space holds that relationship, she keeps no Colleagues pod for Raj in her default space. Raj has no instance of the app and is not a member of the pod, so this is the only member entry.

#### Graph

```turtle
<!-- databook:id: raj-member-graph -->
<!-- databook:graph: http://www.example.org/elepod/graphs/graph-119#graph -->
@prefix : <http://www.example.org/elepod#> .
@prefix persona: <http://mee.foundation/ontologies/persona#> .
@prefix mention: <http://mee.foundation/ontologies/mention#> .
@prefix cco: <https://w3id.org/cco-domains/cco/> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .

:Self rdf:type owl:NamedIndividual ,
               persona:Person .

:Raj_Patel rdf:type owl:NamedIndividual ,
                    persona:Person .

:Self <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → GivenName (ContactInfoShape)
        rdf:type cco:ent00000002 ;
        <https://w3id.org/cco-domains/cco/ont00001765> "Alice"
    ] ;

    persona:hasSocialNetwork :Alice_Raj_Network .


:Alice_Raj_Network rdf:type owl:NamedIndividual ,
                            cco:ont00001183 ;  # Social Network
    rdfs:label "Alice Walker's Raj connection"@en ;
    persona:namedMember [  # confirmed → :Raj_Patel
        rdf:type mention:PersonMention ;
        mention:nameAsWritten "Raj Patel" ;
        mention:person :Raj_Patel
    ] ;
    <http://purl.obolibrary.org/obo/BFO_0000115> :Raj_Patel .  # has member part
```

<a id="graph-120"></a>
### Graph 120

#### Overview

This graph captures Alice's record of Raj Patel, one of her coworkers at Acme: his given and family names, work email, employer, department and job title. Raj is not a member of the pod: Alice added this graph in a form tool she added herself, choosing the Contact Info template (`pshapes:ContactInfoShape`), since the `podcat:Employees` template declares no tool. Raj is therefore the pod's derived subject. Alice is the claimant.

#### Graph

```turtle
<!-- databook:id: raj-graph -->
<!-- databook:graph: http://www.example.org/elepod/graphs/graph-120#graph -->
@prefix : <http://www.example.org/elepod#> .
@prefix persona: <http://mee.foundation/ontologies/persona#> .
@prefix mention: <http://mee.foundation/ontologies/mention#> .
@prefix cco: <https://w3id.org/cco-domains/cco/> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .

:Raj_Patel rdf:type owl:NamedIndividual ,
                    persona:Person ;
    rdfs:label "Raj Patel"@en ;

    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → GivenName
        rdf:type cco:ent00000002 ;
        <https://w3id.org/cco-domains/cco/ont00001765> "Raj"
    ] ;

    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → FamilyName
        rdf:type cco:ent00000004 ;
        <https://w3id.org/cco-domains/cco/ont00001765> "Patel"
    ] ;

    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → EmailAddress (work)
        rdf:type cco:ent00000024 ;
        <https://w3id.org/cco-domains/cco/ont00001765> "raj@acme.com" ;
        persona:contactContext "work"
    ] ;

    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → OrganizationName
        rdf:type cco:ent00000047 ;
        <https://w3id.org/cco-domains/cco/ont00001765> "Acme"
    ] ;

    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → OrganizationUnit (department)
        rdf:type persona:OrganizationUnit ;
        <https://w3id.org/cco-domains/cco/ont00001765> "Engineering"
    ] ;

    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → JobTitle
        rdf:type persona:JobTitle ;
        <https://w3id.org/cco-domains/cco/ont00001765> "Engineering Manager"
    ] .
```
