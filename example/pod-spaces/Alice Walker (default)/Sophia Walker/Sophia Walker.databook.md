---
id: http://www.example.org/elepod/pods/pod-12
title: "Sophia Walker"
type: pod-databook
version: 2.2.0
created: 2026-07-10
description: >
  Pod DataBook for the "Sophia Walker" pod (category tag: podcat:ImmediateFamily; user tag: "Sophia"). It is a two-member pod — Alice (:Self) and her husband Dave — that also carries a form tool about :Sophia_Walker, Alice's daughter. Alice has not shared it with Sophia, so she is the pod's subject rather than one of its members: Alice added the tool manually and chose the Contact Info template (pshapes:ContactInfoShape) for it, even though podcat:ImmediateFamily's own template pod declares no tool. Each of the three people has a graph claimed by Alice and one claimed by Dave: four member entries (two about :Self, two about :Dave) and two form-tool graphs about :Sophia_Walker. The pod carries one conflict about each person: Sophia's birth date (Alice: 2014-05-12; Dave: 2014-05-21), Alice's job title (Alice: Software Engineer; Dave: Senior Software Engineer) and Dave's employer (Dave: Self-Employed; Alice: Butte County Office of Education).
pod:
  categoryTag:
    - "podcat:ImmediateFamily"
  creator: ":Self"
  owner: ":Self"
  userTag:
    - "Sophia"
  member:
    - id: "http://www.example.org/elepod/graphs/graph-21"
      claimant: ":Self"
      subject: ":Self"
      shape: "pshapes:ContactInfoShape"
    - id: "http://www.example.org/elepod/graphs/graph-05"
      claimant: ":Dave"
      subject: ":Dave"
      shape: "pshapes:ContactInfoShape"
    - id: "http://www.example.org/elepod/graphs/graph-149"
      claimant: ":Self"
      subject: ":Dave"
      shape: "pshapes:ContactInfoShape"
    - id: "http://www.example.org/elepod/graphs/graph-150"
      claimant: ":Dave"
      subject: ":Self"
      shape: "pshapes:ContactInfoShape"
  tool:
    - id: "http://www.example.org/elepod/tools/tool-24"
      type: "form"
      formTopic: ":Sophia_Walker"
      graph:
        - id: "http://www.example.org/elepod/graphs/graph-07"
          claimant: ":Self"
          shape: "pshapes:ContactInfoShape"
        - id: "http://www.example.org/elepod/graphs/graph-148"
          claimant: ":Dave"
          shape: "pshapes:ContactInfoShape"
---

## Graphs

<a id="graph-05"></a>
### Graph 05

#### Overview

This graph captures Dave's self-claimed family persona as transmitted from Dave's own instance of the app to Alice's over the PDN, plus his given name, required by the `ContactInfoShape` the pod's category template names as `pod:memberShape`, and his employer, which he gives as self-employed. Alice's entry about him (graph 149) names a different employer, so the two conflict. Dave is the claimant — this is the pod's second `member` entry, alongside Alice's own (graph 21), making it a two-member pod.

#### Graph

```turtle
<!-- databook:id: dave-family-dave-graph -->
<!-- databook:graph: http://www.example.org/elepod/graphs/graph-05#graph -->
@prefix : <http://www.example.org/elepod#> .
@prefix persona: <http://mee.foundation/ontologies/persona#> .
@prefix cco: <https://w3id.org/cco-domains/cco/> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .

:Dave rdf:type owl:NamedIndividual ,
               persona:Person ;
    rdfs:label "Dave"@en ;

    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → GivenName (ContactInfoShape)
        rdf:type cco:ent00000002 ;
        <https://w3id.org/cco-domains/cco/ont00001765> "Dave"
    ] ;

    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → OrganizationName
        rdf:type cco:ent00000047 ;
        <https://w3id.org/cco-domains/cco/ont00001765> "Self-Employed"
    ] .
```

<a id="graph-07"></a>
### Graph 07

#### Overview

This graph captures Alice's Contact Info record of her daughter Sophia Walker. Alice has not shared this pod with Sophia, so she is not one of its members: Alice added this graph manually, in a form tool she added herself, and chose the Contact Info template (`pshapes:ContactInfoShape`) for it, which is what gives an otherwise ordinary `podcat:ImmediateFamily` pod a tool of its own. Sophia is therefore the pod's derived subject rather than one of its two members. Alice records Sophia's names and her birth date, May 12, 2014. Alice is the claimant; Dave's own record of Sophia is the same tool's second graph (graph 148), which gives a different birth date.

#### Graph

```turtle
<!-- databook:id: sophia-family-alice-graph -->
<!-- databook:graph: http://www.example.org/elepod/graphs/graph-07#graph -->
@prefix : <http://www.example.org/elepod#> .
@prefix persona: <http://mee.foundation/ontologies/persona#> .
@prefix cco: <https://w3id.org/cco-domains/cco/> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:Sophia_Walker rdf:type owl:NamedIndividual ,
               persona:Person ;
    rdfs:label "Sophia Walker"@en ;

    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → GivenName
        rdf:type cco:ent00000002 ;  # GivenName
        <https://w3id.org/cco-domains/cco/ont00001765> "Sophia"  # has text value
    ] ;

    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → FamilyName
        rdf:type cco:ent00000004 ;  # FamilyName
        <https://w3id.org/cco-domains/cco/ont00001765> "Walker"  # has text value
    ] ;

    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → Birthdate
        rdf:type cco:ent00000046 ;  # Birthdate
        <https://w3id.org/cco-domains/cco/ont00001765> "2014-05-12"^^xsd:date
    ] .
```

<a id="graph-21"></a>
### Graph 21

#### Overview

This graph captures Alice Walker's family relationships. It records that Sophia Walker is her daughter and her family social network, which includes Sophia Walker and Dave (Alice's husband) as members, plus her own given name, required by the `ContactInfoShape` the pod's category template names as `pod:memberShape`, and her job title, Software Engineer. Dave's entry about her (graph 150) gives a different title, so the two conflict. Dave's own family graph (`graph-05`) is the peer record in this relationship; his own claimed record about their daughter is this pod's second form-tool graph (graph 148). Alice is the claimant.

#### Graph

```turtle
<!-- databook:id: alice-family-graph -->
<!-- databook:graph: http://www.example.org/elepod/graphs/graph-21#graph -->
@prefix : <http://www.example.org/elepod#> .
@prefix persona: <http://mee.foundation/ontologies/persona#> .
@prefix mention: <http://mee.foundation/ontologies/mention#> .
@prefix cco: <https://w3id.org/cco-domains/cco/> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .

:Self rdf:type owl:NamedIndividual ,
               persona:Person .

:Sophia_Walker rdf:type owl:NamedIndividual ,
               persona:Person .

:Dave rdf:type owl:NamedIndividual ,
               persona:Person .

# Alice Walker's persona for her family relationships.
:Self

    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → GivenName (ContactInfoShape)
        rdf:type cco:ent00000002 ;
        <https://w3id.org/cco-domains/cco/ont00001765> "Alice"
    ] ;

    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → AlternateName
        rdf:type cco:ent00000006 ;  # AlternateName
        <https://w3id.org/cco-domains/cco/ont00001765> "Alice Walker"
    ] ;

    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → JobTitle
        rdf:type persona:JobTitle ;
        <https://w3id.org/cco-domains/cco/ont00001765> "Software Engineer"
    ] ;

    persona:hasRelative [  # relative, confirmed → :Sophia_Walker
        rdf:type persona:RelativeMention ;
        persona:kinship cco:ont00001987 ;  # has daughter
        mention:nameAsWritten "Sophia Walker" ;
        mention:person :Sophia_Walker
    ] ;

    cco:ont00001987 :Sophia_Walker ;  # has daughter, written by the app from the confirmed relative

    persona:hasSocialNetwork :Alice_Family_Network .


:Alice_Family_Network rdf:type owl:NamedIndividual ,
                               cco:ont00001183 ;  # Social Network
    rdfs:label "Alice Walker's family connections"@en ;
    persona:namedMember [  # confirmed → :Sophia_Walker
        rdf:type mention:PersonMention ;
        mention:nameAsWritten "Sophia Walker" ;
        mention:person :Sophia_Walker
    ] ;
    persona:namedMember [  # confirmed → :Dave
        rdf:type mention:PersonMention ;
        mention:nameAsWritten "Dave" ;
        mention:person :Dave
    ] ;
    <http://purl.obolibrary.org/obo/BFO_0000115> :Sophia_Walker ,  # has member part
                                                  :Dave .  # has member part (Alice's husband)
```

<a id="graph-148"></a>
### Graph 148

#### Overview

This graph captures Dave's Contact Info record of his daughter Sophia Walker, transmitted from Dave's own instance of the app to Alice's over the PDN. It is the second graph of the pod's form tool about Sophia, beside Alice's own (graph 07), so the tool holds one graph per member, each claiming something about the same topic: Dave adds the nickname he uses for her and a note about her soccer. The two graphs conflict on her birth date: Alice records May 12, 2014, and Dave May 21, 2014, its day's digits transposed. Birthdate is a single-valued field, so the form shows the two claimants' values side by side, disagreeing; neither graph overrides the other, and each stays its own claimant's claim until that claimant changes it. Dave is the claimant.

#### Graph

```turtle
<!-- databook:id: sophia-family-dave-graph -->
<!-- databook:graph: http://www.example.org/elepod/graphs/graph-148#graph -->
@prefix : <http://www.example.org/elepod#> .
@prefix persona: <http://mee.foundation/ontologies/persona#> .
@prefix cco: <https://w3id.org/cco-domains/cco/> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:Sophia_Walker rdf:type owl:NamedIndividual ,
               persona:Person ;
    rdfs:label "Sophia Walker"@en ;

    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → GivenName
        rdf:type cco:ent00000002 ;  # GivenName
        <https://w3id.org/cco-domains/cco/ont00001765> "Sophia"  # has text value
    ] ;

    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → FamilyName
        rdf:type cco:ent00000004 ;  # FamilyName
        <https://w3id.org/cco-domains/cco/ont00001765> "Walker"  # has text value
    ] ;

    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → Birthdate
        rdf:type cco:ent00000046 ;  # Birthdate
        <https://w3id.org/cco-domains/cco/ont00001765> "2014-05-21"^^xsd:date
    ] ;

    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → AlternateName
        rdf:type cco:ent00000006 ;  # AlternateName
        <https://w3id.org/cco-domains/cco/ont00001765> "Soph"  # has text value
    ] ;

    <https://w3id.org/cco-domains/cco/ont00001917> [  # described by → Person Note
        rdf:type cco:ent00000048 ;
        <https://w3id.org/cco-domains/cco/ont00001765> "Plays defense on her school soccer team"
    ] .
```

<a id="graph-149"></a>
### Graph 149

#### Overview

This graph captures Alice's record of her husband Dave: her entry in Dave's member form. It is the other-by-self counterpart of Dave's own member entry (graph 05), and carries his given name, required by the `ContactInfoShape` the pod's category template names as `pod:memberShape`, a note of his clothing sizes, and his employer. The employer conflicts with Dave's own claim: Alice still has the Butte County Office of Education, where he used to work, while Dave's own entry says he is self-employed. Organization name is a single-valued field, so Dave's member form shows the two values side by side. Alice is the claimant and Dave the subject.

#### Graph

```turtle
<!-- databook:id: dave-family-alice-graph -->
<!-- databook:graph: http://www.example.org/elepod/graphs/graph-149#graph -->
@prefix : <http://www.example.org/elepod#> .
@prefix persona: <http://mee.foundation/ontologies/persona#> .
@prefix cco: <https://w3id.org/cco-domains/cco/> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .

:Dave rdf:type owl:NamedIndividual ,
               persona:Person ;
    rdfs:label "Dave"@en ;

    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → GivenName (ContactInfoShape)
        rdf:type cco:ent00000002 ;
        <https://w3id.org/cco-domains/cco/ont00001765> "Dave"
    ] ;

    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → OrganizationName
        rdf:type cco:ent00000047 ;
        <https://w3id.org/cco-domains/cco/ont00001765> "Butte County Office of Education"
    ] ;

    <https://w3id.org/cco-domains/cco/ont00001917> [  # described by → Person Note
        rdf:type cco:ent00000048 ;
        <https://w3id.org/cco-domains/cco/ont00001765> "Shirt size: L; shoe size: 11"
    ] .
```

<a id="graph-150"></a>
### Graph 150

#### Overview

This graph captures Dave's record of Alice, transmitted from Dave's own instance of the app to Alice's over the PDN: his entry in Alice's member form. It is the self-by-other counterpart of Alice's own member entry (graph 21), and carries her given name, required by the `ContactInfoShape` the pod's category template names as `pod:memberShape`, a note of her ring size, and her job title. The job title conflicts with Alice's own claim: Dave gives Senior Software Engineer, while Alice's own entry says Software Engineer. Job title is a single-valued field, so Alice's member form shows the two values side by side. Dave is the claimant and Alice the subject.

#### Graph

```turtle
<!-- databook:id: alice-family-dave-graph -->
<!-- databook:graph: http://www.example.org/elepod/graphs/graph-150#graph -->
@prefix : <http://www.example.org/elepod#> .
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

    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → JobTitle
        rdf:type persona:JobTitle ;
        <https://w3id.org/cco-domains/cco/ont00001765> "Senior Software Engineer"
    ] ;

    <https://w3id.org/cco-domains/cco/ont00001917> [  # described by → Person Note
        rdf:type cco:ent00000048 ;
        <https://w3id.org/cco-domains/cco/ont00001765> "Ring size: 6"
    ] .
```
