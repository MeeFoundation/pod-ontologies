---
id: http://www.example.org/tpod/pods/pod-11
title: "Things"
type: pod-databook
version: 1.4.0
created: 2026-07-10
description: >
  Pod DataBook for the "Things" pod (category tag: podcat:Things). It is a one-member pod with one
  member entry about :Self and one tool graph about :Self, the Possessions form podcat:Things
  declares, carrying Alice's wallet, her cards, and the places she keeps them.
tpod:
  categoryTag:
    - "podcat:Things"
  creator: ":Self"
  owner: ":Self"
  member:
    id: "http://www.example.org/tpod/graphs/graph-118"
    claimant: ":Self"
    subject: ":Self"
    shape: "pshapes:ContactInfoShape"
  tool:
    - id: "http://www.example.org/tpod/tools/tool-43"
      type: "form"
      formTopic: ":Self"
      graph:
        - id: "http://www.example.org/tpod/graphs/graph-22"
          claimant: ":Self"
          shape: "pshapes:PossessionsShape"
---

## Graphs

<a id="graph-118"></a>
### Graph 118

#### Overview

This graph is the pod's one required `member` entry — a pod with a single `member` entry always has `:Self` as that member (see YAML-6). Alice is both the claimant and the subject. It carries her given name, satisfying the `ContactInfoShape` `ctpl:ThingsTemplatePod` sets as `pod:memberShape`; her possessions are the pod's tool content, in graph 22.

#### Graph

```turtle
<!-- databook:id: alice-things-member-graph -->
<!-- databook:graph: http://www.example.org/tpod/graphs/graph-118#graph -->
@prefix : <http://www.example.org/tpod#> .
@prefix cco: <https://w3id.org/cco-domains/cco/> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix persona: <http://mee.foundation/ontologies/persona#> .

:Self rdf:type owl:NamedIndividual ,
               persona:Person .

:Self <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → GivenName (ContactInfoShape)
        rdf:type cco:ent00000002 ;
        <https://w3id.org/cco-domains/cco/ont00001765> "Alice"
    ] .
```

<a id="graph-22"></a>
### Graph 22

#### Overview

This graph is the pod's tool graph, the Possessions form `podcat:Things` declares (`pshapes:PossessionsShape`), and captures Alice Walker's day-to-day physical possessions. Her wallet holds three of her four cards — her driver's license, payment card and health insurance card — each recorded as located in (`BFO_0000171`) the wallet, since a card kept in a wallet is not part of it. Her Social Security card she moved out of the wallet, into a filing cabinet in her bedroom: `:Alice_SSNCard` is located in `:Alice_Bedroom_FilingCabinet`, a CCO Container, which is located in `:Alice_Bedroom`, a BFO Site, which is located in `:Alice_Home`. The cabinet and the bedroom were created by the move itself, through the card's Kept in field and `pshapes:PlaceShape`, so their names and enclosing places are asserted here, in the graph that created them; `:Alice_Home`'s own facts live in the Marriage License pod's graph 115, and this graph re-asserts only its bare type; the driver's license card is the same `:Alice_DriversLicense_Card` that the Drivers License pod's graph 79 records as a carrier of her license, so this graph says where the card is kept and graph 79 says what it carries. Alice is the claimant.

#### Graph

```turtle
<!-- databook:id: alice-possessions-graph -->
<!-- databook:graph: http://www.example.org/tpod/graphs/graph-22#graph -->
@prefix : <http://www.example.org/tpod#> .
@prefix persona: <http://mee.foundation/ontologies/persona#> .
@prefix cco: <https://w3id.org/cco-domains/cco/> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .

:Self rdf:type owl:NamedIndividual ,
               persona:Person .

:Self persona:hasWallet :Alice_Wallet ;
    persona:hasPhysicalCard :Alice_HealthInsuranceCard ;   # in wallet
    persona:hasPhysicalCard :Alice_SSNCard ;               # in the bedroom filing cabinet
    persona:hasPhysicalCard :Alice_DriversLicense_Card ;   # in wallet
    persona:hasPhysicalCard :Alice_PaymentCard .           # in wallet


:Alice_Wallet rdf:type owl:NamedIndividual ,
                        persona:Wallet ;
    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → Designative Name
        rdf:type <https://w3id.org/cco-domains/cco/ont00000003> ;
        <https://w3id.org/cco-domains/cco/ont00001765> "Wallet"
    ] .


:Alice_DriversLicense_Card rdf:type owl:NamedIndividual ,
                                    persona:PhysicalDriversLicense ;
    rdfs:label "Alice Walker's Driver's License"@en ;
    rdfs:comment "Alice Walker's physical California driver's license card."@en ;
    <http://purl.obolibrary.org/obo/BFO_0000171> :Alice_Wallet .            # located in → in wallet


:Alice_PaymentCard rdf:type owl:NamedIndividual ,
                            persona:PhysicalPaymentCard ;
    rdfs:label "Alice Walker's Payment Card"@en ;
    rdfs:comment "Alice Walker's physical debit card."@en ;
    <http://purl.obolibrary.org/obo/BFO_0000171> :Alice_Wallet .            # located in → in wallet


:Alice_HealthInsuranceCard rdf:type owl:NamedIndividual ,
                                    persona:PhysicalHealthInsuranceCard ;
    rdfs:label "Alice Walker's Health Insurance Card"@en ;
    rdfs:comment "Alice Walker's physical health insurance membership card."@en ;
    <http://purl.obolibrary.org/obo/BFO_0000171> :Alice_Wallet .            # located in → in wallet


:Alice_SSNCard rdf:type owl:NamedIndividual ,
                        persona:PhysicalSocialSecurityCard ;
    rdfs:label "Alice Walker's Social Security Card"@en ;
    rdfs:comment "Alice Walker's Social Security card."@en ;
    <http://purl.obolibrary.org/obo/BFO_0000171> :Alice_Bedroom_FilingCabinet .  # located in → the filing cabinet


:Alice_Bedroom_FilingCabinet rdf:type owl:NamedIndividual ,
                                      cco:ont00000020 ;  # Container
    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → Designative Name
        rdf:type <https://w3id.org/cco-domains/cco/ont00000003> ;
        <https://w3id.org/cco-domains/cco/ont00001765> "Filing cabinet"
    ] ;
    <http://purl.obolibrary.org/obo/BFO_0000171> :Alice_Bedroom .  # located in → the bedroom


:Alice_Bedroom rdf:type owl:NamedIndividual ,
                        <http://purl.obolibrary.org/obo/BFO_0000029> ;  # Site
    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → Designative Name
        rdf:type <https://w3id.org/cco-domains/cco/ont00000003> ;
        <https://w3id.org/cco-domains/cco/ont00001765> "Bedroom"
    ] ;
    <http://purl.obolibrary.org/obo/BFO_0000171> :Alice_Home .  # located in → the house


:Alice_Home rdf:type owl:NamedIndividual ,
                     cco:ont00000410 .  # Residential Facility
```
