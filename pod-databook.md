# Pod DataBook File Format

## Development Scaffolding

**This file specifies an artifact that will not exist once the Elepod app ships, and describes a
filesystem layout that will not exist either.** Elepod persists no data in the user's filesystem at all:
a pod's entire content — everything this document describes, plus the note, the files and the
chat — lives in a protected, app-managed store, encrypted at
rest. See [storage.md](storage.md) for that decision and the reasoning behind it. A running Elepod
produces no folders, no `.databook.md` file, and no files of any kind.

The app does not exist yet, and `example/pod-spaces/` is how this project carries, validates and diagrams
real pod content in the meantime. So the DataBook lives on disk here, as **development
scaffolding**: three helpers read those files (`helpers/validate.py`, `helpers/yaml-to-rdf.py` and
`helpers/extract-all.py` discover them by globbing `*.databook.md`; `helpers/extract-graph.py` and
`helpers/draw.py` take one as an argument), and seventeen of integrity.md's checks do too. When the
app ships, all of that has to move to whatever the app exposes instead.

The scaffolding is not only the file. The folder around it is scaffolding too, and so is everything
in that folder. Every pod is one folder, `example/pod-spaces/<Space>/<Name>/`, inside a folder for the
[pod space](README.md#pod-spaces) it sits in. The space folders mirror the user's flat set of
spaces, and the pod folders inside each mirror that space's flat set of pods: a space folder is not
a pod, and no pod folder sits inside another.

- **A folder stands for a pod, and the reserved `_pod-files` folder directly inside it is
  what marks the folder as one.** This gives the repo a pod/not-a-pod test decidable from a single
  folder's immediate contents — which is what [integrity.md](integrity.md)'s FS-5 relies on. Both
  markers are present here, the folder's and the file's, and FS-5 requires them to agree; that is
  what keeps the scaffolding from drifting away from the pods it represents. At runtime nothing
  marks a pod, because there is no folder to mark.
- **A pod's note is a file named after its folder** (`X.md` inside the folder `X`), the folder-note
  convention PKM tools such as Obsidian use. An empty note has no file: a pod whose note has no
  content simply has no `X.md`. The file is plain Markdown, a stand-in approximating
  what the app's Markdown export of the note would write. At runtime the note is app-internal, kept
  in the app's own working format rather than as Markdown and projected into the pod graph, and has
  no name of its own. The scaffolding carries none of the note's projected triples, a gap in the
  scaffolding only.
- **The member's meta note is a file named `X.meta.md`** beside the note, absent when empty, and
  Markdown for the same reason the note's file is. Every example pod is the copy Alice holds, so a
  `X.meta.md` is always hers: other members' meta notes never reach her copy, and so never appear.
  At runtime the meta note is app-internal, like the note, and projects into the member's own copy
  of the pod graph.
- **A pod's files are the plain files inside its `_pod-files` folder, each named by a source item
  asserted in the graph that claims it** (see [Files](#files)). At runtime they are app-internal,
  like the note, each a `sources:SourceItem` asserted in its graph.
- **A pod's attachments are the plain files inside its optional `_attachment-files` folder,** present
  only in a pod that has attachments and listed nowhere (see [Attachments](#attachments)). Unlike a
  file, an attachment is no party's claim; it belongs to the pod and every member receives it. It is
  not a marker: the pod/not-a-pod test reads `_pod-files` alone. At runtime attachments are
  app-internal, like the note, each a value of `pod:attachment` on the pod.
- **The [Filename Convention](#filename-convention) below is scaffolding-only.** At runtime there is
  no file, so there is no filename, and nothing depends on one.
- **A user's pods are a flat set within each pod space, here and at runtime,** gathered by their tags (see
  [Finding Pods by Tag](app-behavior.md#finding-pods-by-tag) in app-behavior.md). The space folders
  stand for the spaces, which are themselves a flat set; they are not pods.

Everything below therefore describes the repo's filesystem, not a user's. Where this repo's layout
and the model appear to disagree, this document is the one to read; [storage.md](storage.md) draws
the boundary, and every other file in the project describes the model and points back here for the
layout.

## What a Pod DataBook Is

A **pod DataBook** is the file that carries a pod's structured content. It is a
[DataBook](https://github.com/w3c-cg/holon/tree/main/architectures/databook) — a Markdown file with
YAML frontmatter, extension `.databook.md` — sitting directly inside the folder this repo uses to
stand for the pod whose content it carries. See [Pod Contents](app-behavior.md#pod-contents) in
app-behavior.md for what a pod actually holds, and [Development Scaffolding](#development-scaffolding)
above for why it is a folder here and nothing at all at runtime.

One pod DataBook carries three things:

- **document fields** — six YAML keys describing the file itself, above the `pod` block;
- **the `pod` block** — the pod's creator and owners, the member's own tags, and its links to the
  graphs below, whose keys map onto properties defined in `pod.ttl`. See
  [Pod Ontology](README.md#pod-ontology) in README.md for what each property *means*; this
  document says how each is *written*;
- **the body** — one `### Graph NN` section per graph the `pod` block links, each holding that
  graph's own Turtle.

A graph has no file of its own: it lives inside the pod DataBook that links it, as one
`pod.member`/`pod.tool[].graph` entry plus one body section.

**A graph's containing pod is wherever its entry physically lives.** There is no back-pointer
from a graph to the pod that links it — a pod asserts `pod.member` and `pod.tool`, and that is
the only direction the link runs.
Two pods can never share a folder here: a file sitting in it would be ambiguously part of both, and
the marker being a folder of one fixed reserved name, of which a directory can hold only one, makes
that structurally impossible rather than merely forbidden.

**The rest of a pod's content is not in this file.** The DataBook holds the structured content and
the metadata about the pod itself; a pod's unstructured content sits beside it:

- **the note** — the pod's one `pod:Note` tool, carried here as one Markdown file named after the folder (`X.md` inside the folder `X`) rather than as a `pod.tool` entry, shown in
  the app's Note area, and absent when the note is empty. Naming it after its folder is the folder-note convention PKM tools such as
  Obsidian use, which is what lets this repo's example pods be browsed in one. It is Markdown because that
  is what the app's export of a note writes, not because the note is Markdown: a link to another
  pod is written in the export's `[[id|text]]` form, and a link to a block inside the pod has no
  syntax here at all (see [Where the note's format and block links go](#where-the-notes-format-and-block-links-go));
- **the member's meta note** — one Markdown file named `X.meta.md`, absent when the member has
  written nothing in it. It is the holding member's own personal note about the pod and never
  reaches another member;
- **the files** — the plain files inside the folder's own `_pod-files` subfolder, flat. Every pod
  has that subfolder, empty or not. Each file is a claim by one graph, named by the source item
  asserted in that graph's Turtle (see [Files](#files)), so its claimant is that graph's `claimant`;
  a file travels with the graph that holds it;
- **the attachments** — the plain files inside the folder's optional `_attachment-files` subfolder,
  flat, like email attachments. The subfolder is present only when the pod has attachments, and its
  contents are the part of a pod's folder that every member receives. No other subfolder is ever
  another pod (integrity.md's FS-5);
- **the chat** — the pod's optional `pod:Chat` tool, a stream shared by the pod's members, neither a
  `pod.tool` entry nor a file in the folder; like this file's own content, it lives inside the app.

Neither the note, the meta note nor the attachments are named or listed anywhere in the DataBook:
there is no note-filename field and no attachment manifest, the note is found by its name and the
attachments by reading one optional folder, so attaching a file, so that every member gets it, is
just putting it in `_attachment-files`. A file is different, because it is a claim and so belongs
to a graph: a `sources:SourceItem` naming it is asserted in that graph's Turtle (see
[Files](#files)), and adding one to a pod is putting the file in `_pod-files` and asserting its
source item in the graph that claims it. At runtime the same acts are ordinary app operations.
`pod:attachment` is a real
`pod.ttl` property too, its values `sources:SourceItem`s, but the example DataBooks carry none of
its triples: in this scaffolding the `_attachment-files` folder stands for it. `pod:Note` and `pod:Chat` are real
`pod.ttl` tool classes, but no DataBook writes a tool node for either, and nothing writes a triple
recording the note's or the chat's content (README.md's [Tools](README.md#tools)).

This document specifies the DataBook file and the folder this repo wraps it in; for what a pod
holds in the app, see [Pod Contents](app-behavior.md#pod-contents) in app-behavior.md, and for the
boundary between the two, [storage.md](storage.md). For real files, see `example/pod-spaces/` and
[example.md](example.md).

## Why This Format

This is not how the app persists a pod — nothing is persisted as a file at all (see
[storage.md](storage.md)). It is how *this repo* carries one, and two properties are what make the
format the right shape for that job.

**It is human-readable.** A pod DataBook is Markdown with YAML frontmatter, so a pod's content can
be navigated, inspected, and edited with ordinary tools, which is the only way it can be worked on
before there is an app. Maintaining this repo's own example pods in VS Code and Claude Code is the
demonstration: everything the format carries is legible as text, and anything wrong with it is
visible in a diff. That property belongs to the scaffolding rather than to Elepod, and it is worth being
clear about what it does not buy: a format made of ordinary files in ordinary folders was once also
an argument that Elepod's storage could interoperate with a PKM vault such as Obsidian. It cannot, and
that argument is retired — Elepod writes no files for a vault to see.

**It is machine-verifiable.** The format is constrained from three directions: SHACL shapes
validate a pod's synthesized triples, [integrity.md](integrity.md)'s checks cover what SHACL cannot
express, and [CLAUDE.md](CLAUDE.md) records the conventions behind both. Together they are a
diagnostic independent of the app — a second reading of the same rules, against which whatever
validation Elepod implements internally can be checked. A single implementation has nothing to disagree
with.

The format will change, though. It has so far been exercised by one worked example and the
validation pipeline around it, not by an implementation, and the Elepod implementation team will find
requirements it does not yet meet — a field that has to be added, a convention that holds across the
example pods but not across a real user's, a distinction that only matters once pods are syncing
between real instances. The largest known gap is tools: four of the six kinds have no data format
at all yet. See [Open Questions](#open-questions) at the end for that and the rest of what is
still unsettled. This document tracks the format as it stands rather than freezing it; what
keeps a proposed change honest is that [integrity.md](integrity.md)'s checks and the pods under
`example/pod-spaces/` make its blast radius visible before it is made.

## Filename Convention

**Scaffolding only.** At runtime there is no file and so no filename; nothing in a running Elepod
depends on any of this section. It governs the DataBooks in this repo, and it is what integrity.md's
FS-5 and YAML-5 read.

Every pod is one folder inside the folder of its pod space, and its DataBook sits inside that
folder under the same name:

```
example/pod-spaces/<Space>/<Name>/<Name>.databook.md
```

`<Space>` is the space's `pod:spaceName` — its `pod.space.name`, or for a pod with no `pod.space`
the default space's name, `Alice Walker`, followed by ` (default)` as the app shows it: the folder
`example/pod-spaces/Alice Walker (default)/`. The five space folders are `Alice Walker (default)`,
`Sophia Walker`, `Paula Arnold`, `Acme` and `Ginger`. Nothing goes directly in `example/pod-spaces/`
but space folders, and nothing directly in a space folder but pod folders.

`<Name>` is the pod's own name, exactly as the DataBook's `title:` field gives it — verbatim, same
case, spacing and punctuation (e.g. `Acme`, `Paula Arnold`, `Sophia's Health`) — and the
folder carries the same name. Nothing else goes into the filename: not the pod's
category tags, not a role, and no numeric disambiguator. A folder holds **at most one** DataBook, and FS-5 requires
it to agree with the folder's `_pod-files` marker, so a pod folder carries exactly one.

Pod names need not be unique in the app, which resolves every reference to a pod by its id (see
[Naming, Renaming, and Sharing](app-behavior.md#naming-renaming-and-sharing) in app-behavior.md).
Folders here must differ only within one space folder. Two pods in different spaces may share a
name, each in its own space folder; two in the same space are given distinguishing names. A pod's `id:` is deliberately *not* derived from its name — see [`id`](#id)
below.

## Frontmatter

Every pod DataBook opens with the same six YAML fields, above its `pod` block and in this order:
`id`, `title`, `type`, `version`, `created`, `description`. They describe the DataBook itself rather
than the pod's content — only `id` reaches RDF at all, and none of the six corresponds to a
property in `pod.ttl`. The pod's content proper is the `pod` block below them, documented in
[The `pod` Block](#the-pod-block).

<a id="pod-id"></a>

### `id`

The pod's own id, and the RDF subject every triple synthesized from this DataBook hangs off —
`helpers/databook_graphs.py` reads it directly as the subject IRI of the `pod:Pod` individual. It is
the one frontmatter field with ontology weight, and the one field a DataBook cannot omit. It is
deliberately *not* derived from the folder name or the filename (see
[Filename Convention](#filename-convention)): pod names need not be unique, so encoding one into it
would risk a collision, and nothing depends on the id's string structure.

A pod's id is globally unique across every user's pods, not merely within one person's own. It is flat and opaque, never derived from the pod's own name or category, and no registry or
central coordination assigns it — consistent with no pod, and nothing about it, ever being held by
a cloud provider or third party (see [Pod Storage](app-behavior.md#pod-storage)), and with
`:Self`'s purely-local identifier (see
[`:Self` IRI convention](CLAUDE.md#key-architectural-patterns)). Instead, it is derived from its
creator's identity and freshly generated random bytes (`‖` is byte concatenation):

```
nonce     = 16 random bytes
pod_id    = BLAKE3 derive_key("pdn/pod-id/v1", pdn_id ‖ announcement_pubkey ‖ nonce), first 16 bytes
signature = sign(announcement_secret, "pdn/pod-founding/v1" ‖ pdn_id ‖ announcement_pubkey ‖ nonce)
```

`pdn_id` is the creator's PDN ID; the announcement key pair belongs to their identity, shared by all
their devices, not to one device. The id is written as 32 lowercase hex characters. `pdn_id`,
`announcement_pubkey`, `nonce` and `signature` are stored in the pod's founding event — the first
event in the pod's membership store; the id itself is not stored.

A founding event is valid only when the id recomputed from its fields matches and its signature
verifies (see [Deriving and Checking a Pod Id](app-behavior.md#deriving-and-checking-a-pod-id)).
This is what prevents a member from feeding a device that already knows the id (from its identity's
records or a note link) a forged history with a different founder — a random id such as an Elepod UUID
names no one and cannot. The context strings keep this hash and signature apart from any other made
over the same bytes; without the founding event, which only members hold, the id reveals neither
creator nor creation time.

This repo's own example data uses sequential `http://www.example.org/elepod/pods/pod-<NN>` ids instead
(see integrity.md's YAML-3) — the same flat, opaque shape, deliberately simple for one worked
example living entirely under a single shared example domain, and not unique once real pods belong
to many different users' independent instances.

### `title`

The pod's own name, and always exactly the name of the filesystem folder holding the DataBook, and
of the DataBook file itself — verbatim, same case, spacing and punctuation. Within this scaffolding the folder is authoritative:
renaming the folder means renaming the DataBook file and updating `title:` to match, never the reverse, and `title:` is never an
independent display-name override (integrity.md's YAML-5, which also treats it as authoritative
for what a pod "is called" when matching diagram box labels). At runtime the app's own record of
the name is authoritative outright, there being no folder to mirror. It is shared, synced pod content, kept identical across every
member's copy, and any member may rename the pod — see
[Naming, Renaming, and Sharing](app-behavior.md#naming-renaming-and-sharing) in app-behavior.md for
the one exception, a bare two-member pod, whose name is instead independent per member.
`title:` is always present, because a pod always has a name: one its creator left unnamed carries
the `Untitled-N` the app assigned it, so its folder here is `example/pod-spaces/Ginger/Untitled-1/`, and
YAML-5 applies to it unchanged.

### `type`

Always the literal `pod-databook` — the only DataBook type in this repo's example pods, so no
`-pod` token is needed to tell one DataBook kind from another. It does not identify a pod: that is
the `_pod-files` folder's job (see [Pod Contents](app-behavior.md#pod-contents)
in app-behavior.md). It is also the tooling's file filter: both
`helpers/yaml-to-rdf.py` and `helpers/validate.py` skip any DataBook whose `type` is anything else,
so a wrong value silently drops the pod from RDF synthesis and validation alike rather than
raising. No integrity check asserts the value.

### `version`

A hand-maintained [semantic version](https://semver.org/) for this one DataBook's own content. No
integrity check enforces it and the repo defines no bump rule, so it carries whatever meaning its
author gave it; in the example pods the values always carry a zero patch component. It is not synthesized into RDF. JSContact's `updated` property maps onto this field
rather than onto any ontology property — see the JSContact mapping table under
[Contact-Related Classes and Properties](README.md#contact-related-classes-and-properties) in
README.md.

### `created`

An unquoted ISO 8601 calendar date, `YYYY-MM-DD`, recording when the pod was created. Hand-entered:
no check reads it, nothing derives it from the filesystem or from git, and it is not synthesized
into RDF.

### `description`

A prose summary of the pod, written as a folded block scalar (`description: >`). Not used by any
tooling and not synthesized into RDF. Throughout the example pods it follows one house style: it
opens `Pod DataBook for folder "<title>"`, naming the pod's category tags, then characterizes the
pod's own shape — how many members it has, and what its tool is about if it carries one.

## The `pod` Block

Below the six document fields sits a single `pod` mapping carrying the pod's own content and the
member's own tags on it. Its non-graph keys map one-for-one onto properties defined in `pod.ttl`:

| YAML field | Ontology property | Cardinality | Meaning |
|------------|-------------------|-------------|---------|
| `pod.creator` | `pod:creator` | 1 | Who created this pod's content — a `p:Person` |
| `pod.owner` | `pod:owner` | 1+ (required, no upper bound) | Which of the pod's members hold the owner role — always includes `pod.creator`'s own value; a `p:Person`, never an `s:Service` |
| `pod.categoryTag` | `pod:categoryTag` | 0..N | A category concept the member has tagged this pod with — a `skos:Concept` individual in `podcat:PodCategoryScheme` (e.g. `"podcat:FriendsOthers"`) or in a [category extension](README.md#category-extensions)'s own scheme (e.g. `"bhscat:BostonHubSociety"`). Any number of values, every one falling under the root of the pod's space (`pod.space.root`, or `podcat:Person` in the default space), and a pod with none is of the UserDefined (Custom) category. Only the concepts the member chose are written — implied broader concepts never are. The member's own, never shared; each offered as a suggestion when the pod is shared (see [Joining a Pod](app-behavior.md#joining-a-pod)) |
| `pod.space` | `pod:space` | 0..1 (absent = default space) | The pod space this pod sits in — whose life it belongs to (see [Pod Spaces](README.md#pod-spaces)). Absent for a pod in the default space, whose IRI `http://www.example.org/elepod/spaces/space-0` is synthesized and never written. Otherwise a mapping of three required keys and one optional one: `id`, the space's own IRI (`http://www.example.org/elepod/spaces/space-<N>`); `name`, the space's name (`pod:spaceName`); `root`, `"podcat:Person"` or `"podcat:Organization"` (`pod:spaceRoot`); and optionally `subject`, the person or organization whose life the space holds, e.g. `":Paula_Arnold"` (`pod:spaceSubject`). The default space's name (the user's own) and subject (`:Self`) are synthesized too, never written. Every pod in one space restates the same mapping, so each pod's synthesis is self-contained (integrity.md's YAML-11). The member's own, never shared; its name offered as a suggestion when the pod is shared |
| `pod.userTag` | `pod:userTag` | 0..N | A free-text tag the member minted (e.g. a pet's name, to gather every pod about that pet). The member's own secret tag: never shared, never propagated, and never sent as a suggestion |
| `pod.connector` | `pod:connector` | 0..N | A connector linking the member's own copy of the pod to a capability on their own device — an address book, a web browser, the device's location service (see [Connectors](README.md#connectors)). Always written as a list; see [`pod.connector` Entries](#podconnector-entries) below. The member's own, never shared |
| `pod.moduleTag` | `pod:moduleTag` | 0..N | A tag written by this member's own service module for its own bookkeeping. Each entry is a mapping of three sub-keys — `namespace`, `key`, `value` (`pod:tagNamespace`/`pod:tagKey`/`pod:tagValue`), e.g. `namespace: "foundation.mee.applecontacts"`, `key: "group"`, `value: "Christmas List"` — not a single string. Never displayed and never findable by the user — reachable only by the writing module, within its own namespace — and **local to this member's copy** — the one piece of pod content that does not propagate on a share |

Values are written as quoted CURIEs (`"podcat:Pets"`) or bare local names (`":Self"`); both are
resolved to full IRIs by `helpers/databook_graphs.py`. **Any key whose cardinality allows more than
one value may be written either as a YAML list or, when it holds a single value, as a bare scalar** —
`owner: ":Self"` and a one-item list are equivalent, and the same latitude applies to `member`
below. The example pods nonetheless write `categoryTag` as a list even when it holds a single
value (`categoryTag:` followed by `- "podcat:Pets"`), so adding a second tag is a one-line change.

There is no *pod-level* `pod.subject` field — who or what a pod's content is about is derived from
`pod.member`/`pod.tool` rather than asserted independently (see integrity.md's YAML-4); the
`subject:` key that does appear sits inside each `pod.member` entry, naming that member rather than
the pod's own subject.

The two remaining keys, `pod.member` and `pod.tool`, are link-valued: each entry names one graph
embedded in this same file's body. In ontology terms:

| Property | Value | Cardinality | Meaning |
|----------|-------|-------------|---------|
| `pod:member` | `pod:MemberGraph` | 1+ (required, no upper bound) | The required baseline of self-vs-other classified graphs backing this pod's content — one or more per member in the relationship — distinguished by each linked graph's own `pod:subject`/`pod:claimant` combination rather than by separate properties or classes |
| `pod:tool` | `pod:Tool` | 0..N — a pod with none is the ordinary case, and nothing caps how many it may carry (see [Tools](README.md#tools)) | Each tool brings its own data format and its own UI contribution; a form tool states, once, what its content is about (`pod:formTopic`) |
| `pod:formGraph` | `pod:FormGraph` | 1+ (required) on a live `pod:Form`, capped in practice at the pod's own member count, per tool (see integrity.md's YAML-8) | The graphs beneath one tool, one per claiming member; a different range from `pod:member`, since a tool's `pod:formTopic` need not be a PDN-mappable identity |
| `pod:mapGraph` | `pod:MapGraph` | 0..N on a live `pod:Map`, capped the same way (YAML-8) | The graphs beneath one map, one per member who shares a position, each holding that member's own live position |

Nothing in an entry marks its own kind. The list it sits in settles it: a `pod.member` entry is a
`pod:MemberGraph`, a graph under a `form` tool entry is a `pod:FormGraph`, and a graph under a `map`
tool entry is a `pod:MapGraph`. The three are `owl:disjointWith`, so none ever carries another's
fields.

### `pod.member` Entries

One entry per member graph — at least one required, no upper bound. A single entry may be written as
a bare mapping rather than a one-item list. Sub-keys:

| Sub-key | Required | Value |
|---------|----------|-------|
| `id` | yes | The graph's full IRI — see [Graph Ids and Named Graphs](#graph-ids-and-named-graphs) |
| `claimant` | yes | Who is making the claim — see [`claimant` Vocabulary](#claimant-vocabulary) |
| `subject` | yes | The party whose member entry this graph is — see [`subject` / `formTopic` Vocabulary](#subject--formtopic-vocabulary) |
| `shape` | no | The `sh:NodeShape` CURIE the graph's content conforms to (`pod:shape`), e.g. `"pshapes:ContactInfoShape"`. May itself be a list where one graph's content satisfies several shapes at once. A graph with no `shape:` is skipped by the template validation pass |

### `pod.tool` Entries

One entry per tool the pod carries; zero is the ordinary case. Always written as a list. Sub-keys:

| Sub-key | Required | Value |
|---------|----------|-------|
| `id` | yes | The tool's full IRI — see [Tool Ids](#tool-ids) |
| `type` | yes | Which tool class this is: `form`, `calendar`, `canvas` or `map`, mapping to `pod:Form`/`pod:Calendar`/`pod:Canvas`/`pod:Map`. A `form` and a `map` have a content model; a `calendar` or `canvas` has none yet and carries `id` and `type` alone. All but `canvas` appear in the example pods. A connector (`contacts`, `browser`, `location`) is never a `pod.tool` entry — see [`pod.connector` Entries](#podconnector-entries) |
| `formTopic` | yes on a form | What the tool's content is about (`pod:formTopic`) — any resource IRI, stated once by the tool rather than repeated on each graph beneath it |
| `graph` | yes on a form; optional on a map | A list of that tool's own graph entries: at least one on a form (`pod:formGraph`), zero or more on a map (`pod:mapGraph`) |
| `window` | no; a map only | The map's sharing window, a mapping of exactly three keys: `calendar`, the `id` of a `calendar` tool of the same pod (`pod:windowCalendar`), and `lead` and `lag`, each an `xsd:duration` such as `"PT1H"` (`pod:windowLead`, `pod:windowLag`). Absent on a map that opens no window |

Each entry in `graph:` carries `id`, `claimant`, and optionally `shape`, exactly as a
`pod.member` entry does — but **never `subject`**: a form graph's about-ness lives one level up, on the tool's
single `formTopic`, and a map graph's live position is always its own claimant's, which integrity.md's
TTL-13 checks against the graph's content. A map graph carries no `shape`: its content is written by
a connector, not entered in a form.

### `pod.connector` Entries

One entry per connector the member has on their own copy of the pod; zero is the ordinary case.
Always written as a list. Sub-keys, and no others — a connector holds no pod content:

| Sub-key | Required | Value |
|---------|----------|-------|
| `id` | yes | The connector's full IRI, minted and fixed exactly as a tool's is — see [Tool Ids](#tool-ids) |
| `type` | yes | Which connector class this is: `contacts`, `browser` or `location`, mapping to `pod:Contacts`/`pod:Browser`/`pod:Location`. All three appear in the example pods — `browser` in the PRIVO and Facenook pods, `contacts` in the Bob Johnson and Fred Flintstone pods, `location` in the Soccer Carpool pod |

<a id="graph-ids"></a>

### Files

A file is a claim, so it belongs to a graph: a graph's files are the `sources:SourceItem`
individuals asserted in its own Turtle body, and each file's claimant is the graph's `claimant`.
Nothing in the frontmatter lists them, and no `pod.ttl` property links a graph to its files:
asserting the source item in the graph is what puts the file there, so a graph and its list of
files can never disagree. An attachment is the other kind of pod file: no party claims it, it
belongs to the pod, and no graph names it (see [Attachments](#attachments)).

```turtle
:PRIVO_Age_Credential rdf:type owl:NamedIndividual ,
                               sources:Document ;
    sources:fileName "privo-age-credential.json" ;
    sources:mediaType "application/json" ;
    sources:byteSize "886"^^xsd:nonNegativeInteger ;
    sources:addedAt "2026-09-20T15:04:30Z"^^xsd:dateTime .
```

- **Which graph holds it.** A file about a form's topic is asserted in that tool's graph; a file in
  a pod with no form tool is asserted in the claimant's member graph.
- **The bytes.** In this scaffolding the file's bytes sit in the pod folder's `_pod-files`, under
  the name its `sources:fileName` gives. At runtime they are addressed by `sources:contentHash`.
- **One graph per file.** Every file in `_pod-files` is named by exactly one source item in the pod's
  DataBook, and every name a source item gives exists there (integrity.md's YAML-12). The same file
  in two pods is two files, one in each pod's folder, each a separate source item in the graph that
  claims it.
- **Plain names.** A name is a file name with no path separator; `_pod-files` is flat. It holds no
  `.databook.md` and no subfolder.
- **The IRI.** A file's IRI is its source item's own locally minted IRI, like any other individual
  in the graph (see [`:Self` and Locally-Minted IRIs](#self-and-locally-minted-iris)).
- **Records and their carriers.** A scan of a paper document, or a verifiable credential, is a file
  like any other; how it is linked to the record it pictures or carries is set out in
  [Records, Paper Originals, Scans and Credentials](other-ontologies.md#records-paper-originals-scans-and-credentials)
  in other-ontologies.md.

### Attachments

An attachment is a file no party claims: `pod:attachment` (domain `pod:Pod`) links the pod to each
one, and every member of the pod receives it. It carries no claimant, and no entry in the DataBook
names it.

- **Where it sits.** The plain files inside the pod folder's `_attachment-files`, flat. The folder is
  optional and present only when the pod has attachments; it is never the pod marker, and it holds no
  `.databook.md` and no subfolder.
- **Unlisted.** No graph names an attachment and there is no manifest: the folder stands for
  `pod:attachment`, and the example DataBooks carry none of its triples.
- **Told apart from a file.** A file in `_pod-files` is named by exactly one graph's source item and
  so has a claimant; a file in `_attachment-files` is named by none and has none (integrity.md's
  YAML-12 covers `_pod-files` alone).
- **Block links.** A block link to an attachment resolves by the IRI of its `sources:SourceItem`.

## Graph Ids and Named Graphs

A graph lives physically inside its owning pod-databook's `pod.member`/`pod.tool[].graph` entries and
body (see [Pod/Category split](CLAUDE.md#key-architectural-patterns)) — it has no file or
filename of its own. Each entry's own `id` (which doubles as the graph's
own named-graph identity, `{id}#graph`) does not re-encode `claimant`/what the graph is about/the
containing pod into the id string, since those facts are already carried by that same entry's own
sibling `claimant:` and `subject:` fields, or its tool's `formTopic:`, and the containing pod is
simply wherever the entry physically lives — encoding them a second time would be pure redundancy.
It follows a single flat pattern instead:

```
http://www.example.org/elepod/graphs/graph-<NN>
```

`<NN>` is the same graph number used everywhere else for this graph — the diagram label, the
`### Graph NN` body heading, and its `<a id="graph-NN">` anchor. It is zero-padded to two digits up
to `graph-99`, and runs on into three digits from `graph-100` — the numbers are minted in one flat
sequence with no leading zero beyond that padding, so `graph-09` and `graph-100` are both
well-formed while `graph-009` is not. A `pod.member`/`pod.tool[].graph` entry carries this full IRI
directly as its own `id` field — there's no separate list to cross-reference it against.

**DataBook IRI convention**: a document's `id:` and its `graph.named_graph:` always differ by the
`#graph` fragment — `named_graph` is always `{id}#graph`. The `databook:id` on a block is a fragment
identifier making that block independently addressable as `{id}#{block-id}`.

### Tool Ids

A live tool is named by its own IRI, carried as its `pod.tool` entry's `id`, and that IRI is the
tool's id. It exists so that a block link in the pod's note — a link to one of the pod's own tools
(see [Pod Contents](app-behavior.md#pod-contents) in app-behavior.md) — has something stable to
resolve by. A tool's position among its pod's tools would not do: reordering the tools, or removing
one, would silently retarget every link to the tools after it.

At runtime the app mints a tool's id when the tool is created, whether the person adds it with Add
Tool or Lazy Instantiation clones it from a template's declared tool. Like a pod id and a graph id,
it is flat, opaque and globally unique, generated from fresh random bytes and never derived from the
tool's kind, its `formTopic`, its position, or the pod that holds it. It is fixed for the tool's
lifetime, and when the tool is removed its id is retired, never given to another tool, so a stale
block link shows as unresolved rather than landing on a newcomer.

A tool's id names the tool node itself, not a named graph: a tool holds graphs, each with its own
`id`, but is not one, so there is no `{id}#graph` counterpart. A tool declared by a template
(`pod:declaresTool` in `pod-category-templates.ttl`) has no id at all — it is a class-level
declaration, never a block-link target — and is a blank node; the live tool cloned from it gets a
fresh id of its own.

This repo's example data uses a flat sequence instead, under the same example domain as its graphs
and pods:

```
http://www.example.org/elepod/tools/tool-<NN>
```

padded the way graph ids are — two digits up to `tool-99`, three from `tool-100` — and numbered in
one sequence across all the example pods (integrity.md's YAML-10). As with a pod or graph id, an existing
tool id is never renumbered.

A live connector (`pod:Connector`) is named the same way and for the same reason: the member's own
note may link to it, a link that resolves only in that member's copy, since no other member holds
the connector. Its ids follow a sequence of their own,

```
http://www.example.org/elepod/connectors/connector-<NN>
```

padded and checked exactly as tool ids are.

### `:Self` and Locally-Minted IRIs

The three about-ness and attribution fields below all hold individual IRIs, minted by one
convention. The user's own `p:Person` individual always uses the IRI `:Self`, in every graph in
their own instance. Everyone else — other people, organizations, groups, services — gets a
locally-minted named IRI (`:Bob_Johnson`, `:Acme`).

`:Self` is local and is never exposed over the PDN, so two instances of the app never collide on it:
in each instance it names that instance's own user, and nothing has to reconcile the two. A graph
that arrives from a peer, where that peer was `:Self` in their own instance, is rewritten on receipt
so `:Self` still means the receiving user; the peer is assigned a locally-minted identifier of the
receiver's own, which resolves to or is replaced by their PDN ID once a connection is established.

This is why the example pods can be read as one user's instance throughout even though some of its
graphs were authored by other people: `:Self` is Alice's everywhere in it, whoever wrote the claim.

### `claimant` Vocabulary

A `pod.member`/`pod.tool[].graph` entry's own `claimant:` field takes the local IRI of a `p:Person`,
`o:Organization`, or `s:Service` individual. Which of the three a graph names turns on who is
*really* making the claim, not on which member mechanically carries it. Specifically: `:Self` (the
user's `p:Person`) for self-claimed graphs; a named `p:Person` individual when another user claims
the data; a named `o:Organization` individual for content contributed by a `s:ServiceProvider` that
organization provides, since the organization is the responsible party and the one an eventual
cryptographic signature would name; and a named `s:Service` individual for a service with no
organization standing behind it in the relationship. Note that an organization claimant need not be
a member subject — it is reached from one via `s:providedBy`, which is what integrity.md's YAML-8
allows for.

**"Other" claimants**: When the claimant is someone other than the current user (`:Self`), the
claimant is a named individual of one of:

- `p:Person` — another user (a different person claiming data about the user)
- `o:Organization` — a company, nonprofit, or government agency that is a PDN node, claiming on
  behalf of the `s:ServiceProvider` it provides
- `s:Service` — a service claiming under its own IRI, with no organization behind it in the
  relationship (e.g. an invited agent service, or a pod backup service)

An organization only ever appears as a claimant when it is PDN-interoperable. Where it is not, the
user self-enters that data and the claimant is `:Self`. (This distinction is currently a
data-modeling convention, not something any property formally enforces.)

### `subject` / `formTopic` Vocabulary

Which of the two about-ness fields applies is settled entirely by the list the entry sits in — a
`pod.member` entry is a `pod:MemberGraph` and carries `subject:` (the party whose member entry it is,
always a PDN-mappable identity), a graph under a form's `pod.tool` entry is a `pod:FormGraph` and carries no
about-ness field of its own — its topic is the holding tool's single `formTopic:` (what the content
is about, which need not be a PDN identity at all) — and a graph under a map's is a `pod:MapGraph`,
which carries none either, being always about its own claimant. No kind ever carries another's field. See
`pod.ttl`, and [Graphs](README.md#graphs) in README.md, for why the two are separate properties on
separate disjoint classes.

**Examples** (id local-name, which list it sits in, and the corresponding field values found in that
same `pod.member`/`pod.tool[].graph` entry), drawn from the worked example in
[example.md](example.md):

| Id local-name | List | About (`subject`/`formTopic`) | Claimed by | Containing pod |
|----------|------|---------|-------------|---------------------|
| `graph-76` | `tool` | Self (Alice) | Citibank | Citibank |
| `graph-07` | `tool` | Sophia Walker | Self (Alice) | Sophia Walker |
| `graph-92` | `tool` | BHS | BHS | Boston Hub Society |
| `graph-08` | `member` | Self (Alice) | Bob Johnson | Bob Johnson |
| `graph-03` | `member` | Bob Johnson | Bob Johnson | Boston Hub Society |
| `graph-01` | `member` | BHS's service | BHS | Boston Hub Society |

<a id="body"></a>

## Body Structure

Below the closing `---` of the frontmatter, the body holds one section per graph the `pod` block
links — every graph, whether it came from `pod.member` or from a `pod.tool`'s own `graph:` list, in
one flat sequence under a single `## Graphs` heading. Nothing in the body says which list a graph
came from; the frontmatter already settled that.

Each graph contributes exactly four things, in this order:

1. **An HTML anchor** — `<a id="graph-NN"></a>`, making the section linkable as
   `<file>.databook.md#graph-NN`. example.md's tables link every graph this way.
2. **A `### Graph NN` heading**, with the same `NN` as the anchor and as the entry's own `id`.
3. **A `#### Overview` subsection** — prose saying what the graph holds and why. By convention these
   open "This graph captures…".
4. **A `#### Graph` subsection** holding a single fenced ```` ```turtle ```` block: the graph's
   content.

The fence opens with two HTML-comment marker lines before any prefix declaration:

```
<!-- databook:id: <human-readable-slug> -->
<!-- databook:graph: http://www.example.org/elepod/graphs/graph-NN#graph -->
```

`databook:graph:` is the `{id}#graph` named-graph IRI, and it is the marker the tooling actually
reads — `helpers/databook_graphs.py` isolates one graph's fence in a multi-graph file by matching
it. `databook:id:` is a human-readable slug making the block independently addressable; no script
reads it. Both marker lines are stripped from the extracted Turtle.

### Self-Containment

Every graph is self-contained: it carries everything needed to read it, and borrows nothing from any
other graph. Concretely, a graph re-asserts the bare `rdf:type` of every named individual it
references — `:Self rdf:type owl:NamedIndividual, p:Person` appears in each of the graphs that
mention `:Self`, not once in some shared file the others merge in, and the same holds for every other
named individual.

The repeated type declarations look redundant and are not. A graph is the unit that gets extracted,
validated, signed, and shared: one graph's Turtle pulled out on its own has to be complete RDF that
validates against its shape without the rest of the example present. Nothing else in the format
guarantees that, and a single borrowed declaration would break it silently — the graph would validate
in a merged dataset and fail alone.

There is no separate file holding a user's identity data, and no exception for a named individual's
own type declaration. Every substantive fact lives in the graph it belongs to.

## Skeleton

A complete, minimal pod DataBook — one member entry and one form tool with one graph — saved as
`example/pod-spaces/Pod Name/Pod Name.databook.md`:

````markdown
---
id: http://www.example.org/elepod/pods/pod-NN
title: "Pod Name"
type: pod-databook
version: 1.0.0
created: 2026-01-31
description: >
  Pod DataBook for folder "Pod Name", tagged podcat:Concept. One-member pod with one member
  entry about :Self and one tool graph about :Topic.
pod:
  categoryTag:
    - "podcat:Concept"
  space:                       # omit for a pod in the default space
    id: "http://www.example.org/elepod/spaces/space-N"
    name: "Space Name"
    root: "podcat:Person"
    subject: ":Party"          # optional
  creator: ":Self"
  owner: ":Self"
  userTag:
    - "a tag"
  member:
    - id: "http://www.example.org/elepod/graphs/graph-NN"
      claimant: ":Self"
      subject: ":Self"
      shape: "pshapes:ContactInfoShape"
  tool:
    - id: "http://www.example.org/elepod/tools/tool-NN"
      type: "form"
      formTopic: ":Topic"
      graph:
        - id: "http://www.example.org/elepod/graphs/graph-MM"
          claimant: ":Self"
          shape: "someshapes:SomeShape"
---

## Graphs

<a id="graph-NN"></a>
### Graph NN

#### Overview

This graph captures …

#### Graph

```turtle
<!-- databook:id: some-member-graph -->
<!-- databook:graph: http://www.example.org/elepod/graphs/graph-NN#graph -->
@prefix : <http://www.example.org/elepod#> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix persona: <http://mee.foundation/ontologies/persona#> .

:Self rdf:type owl:NamedIndividual ,
               persona:Person .
```

<a id="graph-MM"></a>
### Graph MM

#### Overview

This graph captures …

#### Graph

```turtle
<!-- databook:id: some-tool-graph -->
<!-- databook:graph: http://www.example.org/elepod/graphs/graph-MM#graph -->
…
```
````

## What Validates This

No single tool checks the whole format. It is enforced in three places:

- **[integrity.md](integrity.md)** — PNG-2 (every graph has both an entry and a body section),
  YAML-1 (`graph-<NN>` id pattern), YAML-2 (entry well-formedness: which sub-keys each kind of
  entry carries), YAML-3 (`pod-<NN>` id pattern), FS-5 (folder ↔ pod-databook structure),
  YAML-5 (`title:` matches the folder's OS name), TTL-3/TTL-4 (a `shape:` value against the
  graph's own content, and against the templates of the pod's category tags), YAML-9
  (`pod.categoryTag`/`pod.userTag`/`pod.moduleTag` well-formedness), YAML-10 (`tool-<NN>` id pattern and
  uniqueness), YAML-11 (`pod.space` well-formedness), and TTL-9 (pod spaces across every pod,
  and each pod's tags against its space's root).
- **`helpers/validate.py`** — synthesizes `pod:` triples from the frontmatter and runs SHACL
  (`shacl/pod-shacl.ttl` and friends) against them, plus a per-graph template pass driven by each
  entry's `shape:` value. See [Validation](example.md#validation) in example.md for the commands.
- **`helpers/databook_graphs.py`** — the parser, and the de facto machine-readable spec for which
  keys are actually consumed. It reads exactly: top-level `id` and `type`;
  `pod.categoryTag`, `pod.space.{id,name,root,subject}`, `pod.creator`, `pod.owner`, `pod.userTag`, `pod.moduleTag[].{namespace,key,value}`;
  `pod.member[].{id,claimant,subject,shape}`; and
  `pod.tool[].{id,type,formTopic,graph[].{id,claimant,shape}}`; and `pod.connector[].{id,type}`. No other key is consumed anywhere; an
  unrecognized key is silently ignored.

## Open Questions

What this format does not settle. Each is a change to this document when it is settled, and each is
listed because a reader hitting it should be able to tell that it is genuinely open rather than an
omission.

### Where chat content goes

A pod has at most one chat stream — its optional `pod:Chat` tool — and where it has one it lives
inside the app, alongside the content this document specifies. Like every tool, the chat projects
its messages into the pod graph (see [The Pod Graph](README.md#the-pod-graph) in README.md). This
format carries none of those triples: no example DataBook carries its chat's messages, and that is a gap in the
scaffolding only, not in the model.

Two facts shape how the chat is held and projected. A chat is unlike the other content: a note
is one document that members edit in place, concurrently, while a chat is append-only, authored per
message, potentially far larger, and read at its tail far more often than in full. And every
message reaches every member (see [Chat Area](app-behavior.md#chat-area) in app-behavior.md), so the
chat is shared, synced pod content like the note.

What is still open is the vocabulary suggested for the projected messages, and whether this format
should carry them so that an example pod can exercise a chat. Neither is a filesystem question: a
transcript is not a file anywhere.

### Where the note's format and block links go

A pod's note is a rich-text document whose working format is the app's own, not Markdown (see
[Pod Contents](app-behavior.md#pod-contents) in app-behavior.md), and which projects its content into
the pod graph like every tool. The vocabulary suggested for that projection is not yet defined, and
this format carries none of its triples, a gap in the scaffolding only; what reaches this document is
the scaffolding's stand-in. The `X.md` file beside a DataBook is plain Markdown approximating the
app's Markdown export, and that export is lossy in exactly one place that matters here: a **block
link** — a link from the note to one of the pod's own tools, graphs or files — has no
Markdown equivalent and exports as its display text. So the scaffolding has no way to write one, and
no example note contains one.

What a block link resolves by is settled: every kind of target has an IRI of its own — a tool its
`id` (see [Tool Ids](#tool-ids)), a graph its `id` (see
[Graph Ids and Named Graphs](#graph-ids-and-named-graphs)), a file the IRI of its source item,
asserted in its graph (see [Files](#files)), and an attachment the IRI of its `sources:SourceItem`
individual (see [Attachments](#attachments)). What is open is only whether the scaffolding should carry a
block-link syntax of its own, so that an example note can exercise one; nothing needs it yet.

### Where a non-form tool's content goes

Every tool projects its content into the pod graph, but only `pod:Form` and `pod:Map` have a settled
suggested vocabulary today. The content of both is graphs, and a graph is Turtle, which is why
every fence across this repo's example pods is a ```` ```turtle ```` one. A map's graphs are written
exactly as a form's are, under its `pod.tool` entry's `graph:` list, and its sharing window is that
entry's `window:` mapping. What the map graphs hold is a snapshot: a live position exists only
inside a sharing window, so a map graph in this scaffolding records the moment its pod's
description names.
`pod:Calendar` and `pod:Canvas` are declared with no suggested vocabulary yet, so this document has
nothing to say about what a calendar's entries or a canvas's drawing surface look like on disk, and a
place a member puts on a map has none either.
A connector (`pod:Contacts`, `pod:Browser`, `pod:Location`) has none by design: what it brings in
becomes ordinary pod content, a graph or a file in one — for `pod:Location`, the member's map graph.

Settling the rest lands in two places: a `pod.tool` entry needs whatever keys that kind's data
calls for alongside `type`, and the body needs somewhere to put the content.
`formTopic`/`formGraph` are scoped to `pod:Form`, and `graph`/`window` on a map to `pod:Map`,
precisely so a kind with a different shape is not forced through them. A calendar's entries are
plausibly still graphs, and so still Turtle; a canvas's drawing surface is plausibly not, which runs
into the next question.

### Where a tool's binary content goes

A drawing surface, a scanned document, a map's cached tiles — some of what a tool holds will not be
text. At runtime it is a blob in the app's own store like everything else, **referenced from the
graph rather than encoded into it**. The example pods already work this way for the one binary-ish
thing it carries: a passport photo and a driver's license photo, each an `xsd:anyURI` value on
`p:hasPhoto` rather than image data. In this repo's scaffolding such a blob is a file in the pod's
folder, so that git, a diff and the tooling all get to treat a PNG as a PNG.

Encoding it into the DataBook instead spends most of what recommends this format in the first place.
There are two ways to try, and the objection to both is the same:

- **Base64 inside the Turtle**, as an `xsd:base64Binary` literal, is legal RDF and needs no format
  change at all. But a megabyte of drawing becomes a single unbreakable line a third larger than the
  original — no longer readable as text, no longer diffable, and rewritten whole in git on every
  stroke.
- **A separate fenced block** tagged as something other than `turtle` carries the same size cost,
  and adds one of its own: `helpers/databook_graphs.py` matches the literal ```` ```turtle ````
  opener, so a differently tagged fence is passed over rather than rejected. Content put in one
  today is silently invisible to every tool in this repo rather than failing loudly.

Either could still be right for something small and genuinely inseparable from the claim carrying it
— a signature, a thumbnail — but not for a tool's working data, and the threshold at which "small"
stops applying is itself unset.

What stays open is the reference rather than the storage. A graph is claim content that propagates
between members on a share, so whatever it holds has to still resolve in a recipient's own copy of
the pod — after the pod has been renamed, retagged, or received under a name the recipient's other
pods already use (see
[Naming, Renaming, and Sharing](app-behavior.md#naming-renaming-and-sharing) in app-behavior.md).
An identifier scoped to the pod itself survives all three; anything anchored outside it does not. In
this repo a path relative to the pod's own folder is the scaffolding form of exactly that.

### How a tool's own files are told apart from the user's

A pod's files are the source items asserted in its graphs, each claimed by its graph's claimant and shown
in the Files area, and its attachments are the unclaimed files every member receives, shown in the
Attachments area. That is the whole definition of both. But a canvas's backing image is not
something the user added, and showing it alongside the files and attachments they did misrepresents
it. So a tool's own files need a disposition of their own: neither files of a graph nor
attachments, and not shown in either area at all.

Because a pod's content is app-internal, the app can simply hold a tool's blobs apart from the
files and attachments, with no reserved name or manifest needed to keep them apart, because there is
no shared directory for them to be found in by accident. What is still unsettled is the propagation
rule: a tool's blob plainly has to travel with the pod the way an attachment does, or with its graph
the way a file does, without being either, and nothing yet says whether it follows the file or
attachment rules exactly (immutable, deletable by any owner) or rules of its own. In this repo's
scaffolding the question stays open in its original form, since a blob here does sit in a folder and
would need a reserved prefix or a third reserved subdirectory beside `_pod-files` and
`_attachment-files` to be told apart.
