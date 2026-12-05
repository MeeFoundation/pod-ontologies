---
id: http://www.example.org/tpod/pods/pod-09
title: "Drivers License"
type: pod-databook
version: 2.1.0
created: 2026-07-10
description: >
  Pod DataBook for the "Drivers License" pod (category tag: podcat:DriversLicense). It is a
  one-member pod with one member entry about :Self and one tool graph about :Self (the pod's
  subject), typed identitydocuments:DriversLicense, carrying Alice's California driver's license
  identity data. The California DMV issued the license twice over: as a signed verifiable
  credential and as the plastic card in Alice's wallet. Both carry the record, and the credential
  is its authoritative source. The tool graph holds two files, each Alice's claim like every
  other value in the graph: the credential, ca-dmv-license-credential.json, from which the app
  parsed the record's values, and drivers-license-front.png, Alice's photo of the card's front.
tpod:
  categoryTag:
    - "podcat:DriversLicense"
  creator: ":Self"
  owner: ":Self"
  member:
    id: "http://www.example.org/tpod/graphs/graph-15"
    claimant: ":Self"
    subject: ":Self"
    shape: "pshapes:ContactInfoShape"
  tool:
    - id: "http://www.example.org/tpod/tools/tool-14"
      type: "form"
      formTopic: ":Self"
      graph:
        - id: "http://www.example.org/tpod/graphs/graph-79"
          claimant: ":Self"
          shape: "idocshapes:DriversLicenseShape"
---

## Graphs

<a id="graph-15"></a>
### Graph 15

#### Overview

This graph is the pod's one required `member` entry — a pod with a single `member` entry always has `:Self` as that member (see YAML-6). Alice is both the claimant and the subject. It carries her given name, satisfying the `ContactInfoShape` the pod's category template names as `pod:memberShape`; the driver's license document content itself is this pod's tool graph (graph 79).

#### Graph

```turtle
<!-- databook:id: alice-drivers-license-member-graph -->
<!-- databook:graph: http://www.example.org/tpod/graphs/graph-15#graph -->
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

<a id="graph-79"></a>
### Graph 79

#### Overview

This graph captures Alice Walker's California driver's license identity data — this pod's tool content. The California DMV issued her license twice over: as a signed W3C verifiable credential and as the plastic card she carries in her wallet (graph 22 records where the card is kept). Both are carriers (`BFO_0000101`) of the one record, `:Alice_CA_DriversLicense`, and the credential is the record's `sources:authoritativeSource`, since its issuer's signature can be checked and the card's printing cannot. The graph holds two files, each a `sources:SourceItem` asserted here and so a claim by Alice, the graph's claimant. The first is the credential, `:Alice_DL_Credential` (`ca-dmv-license-credential.json`, a `sources:Document`), kept exactly as the DMV issued it; the app parsed the record's values from it — legal name (Margery Alice Walker), date of birth (1985-07-04), California license number (A1234567), expiration date (2031-07-04) and issuing jurisdiction (CA) — recorded as a `parser` `sources:Extraction`. The second is `:Alice_DL_Front_Image` (`drivers-license-front.png`, a `sources:Image`), Alice's photo of the card's front, which carries a Representational ICE representing the card, `:Alice_DriversLicense_Card`; it corroborates the credential but decides nothing. The portrait printed on the card is a separate value, `persona:hasPhoto`. Both files are in the pod's `_pod-files` folder and carry fictional data; the credential's proof value is a placeholder. Validated by the `DriversLicenseShape` per-template SHACL shape (`other/shacl/identity-documents-shacl.ttl`). Alice is the claimant.

#### Graph

```turtle
<!-- databook:id: alice-driverslicense-graph -->
<!-- databook:graph: http://www.example.org/tpod/graphs/graph-79#graph -->
@prefix : <http://www.example.org/tpod#> .
@prefix persona: <http://mee.foundation/ontologies/persona#> .
@prefix identitydocuments: <http://mee.foundation/ontologies/identity-documents#> .
@prefix cco: <https://w3id.org/cco-domains/cco/> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix sources: <http://mee.foundation/ontologies/sources#> .

:Self rdf:type owl:NamedIndividual ,
               persona:Person .

:Self persona:hasIdentityDocument :Alice_CA_DriversLicense ;
    <https://w3id.org/cco-domains/cco/ont00001879> :Alice_DL_Number .  # Person designated by → Drivers License Number

:Alice_CA_DriversLicense rdf:type owl:NamedIndividual ,
                                   identitydocuments:DriversLicense ;
    rdfs:label "Alice Walker's California Driver's License"@en ;
    rdfs:comment "Alice Walker's California state-issued driver's licence identity data."@en ;

    # ── Legal name (matches Texas Birth Certificate) ─────────────────────────

    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → GivenName (legal first name)
        rdf:type cco:ent00000002 ;  # GivenName
        <https://w3id.org/cco-domains/cco/ont00001765> "Margery"
    ] ;

    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → AdditionalName (middle name)
        rdf:type cco:ent00000003 ;  # AdditionalName
        <https://w3id.org/cco-domains/cco/ont00001765> "Alice"
    ] ;

    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → FamilyName
        rdf:type cco:ent00000004 ;  # FamilyName
        <https://w3id.org/cco-domains/cco/ont00001765> "Walker"
    ] ;

    # ── Dates ────────────────────────────────────────────────────────────────

    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → Birthdate
        rdf:type cco:ent00000046 ;  # Birthdate
        <https://w3id.org/cco-domains/cco/ont00001765> "1985-07-04"^^xsd:date
    ] ;

    cco:ent00000070 [  # has expiration date → Calendar Date Identifier
        rdf:type cco:ont00001340 ;  # Calendar Date Identifier
        <https://w3id.org/cco-domains/cco/ont00001765> "2031-07-04"^^xsd:date
    ] ;

    # ── License number (two-relation form: Person designated-by, document is-carrier-of) ──

    <http://purl.obolibrary.org/obo/BFO_0000101> :Alice_DL_Number ;  # document is carrier of → Drivers License Number

    # ── Issuing jurisdiction ─────────────────────────────────────────────────

    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → Issuing Jurisdiction
        rdf:type cco:ent00000068 ;
        <https://w3id.org/cco-domains/cco/ont00001765> "CA"
    ] ;

    # ── Photo ────────────────────────────────────────────────────────────────

    persona:hasPhoto "https://example.org/alice-dl-photo.jpg"^^xsd:anyURI .

:Alice_DL_Number rdf:type owl:NamedIndividual ,
                          cco:ent00000065 ;  # Drivers License Number
    rdfs:label "Alice Walker's California Driver's License Number"@en ;
    <https://w3id.org/cco-domains/cco/ont00001765> "A1234567" .  # placeholder California DL number

# ── Carriers: the credential and the card; the photo of the card ────────

:Alice_CA_DriversLicense
    sources:derivedBy :Alice_DL_Extraction ;
    sources:authoritativeSource :Alice_DL_Credential .  # the signed credential wins

:Alice_DL_Credential rdf:type owl:NamedIndividual ,
                              sources:Document ;
    rdfs:label "Alice Walker's California DMV driver's license credential"@en ;
    sources:fileName "ca-dmv-license-credential.json" ;
    sources:mediaType "application/json" ;
    sources:byteSize "1124"^^xsd:nonNegativeInteger ;
    sources:addedAt "2025-08-20T10:15:00-07:00"^^xsd:dateTime ;
    <http://purl.obolibrary.org/obo/BFO_0000101> :Alice_CA_DriversLicense .  # is carrier of → the record

:Alice_DriversLicense_Card rdf:type owl:NamedIndividual ,
                                    persona:PhysicalDriversLicense ;
    <http://purl.obolibrary.org/obo/BFO_0000101> :Alice_CA_DriversLicense .  # is carrier of → the record

:Alice_DL_Front_Image rdf:type owl:NamedIndividual ,
                               sources:Image ;
    sources:fileName "drivers-license-front.png" ;
    sources:mediaType "image/png" ;
    sources:byteSize "54580"^^xsd:nonNegativeInteger ;
    sources:addedAt "2025-08-22T18:40:00-07:00"^^xsd:dateTime ;
    <http://purl.obolibrary.org/obo/BFO_0000101> [  # is carrier of → a picture of the card
        rdf:type cco:ont00001069 ;  # Representational Information Content Entity
        cco:ont00001938 :Alice_DriversLicense_Card  # represents
    ] .

:Alice_DL_Extraction rdf:type owl:NamedIndividual ,
                               sources:Extraction ;
    sources:extractedFrom :Alice_DL_Credential ;
    sources:extractedBy :Self ;
    sources:extractionMethod "parser" ;
    sources:extractedAt "2025-08-20T10:15:05-07:00"^^xsd:dateTime .
```
