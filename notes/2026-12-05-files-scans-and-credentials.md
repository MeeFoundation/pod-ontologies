# Files, Scans and Credentials

*Elepod pod ontology — concept summary, 2026-12-05*

## The question

Every fact in a pod is a claim: a `pod:CGraph` carries one `pod:claimant`, and everything in that graph is that party's assertion. A file brought into a pod is one of two things. Either some party stands behind it, as Alice stands behind a scan of her own birth certificate, or it is an unclaimed item the pod's members simply share. A second question sits on top of the first. A government document reaches a pod in two ways: as paper only, which the user scans and the app reads, or as a signed verifiable credential issued beside a paper copy. The record, the paper, the scan and the credential need linking in a way that says which of them is authoritative.

## What was decided

### Files and attachments

| | File | Attachment |
|---|---|---|
| How it is held | a `sources:SourceItem` asserted in a `pod:CGraph`'s own content (a `pod:MemberGraph` or a `pod:FormGraph`) | `pod:attachment` on `pod:Pod` |
| Claimant | the graph's `pod:claimant` | none |
| Who receives it | whoever holds the graph it is asserted in | every member of the pod |
| Shown in | the Files area, each file with its claimant | the Attachments area |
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

## Open points

Tracked in [open-items.md](open-items.md#files-and-attachments): how to choose a file or an attachment for a loose file, the two scaffolding folder names, how a note's block link to either is scoped, a tool's backing blobs, typed source records for attachments, and where a paper original is kept.

## Where it is documented

- `pod.ttl`: `pod:CGraph` (a graph's files) and `pod:attachment`; `shacl/pod-shacl.ttl`'s `:PodShape`.
- `other/sources.ttl`: the carrier pattern and `sources:authoritativeSource`; `other/shacl/sources-shacl.ttl`'s `:AuthoritativeSourceShape`, now run in every pod's pod pass by `helpers/validate.py`.
- `other/identity-documents.ttl`, `other/marriages.ttl`, `persona.ttl` (`p:PhysicalCard`).
- `README.md`: Files and Attachments, Graphs, Pod Properties; `other-ontologies.md`: Records, Paper Originals, Scans and Credentials; `app-behavior.md`: the Files area and credential storage.
- `pod-databook.md`'s Files section; `integrity.md`: YAML-12, PNG-3, PNG-4, PNG-10.
- `example.md`, and the diagrams `images/pod-ontology/pod.png`, `images/pod-ontology/graph.png` and `images/folder-mapping.png`.
