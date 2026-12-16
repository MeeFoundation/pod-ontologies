---
id: http://www.example.org/elepod/pods/pod-59
title: "Pebbles Flintstone"
type: pod-databook
version: 1.0.0
created: 2026-12-09
description: >
  Pod DataBook for the "Pebbles Flintstone" pod (category tag: podcat:FriendsOthers). Pebbles is the daughter of Alice's friend Fred Flintstone, and Alice has a relationship of her own with her. Pebbles is Fred's family, not Alice's, so the pod is tagged Friends & Others rather than from Family, and it sits in Alice's default pod space beside the Fred Flintstone pod. That Pebbles is Fred's daughter is recorded in the pod's content (graph 117), not by its tag or placement. Alice has not shared the pod with Pebbles, so it is a single-member pod: its one member entry is about :Self, and Alice's record of Pebbles is held by a form tool she added by hand, whose topic is :Pebbles_Flintstone.
pod:
  categoryTag:
    - "podcat:FriendsOthers"
  creator: ":Self"
  owner: ":Self"
  member:
    id: "http://www.example.org/elepod/graphs/graph-116"
    claimant: ":Self"
    subject: ":Self"
    shape: "pshapes:ContactInfoShape"
  tool:
    - id: "http://www.example.org/elepod/tools/tool-42"
      type: "form"
      formTopic: ":Pebbles_Flintstone"
      graph:
        - id: "http://www.example.org/elepod/graphs/graph-117"
          claimant: ":Self"
          shape: "pshapes:ContactInfoShape"
---

## Graphs

<a id="graph-116"></a>
### Graph 116

#### Overview

This graph is the pod's required `member` entry, claimed by and about Alice: her given name, which `ContactInfoShape`, the `podcat:FriendsOthers` template's member shape, requires, and her social network link to Pebbles, the record of Alice's own relationship with her. Alice has not shared the pod with Pebbles, who is not a member of it, so this is the only member entry.

#### Graph

```turtle
<!-- databook:id: pebbles-member-graph -->
<!-- databook:graph: http://www.example.org/elepod/graphs/graph-116#graph -->
@prefix : <http://www.example.org/elepod#> .
@prefix persona: <http://mee.foundation/ontologies/persona#> .
@prefix mention: <http://mee.foundation/ontologies/mention#> .
@prefix cco: <https://w3id.org/cco-domains/cco/> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .

:Self rdf:type owl:NamedIndividual ,
               persona:Person .

:Pebbles_Flintstone rdf:type owl:NamedIndividual ,
                             persona:Person .

:Self <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → GivenName (ContactInfoShape)
        rdf:type cco:ent00000002 ;
        <https://w3id.org/cco-domains/cco/ont00001765> "Alice"
    ] ;

    persona:hasSocialNetwork :Alice_Pebbles_Network .


:Alice_Pebbles_Network rdf:type owl:NamedIndividual ,
                                cco:ont00001183 ;  # Social Network
    rdfs:label "Alice Walker's Pebbles connection"@en ;
    persona:namedMember [  # confirmed → :Pebbles_Flintstone
        rdf:type mention:PersonMention ;
        mention:nameAsWritten "Pebbles Flintstone" ;
        mention:person :Pebbles_Flintstone
    ] ;
    <http://purl.obolibrary.org/obo/BFO_0000115> :Pebbles_Flintstone .  # has member part
```

<a id="graph-117"></a>
### Graph 117

#### Overview

This graph captures Alice's record of Pebbles Flintstone, the daughter of her friend Fred. Pebbles is not a member of the pod: Alice added this graph in a form tool she added herself, choosing the Contact Info template (`pshapes:ContactInfoShape`), since the `podcat:FriendsOthers` template declares no tool. Pebbles is therefore the pod's derived subject. Beside her given and family names, the graph records that she is Fred's daughter (CCO *is daughter of*, `cco:ont00001858`), naming `:Fred_Flintstone`, the subject of the Fred Flintstone pod's member graph 31. That one triple is the whole of how Alice knows Pebbles through Fred: the pod's tag says only that Pebbles is one of Alice's Friends & Others, and the pod sits beside Fred's rather than beneath it. Alice is the claimant.

#### Graph

```turtle
<!-- databook:id: pebbles-graph -->
<!-- databook:graph: http://www.example.org/elepod/graphs/graph-117#graph -->
@prefix : <http://www.example.org/elepod#> .
@prefix persona: <http://mee.foundation/ontologies/persona#> .
@prefix mention: <http://mee.foundation/ontologies/mention#> .
@prefix cco: <https://w3id.org/cco-domains/cco/> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .

:Fred_Flintstone rdf:type owl:NamedIndividual ,
                          persona:Person .

:Pebbles_Flintstone rdf:type owl:NamedIndividual ,
                             persona:Person ;
    rdfs:label "Pebbles Flintstone"@en ;

    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → GivenName (ContactInfoShape)
        rdf:type cco:ent00000002 ;
        <https://w3id.org/cco-domains/cco/ont00001765> "Pebbles"
    ] ;

    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → FamilyName
        rdf:type cco:ent00000004 ;
        <https://w3id.org/cco-domains/cco/ont00001765> "Flintstone"
    ] ;

    persona:hasRelative [  # relative, confirmed → :Fred_Flintstone
        rdf:type persona:RelativeMention ;
        persona:kinship cco:ont00001858 ;  # is daughter of
        mention:nameAsWritten "Fred Flintstone" ;
        mention:person :Fred_Flintstone
    ] ;

    cco:ont00001858 :Fred_Flintstone .  # is daughter of, written by the app from the confirmed relative
```
