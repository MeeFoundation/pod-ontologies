---
id: http://www.example.org/tpod/pods/pod-19
title: "Paula Arnold"
type: pod-databook
version: 1.9.0
created: 2026-07-10
description: >
  Pod DataBook for the "Paula Arnold" pod (category tag: podcat:ImmediateFamily; user tag: "Acme"). Paula is Alice's mother and also her Acme colleague. The pod sits in Alice's default pod space, so its tags must fall under podcat:Person, and the Acme connection is carried by the user tag and by graph 06 rather than by a podcat:Employees tag. Alice also keeps a separate pod space for Paula, which holds pods about Paula's own life. Alice has not shared the pod with Paula, so it is a single-member pod: its one member entry is about :Self, and Alice's record of Paula is held by a form tool she added by hand, whose topic is :Paula_Arnold.
tpod:
  categoryTag:
    - "podcat:ImmediateFamily"
  creator: ":Self"
  owner: ":Self"
  userTag:
    - "Acme"
  member:
    id: "http://www.example.org/tpod/graphs/graph-20"
    claimant: ":Self"
    subject: ":Self"
    shape: "pshapes:ContactInfoShape"
  tool:
    - id: "http://www.example.org/tpod/tools/tool-36"
      type: "form"
      formTopic: ":Paula_Arnold"
      graph:
        - id: "http://www.example.org/tpod/graphs/graph-06"
          claimant: ":Self"
          shape: "pshapes:ContactInfoShape"
---

## Graphs

<a id="graph-06"></a>
### Graph 06

#### Overview

This graph captures Alice's record of Paula Arnold, her Acme colleague and her mother. Alice has not shared the pod with Paula, so Paula is not one of its members: Alice added this graph in a form tool she added herself, choosing the Contact Info template (`pshapes:ContactInfoShape`), since neither of this pod's category tags has a template that declares a tool. Paula is therefore the pod's derived subject rather than a member. The graph satisfies `ContactInfoShape`'s required GivenName alongside her existing `rdfs:label`, and its OrganizationName "Acme" is what a search for the people Alice works with at Acme finds. Alice is the claimant.

#### Graph

```turtle
<!-- databook:id: paula-acme-graph -->
<!-- databook:graph: http://www.example.org/tpod/graphs/graph-06#graph -->
@prefix : <http://www.example.org/tpod#> .
@prefix persona: <http://mee.foundation/ontologies/persona#> .
@prefix mention: <http://mee.foundation/ontologies/mention#> .
@prefix cco: <https://w3id.org/cco-domains/cco/> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .

:Self rdf:type owl:NamedIndividual ,
               persona:Person .

:Paula_Arnold rdf:type owl:NamedIndividual ,
               persona:Person ;
    rdfs:label "Paula Arnold"@en ;

    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → GivenName (ContactInfoShape)
        rdf:type cco:ent00000002 ;
        <https://w3id.org/cco-domains/cco/ont00001765> "Paula"
    ] ,
    [  # designated by → OrganizationName (ContactInfoShape)
        rdf:type cco:ent00000047 ;
        <https://w3id.org/cco-domains/cco/ont00001765> "Acme"
    ] ;

    persona:hasRelative [  # relative, confirmed → :Self
        rdf:type persona:RelativeMention ;
        persona:kinship cco:ont00001786 ;  # is mother of
        mention:nameAsWritten "Alice Walker" ;
        mention:person :Self
    ] ;

    cco:ont00001786 :Self .  # is mother of, written by the app from the confirmed relative
```

<a id="graph-20"></a>
### Graph 20

#### Overview

This graph captures Alice Walker's employee identity at Acme. It records her work email address (alice@acme.com) and her Acme social network, which includes colleague Paula Arnold. Alice is the claimant.

#### Graph

```turtle
<!-- databook:id: alice-acme-graph -->
<!-- databook:graph: http://www.example.org/tpod/graphs/graph-20#graph -->
@prefix : <http://www.example.org/tpod#> .
@prefix persona: <http://mee.foundation/ontologies/persona#> .
@prefix mention: <http://mee.foundation/ontologies/mention#> .
@prefix cco: <https://w3id.org/cco-domains/cco/> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .

:Self rdf:type owl:NamedIndividual ,
               persona:Person .

:Paula_Arnold rdf:type owl:NamedIndividual ,
               persona:Person .

:Self rdfs:comment "Alice Walker's persona for her employment at Acme."@en ;

    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → GivenName (ContactInfoShape)
        rdf:type cco:ent00000002 ;
        <https://w3id.org/cco-domains/cco/ont00001765> "Alice"
    ] ;

    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → AlternateName
        rdf:type cco:ent00000006 ;  # AlternateName
        <https://w3id.org/cco-domains/cco/ont00001765> "Alice Walker"
    ] ;

    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → Email
        rdf:type cco:ent00000024 ;  # Email
        <https://w3id.org/cco-domains/cco/ont00001765> "alice@acme.com"  # has text value
    ] ;

    persona:hasSocialNetwork :Alice_Acme_Network .


:Alice_Acme_Network rdf:type owl:NamedIndividual ,
                             cco:ont00001183 ;  # Social Network
    rdfs:label "Alice Walker's Acme connections"@en ;
    persona:namedMember [  # confirmed → :Paula_Arnold
        rdf:type mention:PersonMention ;
        mention:nameAsWritten "Paula Arnold" ;
        mention:person :Paula_Arnold
    ] ;
    <http://purl.obolibrary.org/obo/BFO_0000115> :Paula_Arnold .  # has member part
```
