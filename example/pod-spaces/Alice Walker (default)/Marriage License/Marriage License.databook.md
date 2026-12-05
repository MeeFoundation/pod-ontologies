---
id: http://www.example.org/tpod/pods/pod-58
title: "Marriage License"
type: pod-databook
version: 1.0.0
created: 2026-11-28
description: >
  Pod DataBook for the "Marriage License" pod (category tag: podcat:MarriageLicense). It is a
  one-member pod with one member entry about :Self and one tool graph about
  :Alice_Dave_Marriage (the pod's subject), typed marriages:MarriageRecord, carrying the Texas
  marriage license and certificate recording Alice's marriage to Dave. The tool graph also lists
  a file, marriage-certificate.pdf, a scan of the certificate, so the scan is Alice's claim like
  every other value in the graph.
tpod:
  categoryTag:
    - "podcat:MarriageLicense"
  creator: ":Self"
  owner: ":Self"
  member:
    id: "http://www.example.org/tpod/graphs/graph-114"
    claimant: ":Self"
    subject: ":Self"
    shape: "pshapes:ContactInfoShape"
  tool:
    - id: "http://www.example.org/tpod/tools/tool-41"
      type: "form"
      formTopic: ":Alice_Dave_Marriage"
      graph:
        - id: "http://www.example.org/tpod/graphs/graph-115"
          claimant: ":Self"
          file:
            - "marriage-certificate.pdf"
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
<!-- databook:graph: http://www.example.org/tpod/graphs/graph-114#graph -->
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

<a id="graph-115"></a>
### Graph 115

#### Overview

This graph records Alice's marriage to Dave — this pod's tool content. Alice self-enters it from the certified copy of her Texas marriage license and certificate: the license issued by the Travis County Clerk under Texas law, the ceremony and its officiant and witnesses, and the date the county recorded it. The graph also carries one file, `marriage-certificate.pdf`, a scan of the certificate in the pod's `_pod-files` folder: a `pod:file` value, so Alice, the graph's claimant, claims the scan as she claims every other value here; it is a sample document carrying fictional data. The officiant and each witness is a `mention:PersonMention`: the name as the license gives it, plus, for the two witnesses Alice confirmed are her mother and her friend Bob, the `persona:Person` each one is (`:Paula_Arnold`, `:Bob_Johnson`). The officiant is not someone Alice keeps track of, so his mention carries his name alone. Each spouse is a `marriages:MarriageParty` node naming the `persona:Person` they are, with the names and details the license recorded for them; Alice's name before marriage matches the maiden name on her birth certificate (graph 78). Validated by `MarriageRecordShape` (`other/shacl/marriages-shacl.ttl`). Alice is the claimant.

#### Graph

```turtle
<!-- databook:id: alice-dave-marriage-record-graph -->
<!-- databook:graph: http://www.example.org/tpod/graphs/graph-115#graph -->
@prefix : <http://www.example.org/tpod#> .
@prefix persona: <http://mee.foundation/ontologies/persona#> .
@prefix marriages: <http://mee.foundation/ontologies/marriages#> .
@prefix mention: <http://mee.foundation/ontologies/mention#> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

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
        marriages:spouse :Self ;
        marriages:nameBeforeMarriage "Margery Alice Arnold" ;
        marriages:nameAfterMarriage "Margery Alice Walker" ;
        marriages:birthPlace "Texas" ;
        marriages:residence "Austin, Texas" ;
        marriages:previousMarriages "0"^^xsd:nonNegativeInteger
    ] ;

    marriages:party [
        rdf:type marriages:MarriageParty ;
        marriages:spouse :Dave ;
        marriages:nameBeforeMarriage "David Walker" ;
        marriages:nameAfterMarriage "David Walker" ;
        marriages:residence "Austin, Texas" ;
        marriages:previousMarriages "0"^^xsd:nonNegativeInteger
    ] .
```
