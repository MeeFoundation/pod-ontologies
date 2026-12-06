---
id: http://www.example.org/tpod/pods/pod-11
title: "Things"
type: pod-databook
version: 1.2.0
created: 2026-07-10
description: >
  Pod DataBook for the "Things" pod (category tag: podcat:Things). It is a one-member pod with one member entry about :Self.
tpod:
  categoryTag:
    - "podcat:Things"
  creator: ":Self"
  owner: ":Self"
  member:
    id: "http://www.example.org/tpod/graphs/graph-22"
    claimant: ":Self"
    subject: ":Self"
    shape: "pshapes:ContactInfoShape"
---

## Graphs

<a id="graph-22"></a>
### Graph 22

#### Overview

This graph captures Alice Walker's day-to-day physical possessions. Her wallet holds all four of her cards — her driver's license, payment card, health insurance card and Social Security card — each recorded as located in (`BFO_0000171`) the wallet, since a card kept in a wallet is not part of it; the driver's license card is the same `:Alice_DriversLicense_Card` that the Drivers License pod's graph 79 records as a carrier of her license, so this graph says where the card is kept and graph 79 says what it carries. Alice is the claimant.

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

:Self <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → GivenName (ContactInfoShape)
        rdf:type cco:ent00000002 ;
        <https://w3id.org/cco-domains/cco/ont00001765> "Alice"
    ] ;

    persona:hasWallet :Alice_Wallet ;
    persona:hasPhysicalCard :Alice_HealthInsuranceCard ;   # in wallet
    persona:hasPhysicalCard :Alice_SSNCard ;               # in wallet
    persona:hasPhysicalCard :Alice_DriversLicense_Card ;   # in wallet
    persona:hasPhysicalCard :Alice_PaymentCard .           # in wallet


:Alice_Wallet rdf:type owl:NamedIndividual ,
                        persona:Wallet ;
    rdfs:label "Alice Walker's Wallet"@en .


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
    <http://purl.obolibrary.org/obo/BFO_0000171> :Alice_Wallet .            # located in → in wallet
```
