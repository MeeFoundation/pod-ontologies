---
id: http://www.example.org/elepod/pods/pod-68
title: "Priya Shah"
type: pod-databook
version: 1.0.0
created: 2026-12-17
description: >
  Pod DataBook for the "Priya Shah" pod (category tag: podcat:Colleagues; user tag: "Acme"). Alice tags the pod "Acme", since she works with Priya in her job at Acme, which is how her Acme view gathers it. Alice met Priya Shah while Priya was ScooterZone's operations lead on Acme's RocketScooter project, and while their working relationship stayed within that one dealing, Priya's pod sat in Alice's pod space for ScooterZone, tagged podcat:Employees. Priya has since left ScooterZone for Northwind Labs, and she and Alice still work together. Their working relationship now spans more than one organizational setting, so Priya is a colleague: the relationship is Alice's own, and Alice moved the pod to her default space and retagged it podcat:Colleagues, since podcat:Employees cannot sit in a Person-rooted space. Alice keeps no other pod about Priya. Priya has no instance of the app, so it is a single-member pod: its one member entry is about :Self, and Alice's record of Priya is held by a form tool she added by hand, whose topic is :Priya_Shah.
pod:
  categoryTag:
    - "podcat:Colleagues"
  creator: ":Self"
  owner: ":Self"
  userTag:
    - "Acme"
  member:
    id: "http://www.example.org/elepod/graphs/graph-151"
    claimant: ":Self"
    subject: ":Self"
    shape: "pshapes:ContactInfoShape"
  tool:
    - id: "http://www.example.org/elepod/tools/tool-51"
      type: "form"
      formTopic: ":Priya_Shah"
      graph:
        - id: "http://www.example.org/elepod/graphs/graph-152"
          claimant: ":Self"
          shape: "pshapes:ContactInfoShape"
---

## Graphs

<a id="graph-151"></a>
### Graph 151

#### Overview

This graph is the pod's required `member` entry, claimed by and about Alice: her given name, which `ContactInfoShape`, the `podcat:Colleagues` template's member shape, requires, and her social network link to Priya, the record of their working relationship. That relationship began on Acme's RocketScooter project for ScooterZone and continued after Priya moved to Northwind Labs, which is what makes Priya a colleague and puts this pod in Alice's default space. Priya has no instance of the app and is not a member of the pod, so this is the only member entry.

#### Graph

```turtle
<!-- databook:id: priya-member-graph -->
<!-- databook:graph: http://www.example.org/elepod/graphs/graph-151#graph -->
@prefix : <http://www.example.org/elepod#> .
@prefix persona: <http://mee.foundation/ontologies/persona#> .
@prefix mention: <http://mee.foundation/ontologies/mention#> .
@prefix cco: <https://w3id.org/cco-domains/cco/> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .

:Self rdf:type owl:NamedIndividual ,
               persona:Person .

:Priya_Shah rdf:type owl:NamedIndividual ,
                     persona:Person .

:Self <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → GivenName (ContactInfoShape)
        rdf:type cco:ent00000002 ;
        <https://w3id.org/cco-domains/cco/ont00001765> "Alice"
    ] ;

    persona:hasSocialNetwork :Alice_Priya_Network .


:Alice_Priya_Network rdf:type owl:NamedIndividual ,
                              cco:ont00001183 ;  # Social Network
    rdfs:label "Alice Walker's Priya connection"@en ;
    persona:namedMember [  # confirmed → :Priya_Shah
        rdf:type mention:PersonMention ;
        mention:nameAsWritten "Priya Shah" ;
        mention:person :Priya_Shah
    ] ;
    <http://purl.obolibrary.org/obo/BFO_0000115> :Priya_Shah .  # has member part
```

<a id="graph-152"></a>
### Graph 152

#### Overview

This graph captures Alice's record of Priya Shah: her given and family names, her current work email, employer and job title. Her employer is now Northwind Labs, recorded here as a name; her ScooterZone email and title were replaced when she moved, and the pod's `podcat:Colleagues` tag, unlike Sam Rivera's `podcat:Employees` in the ScooterZone space, ties her to no one organization. Priya is not a member of the pod: Alice added this graph in a form tool she added herself, choosing the Contact Info template (`pshapes:ContactInfoShape`), since the `podcat:Colleagues` template declares no tool. Priya is therefore the pod's derived subject. Alice is the claimant.

#### Graph

```turtle
<!-- databook:id: priya-graph -->
<!-- databook:graph: http://www.example.org/elepod/graphs/graph-152#graph -->
@prefix : <http://www.example.org/elepod#> .
@prefix persona: <http://mee.foundation/ontologies/persona#> .
@prefix cco: <https://w3id.org/cco-domains/cco/> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .

:Priya_Shah rdf:type owl:NamedIndividual ,
                     persona:Person ;
    rdfs:label "Priya Shah"@en ;

    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → GivenName
        rdf:type cco:ent00000002 ;
        <https://w3id.org/cco-domains/cco/ont00001765> "Priya"
    ] ;

    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → FamilyName
        rdf:type cco:ent00000004 ;
        <https://w3id.org/cco-domains/cco/ont00001765> "Shah"
    ] ;

    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → EmailAddress (work)
        rdf:type cco:ent00000024 ;
        <https://w3id.org/cco-domains/cco/ont00001765> "priya.shah@northwindlabs.com" ;
        persona:contactContext "work"
    ] ;

    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → OrganizationName
        rdf:type cco:ent00000047 ;
        <https://w3id.org/cco-domains/cco/ont00001765> "Northwind Labs"
    ] ;

    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → JobTitle
        rdf:type persona:JobTitle ;
        <https://w3id.org/cco-domains/cco/ont00001765> "Director of Fleet Operations"
    ] .
```
