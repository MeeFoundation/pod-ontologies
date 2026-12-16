---
id: http://www.example.org/elepod/pods/pod-58
title: "Marriage License"
type: pod-databook
version: 1.0.0
created: 2026-11-28
description: >
  Pod DataBook for the "Marriage License" pod (category tag: podcat:MarriageLicenses). It is a
  one-member pod with one member entry about :Self and one tool graph about
  :Alice_Dave_Marriage (the pod's subject), typed marriages:MarriageRecord, carrying the Texas
  marriage license and certificate recording Alice's marriage to Dave. The certified paper copy is
  the record's carrier and its authoritative source, and Alice keeps it in her vault in the attic of
  her home; the tool graph also holds a file,
  marriage-certificate.pdf, a scan of that paper, so the scan is Alice's claim like every other
  value in the graph.
pod:
  categoryTag:
    - "podcat:MarriageLicenses"
  creator: ":Self"
  owner: ":Self"
  member:
    id: "http://www.example.org/elepod/graphs/graph-114"
    claimant: ":Self"
    subject: ":Self"
    shape: "pshapes:ContactInfoShape"
  tool:
    - id: "http://www.example.org/elepod/tools/tool-41"
      type: "form"
      formTopic: ":Alice_Dave_Marriage"
      graph:
        - id: "http://www.example.org/elepod/graphs/graph-115"
          claimant: ":Self"
          shape: "marriageshapes:MarriageRecordShape"
---

## Graphs

<a id="graph-114"></a>
### Graph 114

#### Overview

This graph is the pod's one required `member` entry — a pod with a single `member` entry always has `:Self` as that member (see YAML-6). Alice is both the claimant and the subject. It carries her given name, satisfying the `ContactInfoShape` the pod's category template names as `pod:memberShape`; the marriage record itself is this pod's tool graph (graph 115).

#### Graph

```turtle
<!-- databook:id: alice-marriage-license-member-graph -->
<!-- databook:graph: http://www.example.org/elepod/graphs/graph-114#graph -->
@prefix : <http://www.example.org/elepod#> .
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

<a id="graph-115"></a>
### Graph 115

#### Overview

This graph records Alice's marriage to Dave — this pod's tool content. Alice self-enters it from the certified copy of her Texas marriage license and certificate: the license issued by the Travis County Clerk under Texas law, the ceremony and its officiant and witnesses, and the date the county recorded it. The certified copy is paper only, so it is authoritative: `:Alice_Dave_Marriage_Certified_Copy`, a CCO Certificate, is carrier of (`BFO_0000101`) the record and is its `sources:authoritativeSource`. Alice keeps it in her vault in the attic of her home in Paradise: the certified copy is located in (`BFO_0000171`) `:Alice_Home_Vault`, a CCO Container, which is located in `:Alice_Home_Attic`, a BFO Site, which is located in `:Alice_Home`, a CCO Residential Facility. *Located in*, not *continuant part of*: a paper kept in a vault is not part of the vault. The graph also holds one file, `:Alice_Dave_Marriage_Scan` (`marriage-certificate.pdf`, in the pod's `_pod-files` folder), a `sources:Document` that carries a Representational ICE representing the certified copy. Alice typed the record's values in while reading the scan, recorded as a `manual` `sources:Extraction`. The scan is a `sources:SourceItem` asserted in this graph, so Alice, the graph's claimant, claims it as she claims every other value here; it is a sample document carrying fictional data. The officiant and each witness is a `mention:PersonMention`: the name as the license gives it, plus, for the two witnesses Alice confirmed are her mother and her friend Bob, the `persona:Person` each one is (`:Paula_Arnold`, `:Bob_Johnson`). The officiant is not someone Alice keeps track of, so his mention carries his name alone. Each spouse is a `marriages:MarriageParty` node naming the `persona:Person` they are, with the names and details the license recorded for them; Alice's name before marriage matches the maiden name on her birth certificate (graph 78). Validated by `MarriageRecordShape` (`other/shacl/marriages-shacl.ttl`). Alice is the claimant.

#### Graph

```turtle
<!-- databook:id: alice-dave-marriage-record-graph -->
<!-- databook:graph: http://www.example.org/elepod/graphs/graph-115#graph -->
@prefix : <http://www.example.org/elepod#> .
@prefix persona: <http://mee.foundation/ontologies/persona#> .
@prefix marriages: <http://mee.foundation/ontologies/marriages#> .
@prefix mention: <http://mee.foundation/ontologies/mention#> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix sources: <http://mee.foundation/ontologies/sources#> .
@prefix cco: <https://w3id.org/cco-domains/cco/> .

:Self rdf:type owl:NamedIndividual ,
               persona:Person .

:Dave rdf:type owl:NamedIndividual ,
               persona:Person .

:Paula_Arnold rdf:type owl:NamedIndividual ,
                       persona:Person .

:Bob_Johnson rdf:type owl:NamedIndividual ,
                      persona:Person .

:Self persona:hasMarriage :Alice_Dave_Marriage .

:Alice_Dave_Marriage rdf:type owl:NamedIndividual ,
                              marriages:MarriageRecord ;
    rdfs:label "Alice and Dave's Texas marriage record"@en ;

    marriages:issuingState "TX" ;
    marriages:issuingCounty "Travis County" ;
    marriages:licenseNumber "2012-ML-048213" ;
    marriages:licenseIssueDate "2012-05-29"^^xsd:date ;
    marriages:licenseExpirationDate "2012-08-27"^^xsd:date ;

    marriages:marriageDate "2012-06-16"^^xsd:date ;
    marriages:ceremonyLocation "Laguna Gloria, Austin, Texas" ;
    marriages:officiant [
        rdf:type mention:PersonMention ;
        mention:nameAsWritten "Rev. Thomas Okafor"
    ] ;
    marriages:officiantTitle "Minister" ;
    marriages:witness [
        rdf:type mention:PersonMention ;
        mention:nameAsWritten "Paula Arnold" ;
        mention:person :Paula_Arnold
    ] , [
        rdf:type mention:PersonMention ;
        mention:nameAsWritten "Bob Johnson" ;
        mention:person :Bob_Johnson
    ] ;

    marriages:recordedDate "2012-06-25"^^xsd:date ;
    marriages:certificateNumber "TX-2012-0193377" ;

    marriages:party [
        rdf:type marriages:MarriageParty ;
        mention:nameAsWritten "Margery Alice Arnold" ;  # the name before the marriage
        mention:person :Self ;  # confirmed by Alice
        marriages:nameAfterMarriage "Margery Alice Walker" ;
        marriages:birthPlace "Texas" ;
        marriages:residence "Austin, Texas" ;
        marriages:previousMarriages "0"^^xsd:nonNegativeInteger
    ] ;

    marriages:party [
        rdf:type marriages:MarriageParty ;
        mention:nameAsWritten "David Walker" ;  # the name before the marriage
        mention:person :Dave ;  # confirmed by Alice
        marriages:nameAfterMarriage "David Walker" ;
        marriages:residence "Austin, Texas" ;
        marriages:previousMarriages "0"^^xsd:nonNegativeInteger
    ] .

# ── Paper original, scan, and how the record was read ───────────────────

:Alice_Dave_Marriage
    sources:derivedBy :Alice_Dave_Marriage_Extraction ;
    sources:authoritativeSource :Alice_Dave_Marriage_Certified_Copy .  # the paper wins

:Alice_Dave_Marriage_Certified_Copy rdf:type owl:NamedIndividual ,
                                              cco:ont00000189 ;  # Certificate (an Information Bearing Artifact)
    rdfs:label "Certified copy of Alice and Dave's Texas marriage license and certificate"@en ;
    <http://purl.obolibrary.org/obo/BFO_0000101> :Alice_Dave_Marriage ;  # is carrier of → the record
    <http://purl.obolibrary.org/obo/BFO_0000171> :Alice_Home_Vault .     # located in → the vault

# ── Where the paper is kept ──────────────────────────────────────────────

:Alice_Home_Vault rdf:type owl:NamedIndividual ,
                           cco:ont00000020 ;  # Container
    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → Designative Name
        rdf:type <https://w3id.org/cco-domains/cco/ont00000003> ;
        <https://w3id.org/cco-domains/cco/ont00001765> "Vault"
    ] ;
    <http://purl.obolibrary.org/obo/BFO_0000171> :Alice_Home_Attic .  # located in → the attic

:Alice_Home_Attic rdf:type owl:NamedIndividual ,
                           <http://purl.obolibrary.org/obo/BFO_0000029> ;  # Site
    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → Designative Name
        rdf:type <https://w3id.org/cco-domains/cco/ont00000003> ;
        <https://w3id.org/cco-domains/cco/ont00001765> "Attic"
    ] ;
    <http://purl.obolibrary.org/obo/BFO_0000171> :Alice_Home .  # located in → the house

:Alice_Home rdf:type owl:NamedIndividual ,
                     cco:ont00000410 ;  # Residential Facility
    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → Designative Name
        rdf:type <https://w3id.org/cco-domains/cco/ont00000003> ;
        <https://w3id.org/cco-domains/cco/ont00001765> "Home"
    ] .

:Alice_Dave_Marriage_Scan rdf:type owl:NamedIndividual ,
                                    sources:Document ;
    sources:fileName "marriage-certificate.pdf" ;
    sources:mediaType "application/pdf" ;
    sources:byteSize "128211"^^xsd:nonNegativeInteger ;
    sources:addedAt "2026-11-28T14:00:00-08:00"^^xsd:dateTime ;
    <http://purl.obolibrary.org/obo/BFO_0000101> [  # is carrier of → a picture of the paper
        rdf:type cco:ont00001069 ;  # Representational Information Content Entity
        cco:ont00001938 :Alice_Dave_Marriage_Certified_Copy  # represents
    ] .

:Alice_Dave_Marriage_Extraction rdf:type owl:NamedIndividual ,
                                          sources:Extraction ;
    sources:extractedFrom :Alice_Dave_Marriage_Scan ;
    sources:extractedBy :Self ;
    sources:extractionMethod "manual" ;
    sources:extractedAt "2026-11-28T14:30:00-08:00"^^xsd:dateTime .
```
