# File-valued Claims vs. Attachments

*Elepod pod ontology — concept summary, 2026-12-05*

## The question

Every fact in a pod is a claim: a `pod:CGraph` carries one `pod:claimant`, and everything in that graph is that party's assertion. A file brought into a pod is one of two things. It is either something a party stands behind — an image of Alice's driver's license is a claim Alice makes — or an unclaimed item the pod's members simply share. One mechanism cannot say both, so a pod has two.

## What was decided

| | File | Attachment |
|---|---|---|
| Property | `pod:file` on a `pod:CGraph` (a `pod:MemberGraph` or a `pod:FormGraph`) | `pod:attachment` on `pod:Pod` |
| Claimant | the graph's `pod:claimant` | none |
| Who receives it | whoever holds the graph it is a value in | every member of the pod |
| Shown in | the Files area, each file with its claimant | the Attachments area |
| Immutable | yes: a correction is a new item | yes: a correction is a new item |
| Range | `sources:SourceItem` | `sources:SourceItem` |

- **A file is a claim.** The graph's `pod:claimant` is the file's claimant, so no attribution property of its own exists. A file about a form's topic sits in that tool's `pod:FormGraph`; a file in a pod with no form tool sits in the claimant's `pod:MemberGraph`.
- **An attachment is not.** It has no claimant, belongs to the pod as a whole, and reaches every member alike. Any member adds one; an owner may delete any.
- **Visibility follows the graph for a file and the pod for an attachment.**
- **Third-party artifacts are claims.** An age credential a provider issues is a file value in a graph claimed by that provider, an organization or the `s:ServiceProvider`'s `s:providedBy` organization; the holding member's copy is a file value in a graph the member claims. The payload stays an opaque, immutable file addressed by its content hash, so its signature still verifies.
- **In the scaffolding,** each `tpod.member[]` and `tpod.tool[].graph[]` entry carries an optional `file:` list of file names beside `claimant:`. Those files sit flat in `_pod-files`, which is also the marker that makes the folder a pod, with a `.gitkeep` when empty; every file is listed by exactly one graph and every listed name exists. A pod's attachments sit flat in `_attachment-files`, present only when the pod has attachments, with no list anywhere: the folder stands for `pod:attachment`. At runtime there are no folders and no lists.

## Test cases

| Case | Under the model |
|---|---|
| An image or scan of an identity document Alice holds (a birth certificate, driver's license or marriage certificate) | A file value in that document's form graph, claimed by Alice |
| The age credential PRIVO issued, and Alice's copy presented to Facenook | A file value in a graph claimed by PRIVO Inc.; Alice's copy a file value in a graph she claims |
| A document shared with a pod's members that nobody is asserting | An attachment |
| A loose scan in a pod with only a note, which its owner stands behind | A file value in the claimant's `pod:MemberGraph` |

## The example

Three identity-document form graphs each carry a sample file as Alice's claim, beside the record's own values. Each file sits in its pod's `_pod-files` folder, listed by the form graph's `file:` entry:

| Pod | Form graph | Typed | File |
|---|---|---|---|
| Birth Certificate | graph 78 | `idoc:BirthCertificate` | `birth-certificate.pdf`, a scan of the certificate |
| Drivers License | graph 79 | `idoc:DriversLicense` | `drivers-license-front.png`, an image of the card's front |
| Marriage License | graph 115 | `marriages:MarriageRecord` | `marriage-certificate.pdf`, a scan of the certificate |

The record's values and the image of the paper come from the same claimant, and they travel together, so a member who receives the graph receives both. The files carry fictional sample data. The Passport pod (graph 81) carries no file, though a scan of the passport would go there the same way.

The age credential shows a file claimed by a third party. In the PRIVO pod it is a file of graph 103, PRIVO's own member graph, claimed by PRIVO Inc. In the Facenook pod, Alice's copy, the one she presented, is a file of graph 106, her own form graph. Both are `privo-age-credential.json`.

Fred Flintstone's pod carries both kinds: `file 1.md` and `file 2.md` are files of graph 29, Alice's member graph, and `attachment 1.md` and `attachment 2.md` are attachments. Sophia's Appointment pod (`sophia-insurance-card.png`) and the Boston Hub Society pod (the completed directory form PDF) each carry one attachment, which no graph claims.

## Open points

Five questions remain undecided: how to choose a file or an attachment for a loose file, the two scaffolding folder names, how a note's block link to either is scoped, a tool's backing blobs, and typed source records in the examples. They are tracked in [open-items.md](open-items.md#files-and-attachments).

## Where it is documented

- `pod.ttl`: `pod:attachment` on `pod:Pod` and `pod:file` on `pod:CGraph`, both with range `sources:SourceItem`; `shacl/pod-shacl.ttl`'s `:PodShape` and `:CGraphShape`.
- `README.md`: Files and Attachments, the theory in one place; Pod Properties (`pod:attachment`), Graphs (`pod:file`), and the Attachments and Files areas; `app-behavior.md` for who may add and delete each.
- `pod-databook.md`'s Files section: the `file:` list on graph entries, and the `_pod-files` and `_attachment-files` folders.
- `integrity.md`: YAML-12 (file lists match `_pod-files`), FS-5 (folder layout), PNG-3, PNG-4 and PNG-10.
- `example.md`, and the diagrams `images/pod-ontology/pod.png`, `images/pod-ontology/graph.png` and `images/folder-mapping.png`.
