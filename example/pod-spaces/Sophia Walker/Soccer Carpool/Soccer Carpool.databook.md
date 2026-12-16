---
id: http://www.example.org/elepod/pods/pod-67
title: "Soccer Carpool"
type: pod-databook
version: 1.1.0
created: 2026-12-16
description: >
  Pod DataBook for the "Soccer Carpool" pod (category tag: podcat:SportsEntertainment; user tag:
  "Sophia"), in Alice's pod space for Sophia: two families, the Walkers and the Flintstones,
  carpooling Sophia and Pebbles to their weekly after-school soccer match. Fred drives both girls
  from school to the field, and Alice or Dave drives them home. Alice created the pod and made Fred
  a second owner, then shared it with Dave, Fred, Sophia and Pebbles, so it is a five-member pod
  with member entries about :Self, :Dave, :Fred_Flintstone, :Sophia_Walker and
  :Pebbles_Flintstone, each a given-name stub claimed by its own member. Besides its note, it
  carries a calendar holding the weekly match and a map showing each member's live position from
  one hour before each match until one hour after it. Each member turned sharing on with a Location
  connector on their own copy; only Alice's is recorded here. The map holds one map graph per member
  (graphs 143-147), each claimed by that member and holding their own live position, as of
  Wednesday, September 15, 2027, at 3:42 pm, inside that day's window. The calendar's entries are
  not carried in this scaffolding.
pod:
  categoryTag:
    - "podcat:SportsEntertainment"
  space:
    id: "http://www.example.org/elepod/spaces/space-1"
    name: "Sophia Walker"
    root: "podcat:Person"
    subject: ":Sophia_Walker"
  creator: ":Self"
  owner:
    - ":Self"
    - ":Fred_Flintstone"
  userTag:
    - "Sophia"
  connector:
    - id: "http://www.example.org/elepod/connectors/connector-05"
      type: "location"
  member:
    - id: "http://www.example.org/elepod/graphs/graph-138"
      claimant: ":Self"
      subject: ":Self"
      shape: "pshapes:ContactInfoShape"
    - id: "http://www.example.org/elepod/graphs/graph-139"
      claimant: ":Dave"
      subject: ":Dave"
      shape: "pshapes:ContactInfoShape"
    - id: "http://www.example.org/elepod/graphs/graph-140"
      claimant: ":Fred_Flintstone"
      subject: ":Fred_Flintstone"
      shape: "pshapes:ContactInfoShape"
    - id: "http://www.example.org/elepod/graphs/graph-141"
      claimant: ":Sophia_Walker"
      subject: ":Sophia_Walker"
      shape: "pshapes:ContactInfoShape"
    - id: "http://www.example.org/elepod/graphs/graph-142"
      claimant: ":Pebbles_Flintstone"
      subject: ":Pebbles_Flintstone"
      shape: "pshapes:ContactInfoShape"
  tool:
    - id: "http://www.example.org/elepod/tools/tool-49"
      type: "calendar"
    - id: "http://www.example.org/elepod/tools/tool-50"
      type: "map"
      window:
        calendar: "http://www.example.org/elepod/tools/tool-49"
        lead: "PT1H"
        lag: "PT1H"
      graph:
        - id: "http://www.example.org/elepod/graphs/graph-143"
          claimant: ":Self"
        - id: "http://www.example.org/elepod/graphs/graph-144"
          claimant: ":Dave"
        - id: "http://www.example.org/elepod/graphs/graph-145"
          claimant: ":Fred_Flintstone"
        - id: "http://www.example.org/elepod/graphs/graph-146"
          claimant: ":Sophia_Walker"
        - id: "http://www.example.org/elepod/graphs/graph-147"
          claimant: ":Pebbles_Flintstone"
---

## Graphs

<a id="graph-138"></a>
### Graph 138

#### Overview

This graph captures Alice's own bare identity claim (just her given name) — her `member` entry, satisfying `ContactInfoShape`, the `podcat:SportsEntertainment` template's `pod:memberShape`. Alice created the pod and is one of its two owners, which is recorded in the pod's `owner` values, not here. Alice is both the claimant and the subject.

#### Graph

```turtle
<!-- databook:id: carpool-alice-member-graph -->
<!-- databook:graph: http://www.example.org/elepod/graphs/graph-138#graph -->
@prefix : <http://www.example.org/elepod#> .
@prefix cco: <https://w3id.org/cco-domains/cco/> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix persona: <http://mee.foundation/ontologies/persona#> .

:Self rdf:type owl:NamedIndividual ,
               persona:Person .

:Self <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → GivenName
    rdf:type cco:ent00000002 ;  # GivenName
    <https://w3id.org/cco-domains/cco/ont00001765> "Alice"  # has text value
] .
```

<a id="graph-139"></a>
### Graph 139

#### Overview

This graph captures Dave's own bare identity claim (just his given name) — his `member` entry, claimed from his own instance of the app after Alice shared the pod with him. Dave is both the claimant and the subject.

#### Graph

```turtle
<!-- databook:id: carpool-dave-member-graph -->
<!-- databook:graph: http://www.example.org/elepod/graphs/graph-139#graph -->
@prefix : <http://www.example.org/elepod#> .
@prefix cco: <https://w3id.org/cco-domains/cco/> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix persona: <http://mee.foundation/ontologies/persona#> .

:Dave rdf:type owl:NamedIndividual ,
               persona:Person .

:Dave <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → GivenName
    rdf:type cco:ent00000002 ;  # GivenName
    <https://w3id.org/cco-domains/cco/ont00001765> "Dave"  # has text value
] .
```

<a id="graph-140"></a>
### Graph 140

#### Overview

This graph captures Fred's own bare identity claim (just his given name) — his `member` entry, claimed from his own instance of the app after Alice shared the pod with him. Alice made Fred the pod's second owner, one for each family, which is recorded in the pod's `owner` values, not here. Fred is both the claimant and the subject.

#### Graph

```turtle
<!-- databook:id: carpool-fred-member-graph -->
<!-- databook:graph: http://www.example.org/elepod/graphs/graph-140#graph -->
@prefix : <http://www.example.org/elepod#> .
@prefix cco: <https://w3id.org/cco-domains/cco/> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix persona: <http://mee.foundation/ontologies/persona#> .

:Fred_Flintstone rdf:type owl:NamedIndividual ,
                          persona:Person .

:Fred_Flintstone <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → GivenName
    rdf:type cco:ent00000002 ;  # GivenName
    <https://w3id.org/cco-domains/cco/ont00001765> "Fred"  # has text value
] .
```

<a id="graph-141"></a>
### Graph 141

#### Overview

This graph captures Sophia's own bare identity claim (just her given name) — her `member` entry, claimed from her own instance of the app after Alice shared the pod with her. Sophia is both the claimant and the subject.

#### Graph

```turtle
<!-- databook:id: carpool-sophia-member-graph -->
<!-- databook:graph: http://www.example.org/elepod/graphs/graph-141#graph -->
@prefix : <http://www.example.org/elepod#> .
@prefix cco: <https://w3id.org/cco-domains/cco/> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix persona: <http://mee.foundation/ontologies/persona#> .

:Sophia_Walker rdf:type owl:NamedIndividual ,
                        persona:Person .

:Sophia_Walker <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → GivenName
    rdf:type cco:ent00000002 ;  # GivenName
    <https://w3id.org/cco-domains/cco/ont00001765> "Sophia"  # has text value
] .
```

<a id="graph-142"></a>
### Graph 142

#### Overview

This graph captures Pebbles's own bare identity claim (just her given name) — her `member` entry, claimed from the instance of the app she uses on her own phone, which she set up to join this pod: the example's one graph Pebbles claims. Pebbles is both the claimant and the subject.

#### Graph

```turtle
<!-- databook:id: carpool-pebbles-member-graph -->
<!-- databook:graph: http://www.example.org/elepod/graphs/graph-142#graph -->
@prefix : <http://www.example.org/elepod#> .
@prefix cco: <https://w3id.org/cco-domains/cco/> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix persona: <http://mee.foundation/ontologies/persona#> .

:Pebbles_Flintstone rdf:type owl:NamedIndividual ,
                             persona:Person .

:Pebbles_Flintstone <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → GivenName
    rdf:type cco:ent00000002 ;  # GivenName
    <https://w3id.org/cco-domains/cco/ont00001765> "Pebbles"  # has text value
] .
```

<a id="graph-143"></a>
### Graph 143

#### Overview

This graph is Alice's map graph on the pod's map, claimed by Alice: her own live position, written by the Location connector on her own copy of the pod, as of 3:42 pm on Wednesday, September 15, 2027, inside the window that opened at 3:00, an hour before that day's match. Alice is still at work at Acme's office in Chico: it is the third Wednesday of the month, so she drives the girls home, but not until 5:00. The position is Alice's own claim about herself, the only kind a map graph holds, so the graph carries no `subject`. The connector replaces it at each fix and deletes it when the window closes at 6:00.

#### Graph

```turtle
<!-- databook:id: carpool-alice-map-graph -->
<!-- databook:graph: http://www.example.org/elepod/graphs/graph-143#graph -->
@prefix : <http://www.example.org/elepod#> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix geo: <http://www.opengis.net/ont/geosparql#> .
@prefix persona: <http://mee.foundation/ontologies/persona#> .
@prefix pod: <http://mee.foundation/ontologies/pod#> .

:Self rdf:type owl:NamedIndividual ,
               persona:Person .

:Self pod:livePosition [
    rdf:type pod:Position ;
    geo:asWKT "POINT(-121.8372 39.7290)"^^geo:wktLiteral ;
    pod:observedAt "2027-09-15T15:42:05-07:00"^^xsd:dateTime ;
    pod:positionAccuracy 12.0
] .
```

<a id="graph-144"></a>
### Graph 144

#### Overview

This graph is Dave's map graph on the pod's map, claimed by Dave: his own live position, written by the Location connector on his own copy of the pod, as of 3:42 pm on Wednesday, September 15, 2027, inside the window that opened at 3:00, an hour before that day's match. Dave is at home in Paradise; it is not his week to drive. The position is Dave's own claim about himself, the only kind a map graph holds, so the graph carries no `subject`. The connector replaces it at each fix and deletes it when the window closes at 6:00.

#### Graph

```turtle
<!-- databook:id: carpool-dave-map-graph -->
<!-- databook:graph: http://www.example.org/elepod/graphs/graph-144#graph -->
@prefix : <http://www.example.org/elepod#> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix geo: <http://www.opengis.net/ont/geosparql#> .
@prefix persona: <http://mee.foundation/ontologies/persona#> .
@prefix pod: <http://mee.foundation/ontologies/pod#> .

:Dave rdf:type owl:NamedIndividual ,
               persona:Person .

:Dave pod:livePosition [
    rdf:type pod:Position ;
    geo:asWKT "POINT(-121.6302 39.7505)"^^geo:wktLiteral ;
    pod:observedAt "2027-09-15T15:41:48-07:00"^^xsd:dateTime ;
    pod:positionAccuracy 8.0
] .
```

<a id="graph-145"></a>
### Graph 145

#### Overview

This graph is Fred's map graph on the pod's map, claimed by Fred: his own live position, written by the Location connector on his own copy of the pod, as of 3:42 pm on Wednesday, September 15, 2027, inside the window that opened at 3:00, an hour before that day's match. Fred has parked at Lakeridge Park after collecting both girls from school. The position is Fred's own claim about himself, the only kind a map graph holds, so the graph carries no `subject`. The connector replaces it at each fix and deletes it when the window closes at 6:00.

#### Graph

```turtle
<!-- databook:id: carpool-fred-map-graph -->
<!-- databook:graph: http://www.example.org/elepod/graphs/graph-145#graph -->
@prefix : <http://www.example.org/elepod#> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix geo: <http://www.opengis.net/ont/geosparql#> .
@prefix persona: <http://mee.foundation/ontologies/persona#> .
@prefix pod: <http://mee.foundation/ontologies/pod#> .

:Fred_Flintstone rdf:type owl:NamedIndividual ,
                          persona:Person .

:Fred_Flintstone pod:livePosition [
    rdf:type pod:Position ;
    geo:asWKT "POINT(-121.6015 39.7714)"^^geo:wktLiteral ;
    pod:observedAt "2027-09-15T15:42:10-07:00"^^xsd:dateTime ;
    pod:positionAccuracy 5.0
] .
```

<a id="graph-146"></a>
### Graph 146

#### Overview

This graph is Sophia's map graph on the pod's map, claimed by Sophia: her own live position, written by the Location connector on her own copy of the pod, as of 3:42 pm on Wednesday, September 15, 2027, inside the window that opened at 3:00, an hour before that day's match. Sophia is on the field, warming up. The position is Sophia's own claim about herself, the only kind a map graph holds, so the graph carries no `subject`. The connector replaces it at each fix and deletes it when the window closes at 6:00.

#### Graph

```turtle
<!-- databook:id: carpool-sophia-map-graph -->
<!-- databook:graph: http://www.example.org/elepod/graphs/graph-146#graph -->
@prefix : <http://www.example.org/elepod#> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix geo: <http://www.opengis.net/ont/geosparql#> .
@prefix persona: <http://mee.foundation/ontologies/persona#> .
@prefix pod: <http://mee.foundation/ontologies/pod#> .

:Sophia_Walker rdf:type owl:NamedIndividual ,
                        persona:Person .

:Sophia_Walker pod:livePosition [
    rdf:type pod:Position ;
    geo:asWKT "POINT(-121.6010 39.7720)"^^geo:wktLiteral ;
    pod:observedAt "2027-09-15T15:42:02-07:00"^^xsd:dateTime ;
    pod:positionAccuracy 6.0
] .
```

<a id="graph-147"></a>
### Graph 147

#### Overview

This graph is Pebbles's map graph on the pod's map, claimed by Pebbles: her own live position, written by the Location connector on her own copy of the pod, as of 3:42 pm on Wednesday, September 15, 2027, inside the window that opened at 3:00, an hour before that day's match. Pebbles is on the field beside Sophia. The position is Pebbles's own claim about herself, the only kind a map graph holds, so the graph carries no `subject`. The connector replaces it at each fix and deletes it when the window closes at 6:00.

#### Graph

```turtle
<!-- databook:id: carpool-pebbles-map-graph -->
<!-- databook:graph: http://www.example.org/elepod/graphs/graph-147#graph -->
@prefix : <http://www.example.org/elepod#> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix geo: <http://www.opengis.net/ont/geosparql#> .
@prefix persona: <http://mee.foundation/ontologies/persona#> .
@prefix pod: <http://mee.foundation/ontologies/pod#> .

:Pebbles_Flintstone rdf:type owl:NamedIndividual ,
                             persona:Person .

:Pebbles_Flintstone pod:livePosition [
    rdf:type pod:Position ;
    geo:asWKT "POINT(-121.6011 39.7719)"^^geo:wktLiteral ;
    pod:observedAt "2027-09-15T15:41:57-07:00"^^xsd:dateTime ;
    pod:positionAccuracy 9.0
] .
```
