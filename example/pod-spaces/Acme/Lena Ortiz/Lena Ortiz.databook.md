---
id: http://www.example.org/elepod/pods/pod-61
title: "Lena Ortiz"
type: pod-databook
version: 1.0.0
created: 2026-12-14
description: >
  Pod DataBook for the "Lena Ortiz" pod (category tag: podcat:Contacts; user tag: "Acme"). Lena is a lead Acme met at a trade show, where Alice talked with her at Acme's booth; she works for Northwind Labs, a firm Acme keeps no pod for, so she has a pod of her own. It sits in Alice's pod space for Acme, tagged podcat:Contacts under Sales & Marketing, and it remains Lena's one pod now that Alice has met her: she has no Colleagues pod in Alice's default space. Lena has no instance of the app, so it is a single-member pod: its one member entry is about :Self, and Alice's record of Lena is held by a form tool she added by hand, whose topic is :Lena_Ortiz.
pod:
  categoryTag:
    - "podcat:Contacts"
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
    id: "http://www.example.org/elepod/graphs/graph-121"
    claimant: ":Self"
    subject: ":Self"
    shape: "pshapes:ContactInfoShape"
  tool:
    - id: "http://www.example.org/elepod/tools/tool-45"
      type: "form"
      formTopic: ":Lena_Ortiz"
      graph:
        - id: "http://www.example.org/elepod/graphs/graph-122"
          claimant: ":Self"
          shape: "pshapes:ContactInfoShape"
---

## Graphs

<a id="graph-121"></a>
### Graph 121

#### Overview

This graph is the pod's required `member` entry, claimed by and about Alice: her given name, which `ContactInfoShape`, the `podcat:Contacts` template's member shape, requires, and her social network link to Lena, whom she met at Acme's trade-show booth. Having met Lena does not move her: this pod in Alice's Acme space stays her one pod, and Alice keeps no Colleagues pod for her. Lena has no instance of the app and is not a member of the pod, so this is the only member entry.

#### Graph

```turtle
<!-- databook:id: lena-member-graph -->
<!-- databook:graph: http://www.example.org/elepod/graphs/graph-121#graph -->
@prefix : <http://www.example.org/elepod#> .
@prefix persona: <http://mee.foundation/ontologies/persona#> .
@prefix mention: <http://mee.foundation/ontologies/mention#> .
@prefix cco: <https://w3id.org/cco-domains/cco/> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .

:Self rdf:type owl:NamedIndividual ,
               persona:Person .

:Lena_Ortiz rdf:type owl:NamedIndividual ,
                     persona:Person .

:Self <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → GivenName (ContactInfoShape)
        rdf:type cco:ent00000002 ;
        <https://w3id.org/cco-domains/cco/ont00001765> "Alice"
    ] ;

    persona:hasSocialNetwork :Alice_Lena_Network .


:Alice_Lena_Network rdf:type owl:NamedIndividual ,
                             cco:ont00001183 ;  # Social Network
    rdfs:label "Alice Walker's Lena connection"@en ;
    persona:namedMember [  # confirmed → :Lena_Ortiz
        rdf:type mention:PersonMention ;
        mention:nameAsWritten "Lena Ortiz" ;
        mention:person :Lena_Ortiz
    ] ;
    <http://purl.obolibrary.org/obo/BFO_0000115> :Lena_Ortiz .  # has member part
```

<a id="graph-122"></a>
### Graph 122

#### Overview

This graph captures Alice's record of Lena Ortiz, a lead Acme met at a trade show: her given and family names, work email, employer (Northwind Labs) and job title. Acme keeps no pod for Northwind Labs, which is why Lena has a pod of her own rather than being named in her firm's pod. Lena is not a member of the pod: Alice added this graph in a form tool she added herself, choosing the Contact Info template (`pshapes:ContactInfoShape`), since the `podcat:Contacts` template declares no tool. Lena is therefore the pod's derived subject. Alice is the claimant.

#### Graph

```turtle
<!-- databook:id: lena-graph -->
<!-- databook:graph: http://www.example.org/elepod/graphs/graph-122#graph -->
@prefix : <http://www.example.org/elepod#> .
@prefix persona: <http://mee.foundation/ontologies/persona#> .
@prefix mention: <http://mee.foundation/ontologies/mention#> .
@prefix cco: <https://w3id.org/cco-domains/cco/> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .

:Lena_Ortiz rdf:type owl:NamedIndividual ,
                     persona:Person ;
    rdfs:label "Lena Ortiz"@en ;

    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → GivenName
        rdf:type cco:ent00000002 ;
        <https://w3id.org/cco-domains/cco/ont00001765> "Lena"
    ] ;

    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → FamilyName
        rdf:type cco:ent00000004 ;
        <https://w3id.org/cco-domains/cco/ont00001765> "Ortiz"
    ] ;

    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → EmailAddress (work)
        rdf:type cco:ent00000024 ;
        <https://w3id.org/cco-domains/cco/ont00001765> "lena.ortiz@northwindlabs.com" ;
        persona:contactContext "work"
    ] ;

    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → OrganizationName
        rdf:type cco:ent00000047 ;
        <https://w3id.org/cco-domains/cco/ont00001765> "Northwind Labs"
    ] ;

    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → JobTitle
        rdf:type persona:JobTitle ;
        <https://w3id.org/cco-domains/cco/ont00001765> "Head of Operations"
    ] .
```
