---
id: http://www.example.org/tpod/pods/pod-15
title: "Appointment"
type: pod-databook
version: 2.5.0
created: 2026-07-10
description: >
  Pod DataBook for the "Appointment" pod (category tag: podcat:MedicalAppointment; user tag: "Sophia"). It sits in Alice's pod space for Sophia; Dave places it in a space of his own. It is a two-member pod with two members about :Dave and :Self and one tool graph about :Sophia_Walker, Alice and Dave's daughter.
tpod:
  categoryTag:
    - "podcat:MedicalAppointment"
  space:
    id: "http://www.example.org/tpod/spaces/space-1"
    name: "Sophia Walker"
    root: "podcat:Person"
    subject: ":Sophia_Walker"
  creator: ":Self"
  owner: ":Self"
  userTag:
    - "Sophia"
  member:
    - id: "http://www.example.org/tpod/graphs/graph-28"
      claimant: ":Dave"
      subject: ":Dave"
      shape: "pshapes:ContactInfoShape"
    - id: "http://www.example.org/tpod/graphs/graph-30"
      claimant: ":Self"
      subject: ":Self"
      shape: "pshapes:ContactInfoShape"
  tool:
    - id: "http://www.example.org/tpod/tools/tool-23"
      type: "form"
      formTopic: ":Sophia_Walker"
      graph:
        - id: "http://www.example.org/tpod/graphs/graph-26"
          claimant: ":Self"
          shape:
            - "medshapes:CareSummaryShape"
            - "medshapes:AppointmentShape"
---

## Graphs

<a id="graph-26"></a>
### Graph 26

#### Overview

This graph captures Alice's shared care summary for their daughter, Sophia Walker — what both parents need in order to look after her and arrange her medical appointments — together with her next appointment. Alice maintains this record on her own instance of the app and syncs it to Dave's over the PDN so both parents can coordinate Sophia's care. Because each graph's named graph must be self-contained for p2p sync to work, the claims about Sophia and about her primary care physician, Dr. Jane Starostina, are copied directly into this graph rather than merely linked — Alice already holds Dr. Jane's information in her own instance, so it is Alice's own app that copies it over. Sophia's two medications are structured `med:Medication` entries — the same model Ginger's medications use — each citing its active ingredient by ChEBI class (albuterol, cetirizine) and its dose and schedule by CCO and DrOn terms; her allergy and history stay free text. The insurer and the preferred pharmacy are each a `mention:OrganizationMention` carrying the name as written and nothing more, since neither is an organization Alice keeps track of. The `med:Appointment` records her annual checkup with Dr. Starostina. Validated by `medshapes:CareSummaryShape` and `medshapes:AppointmentShape`, the two shapes on the form `podcat:MedicalAppointment` declares. Alice is the claimant.

#### Graph

```turtle
<!-- databook:id: alice-sophia-medical-appointment-graph -->
<!-- databook:graph: http://www.example.org/tpod/graphs/graph-26#graph -->
@prefix : <http://www.example.org/tpod#> .
@prefix persona: <http://mee.foundation/ontologies/persona#> .
@prefix cco: <https://w3id.org/cco-domains/cco/> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix med: <http://mee.foundation/ontologies/medical#> .
@prefix obo: <http://purl.obolibrary.org/obo/> .
@prefix mention: <http://mee.foundation/ontologies/mention#> .

# ── Copied third-party individuals (self-containment for p2p sync) ──────────

:Sophia_Walker rdf:type owl:NamedIndividual ,
               persona:Person ;
    rdfs:label "Sophia Walker"@en ;

    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → GivenName
        rdf:type cco:ent00000002 ;  # GivenName
        <https://w3id.org/cco-domains/cco/ont00001765> "Sophia"
    ] ;

    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → FamilyName
        rdf:type cco:ent00000004 ;  # FamilyName
        <https://w3id.org/cco-domains/cco/ont00001765> "Walker"
    ] .

:Jane_Starostina rdf:type owl:NamedIndividual ,
               persona:Person ;
    rdfs:label "Jane Starostina"@en ;

    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → GivenName
        rdf:type cco:ent00000002 ;  # GivenName
        <https://w3id.org/cco-domains/cco/ont00001765> "Jane"
    ] ;

    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → FamilyName
        rdf:type cco:ent00000004 ;  # FamilyName
        <https://w3id.org/cco-domains/cco/ont00001765> "Starostina"
    ] ;

    <https://w3id.org/cco-domains/cco/ont00001917> [  # described by → Person Note
        rdf:type cco:ent00000048 ;
        <https://w3id.org/cco-domains/cco/ont00001765> "Sophia Walker's primary care physician"
    ] .

# ── The shared care summary ──────────────────────────────────────────────────

:Sophia_Care_Summary rdf:type owl:NamedIndividual ,
               med:CareSummary ;
    rdfs:label "Sophia Walker's Care Summary"@en ;
    rdfs:comment "What Alice and Dave share to look after Sophia and arrange her medical appointments."@en ;

    med:forPatient :Sophia_Walker ;
    med:hasPrimaryCarePhysician [
        rdf:type mention:PersonMention ;
        mention:nameAsWritten "Dr. Jane Starostina" ;
        mention:person :Jane_Starostina   # confirmed by Alice
    ] ;

    med:hasMedication :Sophia_Medication_Albuterol ,
                      :Sophia_Medication_Cetirizine ;

    med:allergy "Penicillin" ;

    med:medicalHistoryNote "Mild persistent asthma; seasonal allergies." ;

    med:insurer [
        rdf:type mention:OrganizationMention ;
        mention:nameAsWritten "Acme Health Plan (BlueShield of California)"
    ] ;
    med:insurancePolicyNumber "XZC-884210773" ;

    med:preferredPharmacy [
        rdf:type mention:OrganizationMention ;
        mention:nameAsWritten "CVS Pharmacy, 123 Main St, Paradise, CA"
    ] .

# ── Medications ──────────────────────────────────────────────────────────────

:Sophia_Medication_Albuterol rdf:type owl:NamedIndividual ,
               med:Medication ;
    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → Designative Name
        rdf:type <https://w3id.org/cco-domains/cco/ont00000003> ;
        <https://w3id.org/cco-domains/cco/ont00001765> "Albuterol inhaler"
    ] ;
    med:hasActiveIngredient obo:CHEBI_2549 ;  # albuterol
    med:hasDosageAmount :Sophia_Medication_Albuterol_Dosage ;
    med:hasAdministration :Sophia_Medication_Albuterol_Administration .

:Sophia_Medication_Albuterol_Dosage rdf:type owl:NamedIndividual ,
               med:DosageAmount ;
    rdfs:comment "2 puffs — a count of inhaler actuations, not a measured quantity, so no measurement unit."@en .

:Sophia_Medication_Albuterol_Dosage_Bearer rdf:type owl:NamedIndividual ,
               cco:ont00000253 ;                 # Information Bearing Entity
    obo:BFO_0000101 :Sophia_Medication_Albuterol_Dosage ;  # is carrier of
    cco:ont00001773 2 .                          # has integer value

:Sophia_Medication_Albuterol_Administration rdf:type owl:NamedIndividual ,
               med:MedicationAdministration ;
    med:medicationFrequencyPerDay "as needed" ;
    obo:BFO_0000199 :Sophia_Medication_Albuterol_Interval .  # occupies temporal region

:Sophia_Medication_Albuterol_Interval rdf:type owl:NamedIndividual ,
               obo:BFO_0000038 ;                 # one-dimensional temporal region
    cco:ent00000017 "2024-09-03"^^xsd:date .   # has start date — no end date: ongoing

:Sophia_Medication_Cetirizine rdf:type owl:NamedIndividual ,
               med:Medication ;
    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → Designative Name
        rdf:type <https://w3id.org/cco-domains/cco/ont00000003> ;
        <https://w3id.org/cco-domains/cco/ont00001765> "Cetirizine"
    ] ;
    med:hasActiveIngredient obo:CHEBI_3561 ;  # cetirizine
    med:hasDosageAmount :Sophia_Medication_Cetirizine_Dosage ;
    med:hasAdministration :Sophia_Medication_Cetirizine_Administration .

:Sophia_Medication_Cetirizine_Dosage rdf:type owl:NamedIndividual ,
               med:DosageAmount ;
    rdfs:comment "5 mg — a measured quantity, so it carries a CCO measurement unit."@en .

:Sophia_Medication_Cetirizine_Dosage_Bearer rdf:type owl:NamedIndividual ,
               cco:ont00000253 ;                 # Information Bearing Entity
    obo:BFO_0000101 :Sophia_Medication_Cetirizine_Dosage ;  # is carrier of
    cco:ont00001769 "5.0"^^xsd:decimal ;         # has decimal value
    cco:ont00001863 cco:ont00001413 .            # uses measurement unit → Milligram Measurement Unit

:Sophia_Medication_Cetirizine_Administration rdf:type owl:NamedIndividual ,
               med:MedicationAdministration ;
    med:medicationFrequencyPerDay "1" ;
    obo:BFO_0000199 :Sophia_Medication_Cetirizine_Interval .  # occupies temporal region

:Sophia_Medication_Cetirizine_Interval rdf:type owl:NamedIndividual ,
               obo:BFO_0000038 ;                 # one-dimensional temporal region
    cco:ent00000017 "2025-04-01"^^xsd:date .   # has start date — no end date: ongoing

# ── Sophia's next appointment ────────────────────────────────────────────────

:Sophia_Checkup_2027 rdf:type owl:NamedIndividual ,
               med:Appointment ;
    rdfs:label "Sophia's annual checkup"@en ;
    med:forPatient :Sophia_Walker ;
    med:withProvider :Jane_Starostina ;
    med:appointmentTime "2027-01-14T09:30:00-08:00"^^xsd:dateTime ;
    med:appointmentReason "Annual checkup and asthma review" .
```

<a id="graph-28"></a>
### Graph 28

#### Overview

This graph captures Dave's own self-claimed persona and contact info, shared directly from his own instance of the app to Alice's over the PDN — his given name already satisfies the `ContactInfoShape` the pod's category template names as `pod:memberShape`; the organization name below is optional extra detail, not what the shape actually requires. This pod's two members are Alice and Dave (its derived subject, `:Sophia_Walker` (from its sole tool's `formTopic`), is a third party the pod is *about*, not one of its members) — this graph and its counterpart (graph 30, Alice's own self-claimed contact info) together represent those two members, alongside graph 26 (Alice's care summary for Sophia and her next appointment). Dave is the claimant.

#### Graph

```turtle
<!-- databook:id: dave-self-graph -->
<!-- databook:graph: http://www.example.org/tpod/graphs/graph-28#graph -->
@prefix : <http://www.example.org/tpod#> .
@prefix persona: <http://mee.foundation/ontologies/persona#> .
@prefix cco: <https://w3id.org/cco-domains/cco/> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .

:Dave rdf:type owl:NamedIndividual ,
               persona:Person ;
    rdfs:label "Dave"@en ;

    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → GivenName
        rdf:type cco:ent00000002 ;  # GivenName
        <https://w3id.org/cco-domains/cco/ont00001765> "Dave"
    ] ;

    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → FamilyName
        rdf:type cco:ent00000004 ;  # FamilyName
        <https://w3id.org/cco-domains/cco/ont00001765> "Walker"
    ] ;

    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → Phone
        rdf:type cco:ent00000023 ;
        <https://w3id.org/cco-domains/cco/ont00001765> "+19165550198"
    ] ;

    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → OrganizationName (ContactInfoShape)
        rdf:type cco:ent00000047 ;
        <https://w3id.org/cco-domains/cco/ont00001765> "Self-Employed"
    ] ;

    <https://w3id.org/cco-domains/cco/ont00001917> [  # described by → Person Note
        rdf:type cco:ent00000048 ;
        <https://w3id.org/cco-domains/cco/ont00001765> "Usually available weekday evenings and weekends for Sophia's appointments."
    ] .
```

<a id="graph-30"></a>
### Graph 30

#### Overview

This graph captures Alice Walker's own self-claimed contact info, kept in this pod so Dave can reach her while coordinating Sophia's medical appointments, plus her given name, which is what actually satisfies the `ContactInfoShape` the pod's category template names as `pod:memberShape` — the organization name below is optional extra detail, not a requirement. This pod's two members are Alice and Dave (its derived subject, `:Sophia_Walker` (from its sole tool's `formTopic`), is a third party the pod is *about*, not one of its members) — this graph and its counterpart (graph 28, Dave's own self-claimed persona) together represent those two members, alongside graph 26 (Alice's care summary for Sophia and her next appointment). Alice is the claimant.

#### Graph

```turtle
<!-- databook:id: alice-self-graph -->
<!-- databook:graph: http://www.example.org/tpod/graphs/graph-30#graph -->
@prefix : <http://www.example.org/tpod#> .
@prefix cco: <https://w3id.org/cco-domains/cco/> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix persona: <http://mee.foundation/ontologies/persona#> .

:Self rdf:type owl:NamedIndividual ,
               persona:Person .

:Self <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → GivenName (ContactInfoShape)
        rdf:type cco:ent00000002 ;
        <https://w3id.org/cco-domains/cco/ont00001765> "Alice"
    ] ;

    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → Phone
        rdf:type cco:ent00000023 ;
        <https://w3id.org/cco-domains/cco/ont00001765> "+15108149999"
    ] ;

    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → OrganizationName (ContactInfoShape)
        rdf:type cco:ent00000047 ;
        <https://w3id.org/cco-domains/cco/ont00001765> "Acme"
    ] ;

    <https://w3id.org/cco-domains/cco/ont00001917> [  # described by → Person Note
        rdf:type cco:ent00000048 ;
        <https://w3id.org/cco-domains/cco/ont00001765> "Best reached by text for scheduling Sophia's appointments."
    ] .
```
