# Credentials, Their Carriers, and the Authoritative Source

*Elepod pod ontology — concept summary, 2026-12-05*

## The question

A credential such as a driver's license, a passport, a birth certificate or a marriage license reaches a person in more than one form: a signed verifiable credential from the issuer, a paper or plastic original, and a scan or photo of that paper. Putting attachments aside, this work set out a rigorous way to think about all of them together: what the credential itself is, as distinct from the things that carry it; how a scan relates to the paper it pictures; and which form is the authoritative source when they disagree. Sometimes it is the paper, because there is nothing else, and sometimes the issuer's credential, because its signature can be checked. The answer is defined in README.md, set out in full in other-ontologies.md, and followed throughout example.md.

## What was decided

### Files and attachments

| | File | Attachment |
|---|---|---|
| How it is held | a `sources:SourceItem` asserted in a `pod:CGraph`'s own content (a `pod:MemberGraph` or a `pod:FormGraph`) | `pod:attachment` on `pod:Pod` |
| Claimant | the graph's `pod:claimant` | none |
| Who receives it | whoever holds the graph it is asserted in | every member of the pod |
| Shown in | the Files area | the Attachments area |
| Immutable | yes: a correction is a new item | yes: a correction is a new item |

- **A file is a source item asserted in a graph.** No property lists a graph's files: asserting the item there is what makes it one, so a graph and its list of files can never disagree. There is no `pod:file` property. The graph's `pod:claimant` is the file's claimant. A file about a form's topic is asserted in that tool's `pod:FormGraph`; a file in a pod with no form tool in the claimant's `pod:MemberGraph`.
- **An attachment is not a claim.** It has no claimant, belongs to the pod as a whole, and reaches every member alike. Any member adds one; an owner may delete any.
- **Third-party artifacts are claims.** An age credential a provider issues is a file in a graph claimed by that provider, an organization or the `s:ServiceProvider`'s `s:providedBy` organization; the holding member's copy is a file in a graph the member claims. The payload stays an opaque, immutable file addressed by its content hash, so its signature still verifies.

### Records, paper originals, scans and credentials

The record is a CCO Descriptive Information Content Entity (`idoc:IdentityDocument` and `marriages:MarriageRecord` are now subclasses of `cco:ont00000853`): the set of claims, which BFO lets many artifacts carry at once.

| Node | Typed as | Linked by |
|---|---|---|
| Record | Descriptive ICE | `sources:derivedBy` → its extraction; `sources:authoritativeSource` → one of its carriers |
| Paper original or card | `p:PhysicalCard` (now an Information Bearing Artifact) or a CCO Certificate (`cco:ont00000189`) | `is carrier of` (`BFO_0000101`) → the record |
| Verifiable credential file | `sources:Document` | `is carrier of` → the record |
| Scan or photo of the paper | `sources:Image` or `sources:Document` | `is carrier of` → a Representational ICE (`cco:ont00001069`) that `represents` (`cco:ont00001938`) the paper |

- **Paper is authoritative** when the person has only paper. The app reads the record off the scan (`"ocr"`), or the person types it in (`"manual"`); the record's `sources:authoritativeSource` is the paper.
- **The credential is authoritative** when an authority issues one beside a paper copy. The credential file is kept bit for bit, the app parses the record from it (`"parser"`), and the record's `sources:authoritativeSource` is the credential; the paper copy and its scan only corroborate.
- **The paper is its own individual**, so that facts about the object, such as where it is kept, have somewhere to go.
- **A scan never carries the record.** It carries a picture of the paper.
- `sources:authoritativeSource` is the one new term. `p:hasImageScan`, a URI literal on a card, is gone; the carrier pattern replaces it.

## Test cases

| Case | Under the model |
|---|---|
| A paper birth certificate, scanned and read by OCR | Paper carries the record and is authoritative; scan is a file representing the paper; `ocr` extraction from the scan |
| A driver's license issued as a VC and a plastic card, with a photo of the card | VC and card both carry the record; VC is authoritative; `parser` extraction from the VC; photo represents the card |
| The age credential PRIVO issued, and Alice's copy presented to Facenook | A file in a graph claimed by PRIVO Inc.; Alice's copy a file in a graph she claims |
| A document shared with a pod's members that nobody is asserting | An attachment |
| A loose scan in a pod with only a note, which its owner stands behind | A file asserted in the claimant's `pod:MemberGraph` |

## The example

| Pod | Form graph | Case | Carriers | Authoritative | Files |
|---|---|---|---|---|---|
| Birth Certificate | graph 78 | paper | `:Alice_BirthCertificate_Paper` | the paper | `birth-certificate.pdf`, a scan, read by OCR |
| Drivers License | graph 79 | credential | `:Alice_DL_Credential`, `:Alice_DriversLicense_Card` | the credential | `ca-dmv-license-credential.json`, parsed; `drivers-license-front.png`, a photo of the card |
| Marriage License | graph 115 | paper | `:Alice_Dave_Marriage_Certified_Copy` | the certified copy | `marriage-certificate.pdf`, a scan, typed in by hand |

The driver's license card is the same individual the Things pod (graph 22) puts in Alice's wallet: graph 22 says where the card is kept, graph 79 what it carries. Every file in the example pods is now a typed source item in its graph: also PRIVO's credential (graph 103), Alice's copy of it (graph 106), and Fred's `file 1.md` and `file 2.md` (graph 29). Attachments are still named only by their folder.

### Graph 79, the driver's license

[Graph 79](<../example/pod-spaces/Alice Walker (default)/Drivers License/Drivers License.databook.md#graph-79>) shows every part of the pattern at once. The California DMV issued Alice's license twice over, as a signed verifiable credential and as a plastic card, and she also photographed the card.

<p align="center"><img src="../example/graphs/images/graph-79.png" alt="Graph 79: Alice's driver's license, its credential, card and photo"></p>

Reading the diagram:

- **The record** is `:Alice_CA_DriversLicense` (center), typed `idoc:DriversLicense`. Its values — name, date of birth, license number, expiry, issuing jurisdiction, portrait photo — hang below it.
- **Two carriers** point at the record with `isCarrierOf`: the credential file `:Alice_DL_Credential` (lower right), a `sources:Document`, and the plastic card `:Alice_DriversLicense_Card` (above the record), a `p:PhysicalDriversLicense`.
- **The photo** `:Alice_DL_Front_Image` (top), a `sources:Image`, does not point at the record. It `isCarrierOf` a Representational ICE (the diamond), which `represents` the card.
- **Provenance:** the record's `derivedBy` leads to `:Alice_DL_Extraction`, whose `extractedFrom` is the credential and whose `extractionMethod` is `parser`.
- **Authority:** the record's `authoritativeSource` is the credential, because its signature can be checked. The card and the photo corroborate it but decide nothing.

The core of it in Turtle:

```turtle
:Alice_CA_DriversLicense
    sources:derivedBy :Alice_DL_Extraction ;
    sources:authoritativeSource :Alice_DL_Credential .

:Alice_DL_Credential a sources:Document ;
    sources:fileName "ca-dmv-license-credential.json" ;
    <http://purl.obolibrary.org/obo/BFO_0000101> :Alice_CA_DriversLicense .   # is carrier of

:Alice_DriversLicense_Card a persona:PhysicalDriversLicense ;
    <http://purl.obolibrary.org/obo/BFO_0000101> :Alice_CA_DriversLicense .   # is carrier of

:Alice_DL_Front_Image a sources:Image ;
    sources:fileName "drivers-license-front.png" ;
    <http://purl.obolibrary.org/obo/BFO_0000101> [                            # is carrier of
        a cco:ont00001069 ;                                                    # Representational ICE
        cco:ont00001938 :Alice_DriversLicense_Card                            # represents
    ] .

:Alice_DL_Extraction a sources:Extraction ;
    sources:extractedFrom :Alice_DL_Credential ;
    sources:extractionMethod "parser" .
```

### Where the paper is kept

Because the paper is its own individual, where it is physically kept can be said about it, and the example does so for one paper original. Alice keeps the certified copy of her marriage license and certificate, the authoritative carrier of [graph 115](<../example/pod-spaces/Alice Walker (default)/Marriage License/Marriage License.databook.md#graph-115>)'s record, in her vault in the attic of her home. No new term is needed. BFO's `located in` (`BFO_0000171`) holds between two independent continuants when the first is inside the second, and each place in the chain is an individual of its own, typed with a class the vendored CCO and BFO files already supply:

| Individual | Typed as | Located in |
|---|---|---|
| `:Alice_Dave_Marriage_Certified_Copy` | CCO Certificate (`cco:ont00000189`) | `:Alice_Home_Vault` |
| `:Alice_Home_Vault` | CCO Container (`cco:ont00000020`) | `:Alice_Home_Attic` |
| `:Alice_Home_Attic` | BFO Site (`BFO_0000029`) | `:Alice_Home` |
| `:Alice_Home` | CCO Residential Facility (`cco:ont00000410`) | — |

```turtle
:Alice_Dave_Marriage_Certified_Copy
    <http://purl.obolibrary.org/obo/BFO_0000171> :Alice_Home_Vault .   # located in

:Alice_Home_Vault a cco:ont00000020 ;                                   # Container
    <http://purl.obolibrary.org/obo/BFO_0000171> :Alice_Home_Attic .

:Alice_Home_Attic a <http://purl.obolibrary.org/obo/BFO_0000029> ;      # Site
    <http://purl.obolibrary.org/obo/BFO_0000171> :Alice_Home .

:Alice_Home a cco:ont00000410 .                                          # Residential Facility
```

- **`located in`, not `continuant part of`.** A paper kept in a vault is not part of the vault, and the vault is not part of the attic, which is a space rather than an object. *Part of* is for a thing that makes up another.
- **The attic is a Site.** A Site is BFO's immaterial independent continuant, a three-dimensional space bounded by material things, which is what a room or an attic is.
- **The house is a facility, not the residence record.** `:Alice_Home` is the building. Graph 83's `residences:Residence` is an address designation recording when she lived at an address. The two are not linked.
- **The location is part of the record's graph.** It sits in graph 115 beside the carrier it describes, so it travels with that graph and Alice is its claimant like every other value there.
- **Nothing is enforced.** No shape requires or constrains a carrier's location. It is optional, and the app records it only when the user says where something is kept.

## The carrier pattern

### Three kinds of thing

The pattern is BFO's standard information-entity pattern, applied without change. It keeps apart three kinds of thing that ordinary speech calls "the driver's license":

- **The content**: what the license says, its set of claims. In BFO this is a *generically dependent continuant*: it depends on some bearer to exist, but on no particular one, so the same content can be borne by many bearers at once and survives the loss of any one of them. CCO calls it an Information Content Entity. The record is a *Descriptive* ICE (`cco:ont00000853`), since it describes a person. `idoc:IdentityDocument` and `marriages:MarriageRecord` are now subclasses of it, which is what the existing comment on `idoc:DriversLicense` ("this class models the identity data the license claims") already meant.
- **A bearer**: a thing the content is written on. CCO calls it an Information Bearing Artifact (`cco:ont00000798`). The plastic card is one (`p:PhysicalCard`, now a subclass of it), and so is a paper certificate (CCO's own Certificate, `cco:ont00000189`). A file is one too: `sources:SourceItem` was already a subclass.
- **The link** between them is BFO's `is carrier of` (`BFO_0000101`), defined as "*c* generically depends on *b*".

Given that, a verifiable credential is just another bearer of the same content. The card and the credential each carry the license, as two printed copies of a book each carry its text. Nothing new is needed to say so.

### Why a scan is different

A scan is a bearer too, but not of the license's content. Its pixels are a picture of the card, and what a picture carries is content *about* the thing photographed. CCO has a relation for exactly this: `represents` (`cco:ont00001938`). It holds between a Representational ICE (`cco:ont00001069`) and the entity it is about "in virtue of there existing an isomorphism between characteristics of [its carrier] and [the entity]", and CCO's own scope note names "encoding processes for images". So a scan is carrier of a Representational ICE that represents the paper or card, written as a blank node because nothing else refers to it.

Two things follow:

- **A scan never carries the record.** Text read off a scan is evidence of what the paper says, not the paper's content itself. That is why the scan is linked to the record only through an extraction (`sources:extractedFrom`), never by `is carrier of`.
- **The paper has to be an individual of its own.** The scan's picture must represent *something*, and that something is the physical object. Modeling it also gives facts about the object somewhere to go: the wallet a card sits in, by `continuant part of`, or the vault a paper is kept in, by `located in` (see [Where the paper is kept](#where-the-paper-is-kept)).

### Provenance and authority are separate questions

Two different questions get asked of a record, and each has its own property:

| Question | Property | Points at |
|---|---|---|
| What were these values read from, how, by whom and when? | `sources:derivedBy` → `sources:Extraction` (`extractedFrom`, `extractionMethod`, `extractedBy`, `extractedAt`, `confidence`) | the scan or the credential the values came from |
| If the carriers disagree, or the record disagrees with them, which one wins? | `sources:authoritativeSource` | one of the record's own carriers |

They usually agree but need not. A record might be OCR'd from a scan of a paper copy while the issuer's signed credential is still the authority. Both properties point from the record outward, so an existing record can gain provenance or authority without any file, which is immutable, ever changing.

The authority rule follows from what can be checked. A credential's signature can be verified, so when an issuer provides one it outranks paper. When there is only paper, the paper is the original, and the scan of it is only the app's evidence of it.

### What is enforced

`:AuthoritativeSourceShape` in `other/shacl/sources-shacl.ttl` checks two things:

- **At most one authoritative source, and it must be an IRI** (`sh:maxCount 1`).
- **The authoritative source must be carrier of the record that names it.** This is a SPARQL constraint, because core SHACL cannot compare two paths. It is what makes naming a scan as the authoritative source an error: a scan carries only a picture, so it is never carrier of the record.

`helpers/validate.py` now runs the sources shapes in every pod's pod pass, and loads `other/sources.ttl` into the base ontologies so that `sh:class sources:SourceItem` resolves through the four concrete subclasses.

## Changes to `other/sources.ttl` (1.1.9 → 1.2.0)

- **New property `sources:authoritativeSource`.** An `owl:ObjectProperty` with range CCO's Information Bearing Artifact (`cco:ont00000798`), referenced by name, so that one property covers both a paper original or card and a file. It deliberately has no `rdfs:domain`, for the reason `sources:derivedBy` has none: any record class may carry it. At most one value, enforced in the shapes.
- **Ontology header:**
  - The opening paragraph now names three things the file provides: the source item, the extraction, and the authoritative source.
  - The sentence making `sources:SourceItem` the range of `pod:attachment` and `pod:file` is replaced. A source item is now a graph's file when it is asserted in that graph, or an attachment when the pod links it by `pod:attachment`.
  - A new paragraph, "Records, paper originals, scans and credentials", sets out the whole carrier pattern and the authority rule. It is the canonical statement that the comments in `identity-documents.ttl`, `marriages.ttl` and `persona.ttl` point to.
- **`sources:SourceItem` comment:**
  - A credential file is now described as carrier of the record it encodes, and a scan as carrier of a Representational ICE that represents the paper.
  - The immutability passage now says which graph an item is a file of is settled by where it is asserted, so neither that nor its being an attachment is recorded on the item.
- **Unchanged:** the four concrete kinds, every metadata property, and `sources:Extraction` and its properties. The pattern needed only one new term because CCO and BFO already supply every relation it uses.

## Open points

Tracked in [open-items.md](open-items.md#files-and-attachments): how to choose a file or an attachment for a loose file, the two scaffolding folder names, how a note's block link to either is scoped, a tool's backing blobs, and typed source records for attachments.

## Where it is documented

- `pod.ttl`: `pod:CGraph` (a graph's files) and `pod:attachment`; `shacl/pod-shacl.ttl`'s `:PodShape`.
- `other/sources.ttl`: the carrier pattern and `sources:authoritativeSource`; `other/shacl/sources-shacl.ttl`'s `:AuthoritativeSourceShape`, now run in every pod's pod pass by `helpers/validate.py`.
- `other/identity-documents.ttl`, `other/marriages.ttl`, `persona.ttl` (`p:PhysicalCard`).
- `README.md`: Files and Attachments, Graphs, Pod Properties; `other-ontologies.md`: Records, Paper Originals, Scans and Credentials; `app-behavior.md`: the Files area and credential storage.
- `pod-databook.md`'s Files section; `integrity.md`: YAML-12, PNG-3, PNG-4, PNG-10.
- `example.md`, and the diagrams `images/pod-ontology/pod.png`, `images/pod-ontology/graph.png` and `images/folder-mapping.png`.
