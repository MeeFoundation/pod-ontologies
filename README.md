# Elepod Ontologies

This document describes the ontologies used by Elepod, a free, open-source application under development at The Mee Foundation. The app lets the user create *pods* — private, secure places to collaborate that can be joined both by other users and by Elepod-compatible **services**: a pod backup service, or the service an organization provides to the people it deals with. An organization never joins a pod itself — it takes part through the service it provides, hosted on its own node on The Mee Foundation's Personal Data Network (PDN). See [Service Ontology](#service-ontology).

**Secret and private.** These docs use the two words in two different senses, and never interchangeably. Something **secret** is never shared with anyone else: a member's own copy of a pod (`pod:SecretPod`) and everything on it — its pod space, connectors, tags (a category tag reaches another member only as a suggestion they may adopt) and meta note — and the user's chat with their Assistant. It stays secret even though the app syncs it across the user's own devices. Something **private** is shared with others — people, organizations or services — within one bounded context, a pod's members, and goes no further: a pod's shared content (`pod:SharedPod`), its chat included. Pods themselves are private in this sense. "Private key" and "private equity" keep their ordinary meanings, and "confidential" is not used.

The following **domain ontologies** model claims about people, organizations, and other subjects — these claims live in `pod:MemberGraph` and `pod:FormGraph` instances. They import and profile existing ontologies — documenting which of their classes and properties the app requires or uses — and extend them with app-specific classes and properties.

- **Persona ontology** — models a person: names, addresses, phone numbers, relationships, payment cards, and more. It is built on BFO (Basic Formal Ontology) and CCO (Common Core Ontologies) as the upper ontological foundation, and on domain ontologies that extend CCO:
  - **PersonOntology** — person, name types, parent-child relationships
  - **AddressOntology** — postal address structure
  - **StagingOntology** — staging area for terms pending promotion (phone numbers, email addresses, user accounts, etc.)
  - **AgentOntology** — CCO's own agents-and-properties vocabulary, imported transitively via PersonOntology. Not to be confused with this project's [Service ontology](#service-ontology) below — though `service.ttl` does import this same CCO file directly, for the `cco:ont00001017` (Agent) class every `s:Service` specializes
- **Organization ontology** — models organizations (companies, government agencies, nonprofits, etc.)
- **Service ontology** (this project's own `service.ttl`, not the imported CCO `AgentOntology` bullet above) — models the non-human services a person invites to collaborate inside a shared pod: pod backup services, the services organizations provide, and the websites a credential is issued by or presented to — the second kind of first-class, member-capable participant, peer to the Persona ontology. An organization is not itself member-capable; it participates through the service it provides. It also defines a user's Assistant, an AI agent that acts for that one user and is never a pod member, and the language model (such as ChatGPT) it uses. See [Service Ontology](#service-ontology).
- **Other domain ontologies** (`other/`) — a growing family of small, independent peer ontologies for domains a person merely *has* (a pet, a vehicle, an identity document, an online account) rather than *is*. The Persona ontology stays about a person's own identity: `persona.ttl` holds only a thin `hasX` link property into each of these domains where one is needed at all (e.g. `p:hasPet`, domain `p:Person`, range that domain's own class, referenced by name with no `owl:imports` in either direction), never the domain's own modeling. Each `other/*.ttl` file instead holds the actual "what is a pet / vehicle / identity document / etc." vocabulary — mostly vendored from real external ontologies rather than invented locally, the same way `persona.ttl` itself imports and profiles existing domain ontologies. Such a thing is never itself a pod member, since a member is always a real relationship participant: it is typically what a tool is about, its own `pod:formTopic` (see [Tools](#tools)), though a member graph may also link to one from the person it describes (e.g. via `p:hasEducation`), and the Sources ontology's items reach a pod as its attachments (`pod:attachment`) or as files asserted in its graphs. Each is documented in [other-ontologies.md](other-ontologies.md):
  - **Pets ontology** (`other/pets.ttl`) — models what a pet *is*: name, species, breed, birth date, body weight, sex, spay/neuter status, and medications. See [Pets Ontology](other-ontologies.md#pets-ontology).
  - **Vehicles ontology** (`other/vehicles.ttl`) — models what a vehicle *is*: vehicle type, make, model, model year, VIN, color, body type, fuel type, drive wheel configuration, odometer reading, and engine specification. See [Vehicles Ontology](other-ontologies.md#vehicles-ontology).
  - **Identity Documents ontology** (`other/identity-documents.ttl`) — models government-issued identity documents: a birth certificate, driver's license, or passport, each a subclass of a common `idoc:IdentityDocument` superclass. See [Identity Documents Ontology](other-ontologies.md#identity-documents-ontology).
  - **Medical Appointments ontology** (`other/medical-appointments.ttl`) — models the claims two people need to share in order to arrange a medical appointment on someone else's behalf: patient, physician, medications, allergies, insurance, pharmacy. See [Medical Appointments Ontology](other-ontologies.md#medical-appointments-ontology).
  - **Service Accounts ontology** (`other/service-accounts.ttl`) — models an online service account a person holds (e.g. with Google or AT&T): service name, username, service URI, password. See [Service Accounts Ontology](other-ontologies.md#service-accounts-ontology).
  - **Banking ontology** (`other/banking.ttl`) — models a debit card and the checking account it draws on. See [Banking Ontology](other-ontologies.md#banking-ontology).
  - **Education ontology** (`other/education.ttl`) — models one stage of a person's schooling: school name, city, state, year graduated, degrees. See [Education Ontology](other-ontologies.md#education-ontology).
  - **Marriages ontology** (`other/marriages.ttl`) — models the record of a marriage, as a US marriage license and the certificate it becomes: the two spouses, the marriage date, the issuing state and county, the ceremony, and its recording. See [Marriages Ontology](other-ontologies.md#marriages-ontology).
  - **Mentions ontology** (`other/mentions.ttl`) — models a person or organization a record or document names: the name exactly as written, plus an optional link to the person or organization it refers to, made once the user confirms the match. Used by other ontologies' records, such as a marriage record's witnesses and an education record's school. See [Mentions Ontology](other-ontologies.md#mentions-ontology).
  - **Sources ontology** (`other/sources.ttl`) — models unstructured content a person brings in — images, documents, pasted text, videos — and the extractions that turn it into structured pod data, so a structured record can say what it came from. See [Sources Ontology](other-ontologies.md#sources-ontology).
  - **Residences ontology** (`other/residences.ttl`) — models a place a person has lived, current or past. See [Residences Ontology](other-ontologies.md#residences-ontology).
  - **Itineraries ontology** (`other/itineraries.ttl`) — models a specific trip a person is planning or taking. See [Itineraries Ontology](other-ontologies.md#itineraries-ontology).

Also included are the Pod **ontology** and the **pod categories**, the app's metadata layer. A *pod* is the atomic unit of information. A user's pods form a flat set, gathered by **tags** and by saved tag searches called persistent views. A pod usually carries one or more **category tags** — concepts from the classification described in [Pod Categories](#pod-categories), recording what kind of information it holds. That taxonomy is the only hierarchy in the model. A pod contains various kinds of content such as a note, a chat stream, attachments and files. It may also contain structured information blocks (called *graphs*, defined as part of the Pod ontology — see [Graphs](#graphs)) whose schemas come from the templates of the pod's category tags, or are picked by the user when they add a tool by hand.

A pod and everything in it live in the app's local database, a protected, app-managed store, encrypted at rest — see [storage.md](storage.md). In this repo a pod is carried on disk as a folder holding a pod DataBook file, which is development scaffolding (see [Development Scaffolding](pod-databook.md#development-scaffolding) in pod-databook.md).

Throughout this document we use these shorthands:

- `podcat:` for the `pod-categories.ttl` namespace (`http://mee.foundation/ontologies/pod-categories#`)
- `pod:` for the `pod.ttl` namespace (`http://mee.foundation/ontologies/pod#`) — also used for the graph-DataBook terms (`pod:Graph`, `pod:CGraph`, `pod:MemberGraph`, `pod:FormGraph`, `pod:shape`, `pod:claimant`, `pod:subject`) that live in `pod.ttl`
- `p:` for the `persona:` namespace (`http://mee.foundation/ontologies/persona#`)
- `o:` for the `organization:` namespace (`http://mee.foundation/ontologies/organization#`)
- `s:` for the `service:` namespace (`http://mee.foundation/ontologies/service#`) — see [Service Ontology](#service-ontology)
- `pets:` for the `other/pets.ttl` namespace (`http://mee.foundation/ontologies/pets#`) — see [Pets Ontology](other-ontologies.md#pets-ontology)
- `v:` for the `other/vehicles.ttl` namespace (`http://mee.foundation/ontologies/vehicles#`) — see [Vehicles Ontology](other-ontologies.md#vehicles-ontology)
- `idoc:` for the `other/identity-documents.ttl` namespace (`http://mee.foundation/ontologies/identity-documents#`) — see [Identity Documents Ontology](other-ontologies.md#identity-documents-ontology)
- `ma:` for the `other/medical-appointments.ttl` namespace (`http://mee.foundation/ontologies/medical-appointments#`) — see [Medical Appointments Ontology](other-ontologies.md#medical-appointments-ontology)
- `sa:` for the `other/service-accounts.ttl` namespace (`http://mee.foundation/ontologies/service-accounts#`) — see [Service Accounts Ontology](other-ontologies.md#service-accounts-ontology)
- `banking:` for the `other/banking.ttl` namespace (`http://mee.foundation/ontologies/banking#`) — see [Banking Ontology](other-ontologies.md#banking-ontology)
- `residences:` for the `other/residences.ttl` namespace (`http://mee.foundation/ontologies/residences#`) — see [Residences Ontology](other-ontologies.md#residences-ontology)
- `itineraries:` for the `other/itineraries.ttl` namespace (`http://mee.foundation/ontologies/itineraries#`) — see [Itineraries Ontology](other-ontologies.md#itineraries-ontology)
- `education:` for the `other/education.ttl` namespace (`http://mee.foundation/ontologies/education#`) — see [Education Ontology](other-ontologies.md#education-ontology)
- `marriages:` for the `other/marriages.ttl` namespace (`http://mee.foundation/ontologies/marriages#`) — see [Marriages Ontology](other-ontologies.md#marriages-ontology)
- `mention:` for the `other/mentions.ttl` namespace (`http://mee.foundation/ontologies/mention#`) — see [Mentions Ontology](other-ontologies.md#mentions-ontology)
- `sources:` for the `other/sources.ttl` namespace (`http://mee.foundation/ontologies/sources#`) — see [Sources Ontology](other-ontologies.md#sources-ontology)
- `dp:` for the `persona-ext/directory-profile.ttl` namespace (`http://mee.foundation/ontologies/directory-profile#`) — see [Directory Profile Ontology](#directory-profile-ontology)
- `bhscat:` for the `pod-category-ext/boston-hub-society.ttl` namespace (`http://mee.foundation/ontologies/pod-category-ext/boston-hub-society#`) — see [Category Extensions](#category-extensions)

See [**other-ontologies.md**](other-ontologies.md) for the `other/` domain ontologies — pets, vehicles, identity documents, accounts, residences, sources and the rest — [**example.md**](example.md) for an illustration of the use of these ontologies by a hypothetical user, Alice, along with diagram-generation and validation instructions for the example dataset, [**storage.md**](storage.md) for where Elepod actually keeps this data and what in this repo is development scaffolding, [**app-behavior.md**](app-behavior.md) for how the app behaves on top of this data — pod naming/renaming/sharing, storage, permissions, and tagging heuristics — and [**assistant.md**](assistant.md) for the user's Assistant: its chat, what it may do, and how a turn with it runs.

## Pod Ontology

### Introduction to Pods

A pod is a secure container of information that can stay with the user alone or be shared with other users and services (e.g. a pod backup service or an organization's service provider). It is the atomic unit of information that the app manages for the user, held entirely inside the app, and a user's pods form a flat set. A pod enables these members to share context, communicate, and collaborate toward a common goal.

<p align="center"><img src="images/pod-ontology/pod-dimensions.png" alt="Pod dimensions"></p>

- Common goal is the point, for example looking after a friend's pet.
- Shared context is what members share so they can achieve that goal.
- Messaging is how they coordinate.
- Membership is the small group of people involved, plus any services they invite — such as a backup service, or the service through which an organization takes part.

Organizing is the structure that makes it work, with one small pod per goal.

A pod has:

- **Note** — a jointly writable rich-text document that may link to other pods and to the pod's own structured content. The note is a **tool**, and the one tool every pod has (see [Tools](#tools) below).
- **Meta note** — the member's own personal note about the pod, written in the same editor as the note but visible only to them. It never reaches another member.
- **Chat** — an optional chat stream shared with all members. Like a form, the chat is a **tool** a pod may or may not carry.
- **Members** — information about the members. Usually just contact information, although some pods will add richness.
- **Attachments** (📎) — an optional set of files shared with every member, which no party claims (see [Files and Attachments](#files-and-attachments), and `pod:attachment` in [Pod Properties](#pod-properties)). Some common file types (images, video, PDFs, Markdown) will show previews whereas others (Excel spreadsheets, Word documents, etc.) might not.
- **Files** (📎) — an optional set of files, each a claim by the claimant of the graph it sits in (see [Files and Attachments](#files-and-attachments), and `pod:CGraph` under [Graphs](#graphs)). The same preview rules apply.
- **Tags** — optional labels for finding the pod again later: any number of category tags drawn from the app's taxonomy, and any number of free-text user tags. Tags are how pods are gathered, and every tag is the tagging member's own; see [Tags](#tags) below, and [Finding Pods by Tag](app-behavior.md#finding-pods-by-tag) in app-behavior.md.

Pods may include **Form** elements. These contain editable data structured according to one of a set of pre-defined **form shapes** (schemas of fields and values) — see [Form Shapes](#form-shapes) below for the full list. For example, if the topic is taking care of a pet, the structured information might include species:dog, breed:Labradoodle, weight:26 pounds, and so on. If the topic is a credit card, it would have fields like name, card number, expiration date, and CVV code. A form is one kind of **tool**. The note is another, and the only one every pod has; the chat is a third, and optional like the form. Planned tools include a calendar, a drawing canvas and a map (see [Tools](#tools) below).

The app contains a pre-defined, non-user-editable taxonomy of **categories** with three branches. One is focused on helping organize the information in a person's personal life (Family, Home, Work, etc.), one on an organization's (Customers, Employees, etc.), and one on a pet's (Health, Care & Feeding, Records, etc.). Every category has a *template pod*, which may contain some starter content (or may be empty) and/or may have a schema for the structured fields and values that a pod of this category might contain.

A pod has a **name**. Sometimes this name is just a copy of the name of one of its categories, but usually the user gives the pod a name of their own choosing. The user may also leave it unnamed, in which case the app assigns `Untitled-N`, the lowest number not already used among their own pods (see [Naming, Renaming, and Sharing](app-behavior.md#naming-renaming-and-sharing) in app-behavior.md). A name need not be unique: a pod is always resolved by its stable id, never by its name.

A pod may carry **category tags** — each a `skos:Concept` individual in one of the app's pre-defined schemes that categorizes the pod's main topic (e.g. "Immediate Family", "Pets", "Things"). It may carry several, all from the one branch its pod space uses, and a pod with none is of the Custom (user-defined) category. Each category comes with a pre-defined template pod that supplies its starter content, and may include one or more pre-defined form types.

A pod sits in a **pod space**: the life it belongs to. Category tags say *what kind* of thing a pod is about, but not *whose*: a person's things and their mother's things are both Things. Pods about the user's own life — their relationships to other parties included — sit in their default space. To keep pods about someone else's life — a parent, a child, an employer, a pet — the user creates a space for that person, organization or pet, and the whole Person, Organization or Pet branch of the taxonomy is available inside it. See [Pod Spaces](#pod-spaces) and [Placing Pods in Spaces](#placing-pods-in-spaces) below.

A pod has a **creator**, which is the identity of the user who created it. This creator is automatically considered to be a pod **owner**. Any owner can promote another person who is a member to owner, or demote another owner. A pod owner has an elevated set of permissions for managing pod contents.

A pod can be **shared**. Any person who is a member of a pod can invite people, or services — a pod backup service, or the service of an organization compatible with The Mee Foundation's PDN protocols — to join the pod. If they accept the invitation, they gain access to the pod. Pods are dynamic, not static: any change made to a pod's shared contents by any member is visible to all members. Pods are self-contained. How a user organizes their pods — the pod space each sits in, their tags, and the persistent views built from them — is personal to that user and not shared: when a pod is shared, the sender's category tags travel with the invitation only as suggestions the recipient may adopt or ignore, and nothing about the sender's pod space travels at all. Two users' organization will be similar to the extent that both draw on the app's built-in taxonomy of categories.

Pods can be **linked**. Pods have globally unique identifiers (see [Pod Id](pod-databook.md#id)). This allows the note of a "source" pod to include a link to a "target" pod. The user can follow a link in a source pod if they also have access to the target pod. A note can also link to structured content inside its own pod — one of its tools, graphs, files, or attachments — and since that content travels with the note, every member can follow such a link.

### Diving Deeper

The Pod class splits into two disjoint kinds: `pod:TemplatePod`, a reusable, class-level *template* pod, and `pod:SharedPod`, an *actual* pod as every one of its members holds it alike. `pod:SharedPod` has one subclass, `pod:SecretPod`, which adds what one member holds of the pod that no other member ever sees. Every pod a user holds is typed `pod:SecretPod`, so the line between what a pod shares and what it keeps secret is the line between the two classes.

`pod:Pod` (below) and its subclasses model both kinds of content: what a pod's members share, on `pod:SharedPod`, and what each member keeps secret, on `pod:SecretPod`. Classification is each member's own: a pod's category tags and user tags, and the pod space it sits in, are secret, held on that member's own `pod:SecretPod` copy rather than as shared content (see [Tags](#tags) below, and [Pod Contents](app-behavior.md#pod-contents) in app-behavior.md), so two members of a shared pod can each tag it however they like without touching what the other sees.

<p align="center"><img src="images/pod-ontology/pod.png" alt="Pod hierarchy"></p>

A pod's note is displayed in the **Note area** (not the Attachments or Files area); clicking a link in it to a pod that doesn't exist yet creates a new pod for it, carrying no category tag — see [Wikilink-Triggered Pod Creation](app-behavior.md#wikilink-triggered-pod-creation) in app-behavior.md. See `pod:attachment` in [Pod Properties](#pod-properties) below for what counts as a pod's attachments, shown in the app's **Attachments area**, and `pod:CGraph` under [Graphs](#graphs) for its files, shown in the **Files area**.

#### Pod Properties

- **`pod:attachment`** — one of a pod's attachments, shown in the app's **Attachments area** (📎). Each value is a `sources:SourceItem` — in practice one of its concrete kinds, `sources:Image`, `sources:Document`, `sources:TextBlob` or `sources:Video` — describing the file by its media type, name, size, content hash and any text read off it (see [Sources Ontology](other-ontologies.md#sources-ontology)). Attachments are immutable, as a source item is: a correction is a new item. Attachments are the files every member of the pod receives: they are what travels with the pod when it is shared, and they are flat, like email attachments. **No party stands behind an attachment**: it carries no claimant, which is what separates it from a file (see [Graphs](#graphs)), a `sources:SourceItem` asserted in a graph, claimed by that graph's `pod:claimant` and travelling with it. A file the user asserts, such as an image of their own driver's license, is a file in one of their graphs; a file the pod's members simply share, which nobody asserts, is an attachment. The pod's note is not an attachment, keeping its special role and its own **Note area**, and another pod is never part of this one's content, even when the note links to it. Domain `pod:Pod`, range `sources:SourceItem` (referenced by name, no `owl:imports`), zero or more values (0..N). For a worked attachment in a shared pod, see [example.md](example.md#boston-hub-society).

Classification is kind-specific rather than sitting on `pod:Pod`: a `pod:TemplatePod` names the one concept it is a template for with `pod:category` (see [TemplatePod](#templatepod) below), and a `pod:SecretPod` carries its member's category tags, zero or more, with `pod:categoryTag` (see [Tags](#tags) and [SecretPod](#secretpod) below).

#### Documentation-only Properties

Two more concepts appear off `SecretPod` in `images/pod-ontology/pod.png`'s diagram, described here for their intended semantics, but documentation only — neither is an actual property declared in `pod.ttl`, and neither is ever reified as a triple in any real graph (see integrity.md's PNG-3 for this open, accepted discrepancy). The pod's note and chat are not among them: both are tools, `pod:Note` and `pod:Chat` (see [Tools](#tools) below).

- **`pod:metaNote`** — a member's own **meta note** about the pod, 1..1, drawn off `SecretPod`: a personal note in the same format as the pod's note (`pod:Note`), shown in the same Note area but secret to that member. It is per-member state in the member's own copy, its content projected into that copy's [pod graph](#the-pod-graph) alone, and never reaches another member, owner included — which is why it sits on `pod:SecretPod` rather than being a tool like the note, which is shared.

- **`pod:toolData`** — a placeholder, 0..1, drawn off `SecretPod`: data of the member's own about the pod's tools, kept in their copy and never shared. What it holds, and its target type, are not yet defined (see `notes/open-items.md`).

#### Tags

A pod can carry **tags**, shown in the app's **Tags area** — any number of each kind. Tags are what gathers pods: a user finds a set of pods by searching for a tag, and keeps a search they want to come back to as a **persistent view** — a stored tag query whose tags must all match (a logical AND), per-member, never shared, and app-level only, with nothing of it modeled in RDF (see [Persistent Views](app-behavior.md#persistent-views) in app-behavior.md). The same tag can appear on any number of pods, and a pod can carry tags of every kind at once.

Which kinds a user tags with is their own preference, and the model favors none. One user files every pod by category tag, another only by user tags, a third combines them, and a pod may carry neither. Each style is complete on its own: category tags bring template tools and broader-concept search, and user tags gather what the taxonomy does not. Because tags are per-member, members of the same shared pod may each tag it in a different style. For one user of each kind, see [example.md](example.md#three-ways-to-tag).

<p align="center"><img src="images/pod-ontology/tag.png" alt="Tag model"></p>

There are three kinds, and a tag's kind is carried entirely by which property holds it — there is no kind marker on the tag itself. All three properties have domain `pod:SecretPod`, since no tag is ever shared pod content, and so a `pod:TemplatePod` seeds no tags and none is ever cloned into a pod by [Lazy Instantiation](app-behavior.md#lazy-instantiation):

- **`pod:categoryTag`** (see [SecretPod](#secretpod) below) names a category concept — a `skos:Concept` from `podcat:PodCategoryScheme` or from an installed [category extension](#category-extensions)'s scheme. These are the one app-supplied tag vocabulary: the user picks from the taxonomy rather than typing. A pod carries any number, from different branches beneath its pod space's root if need be, but never from two different top concepts; a pod with none is of the Custom (user-defined) category. A pod matches a search for any concept that any of its category tags reaches.
- **`pod:userTag`** (see [SecretPod](#secretpod) below) is typed freely by the user — no list to choose from, no approval step, no restriction beyond being non-empty text.
- **`pod:moduleTag`** (see [ModuleTag](#moduletag) below for its three parts) is written by a member's own **module** for that module's own bookkeeping, never by a person. A module is software running in that one member's own instance on their behalf: the platform module behind a connector such as `pod:Contacts`, or an `s:AgentService` acting for that member. The app never shows these in the Tags area, and the user neither adds, edits, nor searches them: they are invisible to the user end to end, and only the module that wrote one ever reaches it, within its own `pod:tagNamespace`. See [Module Tag Access](app-behavior.md#module-tag-access) in app-behavior.md.

**Broader-category search and implied tags.** The category taxonomy is the only hierarchy in the model, and it is what makes a category-tag search broaden. Searching for a concept matches every pod tagged with that concept or with any concept narrower than it — following `skos:broader` transitively, and across an extension concept's `skos:broadMatch` into the core taxonomy. Read the other way, a pod tagged with a narrow concept is implicitly tagged with every concept above it, and the app shows those **implied tags** greyed out beside the explicit one. Only the concept the member chose is stored; implied tags are derived on demand and never asserted.

Where a set of pods shares a fact the data already models, a user tag is the wrong tool for gathering them: that fact is found by searching for the property itself, which needs no one to have remembered to apply a label; see [Finding Pods by Property](app-behavior.md#finding-pods-by-property) in app-behavior.md. A user tag is for what the data does not already model.

The hidden kind is what lets a module keep external state it must round-trip without inventing a parallel store for it. The `pod:Contacts` connector, importing a contact from Apple Contacts into a pod, records on that pod that the contact sat in an Apple Contacts *Group* called "Christmas List" — a fact the pod model has nowhere else to put, since a group is not one of the user's own category or user tags, not a topic, and not a member. Holding it on the pod is what makes the import **lossless** and the sync **bidirectional**: a later edit on either side can be carried back to the other, because the tool can still tell which group the contact came from.

**No tag is shared pod content.** Each member's tags live in their own copy of the pod and are never propagated to another member, which is what lets two members of one shared pod each classify it however they like. The three kinds differ only in what, if anything, crosses a share:

- **Category tags are per-member, offered as suggestions on share.** When a pod is shared, the sender's category tags accompany the invitation as suggestions, and the joining member adopts each or not (see [Joining a Pod](app-behavior.md#joining-a-pod) in app-behavior.md). If the recipient's app lacks the category extension a suggested concept comes from, the core concept that concept `skos:broadMatch`es is suggested in its place. After joining, adding or removing a category tag changes only the tagging member's copy.
- **User tags are secret.** A `pod:userTag` is never propagated and never sent, not even as a suggestion.
- **Module tags are secret, and reachable only by the module that wrote them.** A `pod:moduleTag` stays in the copy belonging to the member whose module wrote it, and only that module reads it back. They are kept back for meaning rather than for protection: each principal runs their own services independently, so a bookkeeping label written by one member's module means nothing to another member's instance running a different service, or none at all.

One consequence is that the same shared pod can legitimately carry different tags of every kind on each member's side, with nothing merging the two. Adding a category tag can still change shared content, though: when its concept has a template, the pod gains each tool that template declares and does not already carry, and since tools are shared content, that tool reaches every member even though the tag does not (see [Lazy Instantiation](app-behavior.md#lazy-instantiation) in app-behavior.md). Changing or removing a tag never removes a tool.

Tags apply to a pod as a whole; there is no way to tag an individual note, attachment, file, or tool within one. How a user searches their pods by tag, how the app writes a tag, and what a user cannot do with one are described in [Finding Pods by Tag](app-behavior.md#finding-pods-by-tag) in app-behavior.md.

### Pod Spaces

A category tag says what kind of thing a pod is about, never whose. A user's things and their mother's things are both `podcat:Things`, and a search for Things would mix the two. A **pod space** supplies the missing half: every pod sits in exactly one, and the space says whose life the pod belongs to.

A user has one **default space**, rooted at `podcat:Person`: their own life, named with their own name. Every other space is one the user creates for a person, an organization or a pet they keep pods about, and names as they like — typically that party's name. A space is rooted at one of the taxonomy's three top concepts, chosen when it is created: `podcat:Person` for a person's life, `podcat:Organization` for an organization's, `podcat:Pet` for a pet's. Inside it, that whole branch is available again: a space for the user's mother has its own Things, Travel, Family and the rest, used exactly as the user's own space uses them. Every category tag of every pod in a space must fall under the space's root, by `skos:broader` transitively or an extension concept's `skos:broadMatch`.

A space may also name its **subject**: the party whose life it holds, as an IRI, just as `pod:formTopic` names what a form is about. A user reading a space's name knows whose it is; the subject is what lets software know it too. It is optional on every space but the default — a space is still a space without one — and when present it is a person for a Person-rooted space, an organization for an Organization-rooted one, or a pet for a Pet-rooted one, never a vehicle, a document or any other thing, since the taxonomy has a branch only for those three kinds of life. The default space's subject is the user themselves, and it is the one space whose subject that is.

Which space a given pod belongs in is set out in [Placing Pods in Spaces](#placing-pods-in-spaces) below.

Spaces are independent of one another and of every pod. A space for the user's mother and one for her sister are two spaces side by side, related by nothing in either; that the two women are sisters is recorded in a graph, where every relationship is. Spaces form a flat set, and so do the pods in a space. What connects a space to the pods about its party in other spaces is only a match, never a stored link: the space's `pod:spaceSubject` and a pod's `pod:formTopic` or member `pod:subject` naming the same IRI, which the app computes on demand and shows as a link from the pod to the space (see [Space Links](app-behavior.md#space-links) in app-behavior.md).

Placement is per-member, exactly as tags are: each member puts a shared pod in a space of their own, and moving it changes only their copy. When a pod is shared, nothing about the sender's space is sent: the joining member picks a space of their own for it, by the same [rule](#placing-pods-in-spaces) (see [Joining a Pod](app-behavior.md#joining-a-pod) in app-behavior.md). A tag search and a persistent view are scoped either to all spaces, where a new user starts, or to one space the user picks (see [Finding Pods by Tag](app-behavior.md#finding-pods-by-tag)).

#### Properties

- **`pod:PodSpace`** — the life a set of a user's pods belongs to. A flat set of pods, not itself a pod, holding no content of its own, taking no part in the `pod:Pod` hierarchy, and linked to no other space.
- **`pod:space`** — the space a pod sits in. An `owl:ObjectProperty`, domain `pod:SecretPod`, range `pod:PodSpace`, exactly one value. Per-member state, never shared pod content.
- **`pod:spaceRoot`** — the top concept a space is rooted at, `podcat:Person`, `podcat:Organization` or `podcat:Pet`, and so the branch of the taxonomy its pods are tagged from. An `owl:ObjectProperty`, domain `pod:PodSpace`, range `skos:Concept`, exactly one value. The default space's is always `podcat:Person`.
- **`pod:spaceName`** — the space's name, chosen and freely renamed by the user; the default space's is the user's own, which the app marks "(default)". An `owl:DatatypeProperty`, domain `pod:PodSpace`, range `xsd:string`, exactly one non-empty value. Need not be unique, a space being resolved by its IRI.
- **`pod:spaceSubject`** — the party whose life the space holds: a `p:Person` for a Person-rooted space, an `o:Organization` for an Organization-rooted one, a `pets:Pet` for a Pet-rooted one. An `owl:AnnotationProperty`, domain `pod:PodSpace`, range `xsd:anyURI`, at most one value. The default space's is the user themselves.

In this repo's development scaffolding, a pod in any space but the default records that space in its pod DataBook's `tpod.space` mapping — the space's id, name, root and subject; see [The `tpod` Block](pod-databook.md#the-tpod-block) in pod-databook.md.

For the worked example — a space for the user's daughter, one for their mother, an Organization-rooted one for their employer, and a Pet-rooted one for their cat — see [example.md](example.md#pod-spaces).

### Placing Pods in Spaces

> **Principal.** A pod's **principals** are the parties (people, organizations or pets) whose own lives it is part of: the ones it is *for* or *belongs to*, not the ones merely helping to run it. Placement turns on one question, *whose life is this pod part of?*, and the pod goes in its principal's space. Finding a pod's principals is the central step in placing it, but only one step: the sections below also determine its *matter*, from which the principals are derived, and then choose among the candidate spaces.

> **Matter.** A pod's **matter** is what it is about, taken as a whole, and it takes **exactly one of four values**: a party outside the pod's own parties (the pod's parties being its members that are people or organizations), a thing, an (arrangement or event), or the relationship of the pod's own parties. The matter answers *what is this pod about?*; the principals answer *whose life is it part of?*. The two come apart, so a pod about a child's relationship and a pod about the child's health share a matter but not principals. The full list and the derivation are under **Matter, in full** below.

**The test.** A pod's category tag is what usually says whose life it is part of. Every category is implicitly possessive: Things, Health & Wellness, Employees and Immediate Family are always *someone's*. So the test is to put a space's subject in front of the pod's tag — "⟨subject⟩'s ⟨category⟩" — and the pod belongs in the space where that reads true. A pod recording a child's height, tagged Health & Wellness, reads as *the child's* health, so it goes in the child's space. A pod about the child, tagged Immediate Family, reads as *the user's* immediate family, so it goes in the user's default space.

**What each space holds.** The default space is the user's own life, and that life includes the user's relationships: the parties in it are kept under the Family (Pets included), Friends & Others, Work, Groups and Companies branches of `podcat:Person`. A space for another party holds that party's life as the user keeps it, read the same way: their own doctor is *their* Primary Care Physician, their car *their* Things. The user can appear in another party's space too, where they figure in that life — as an organization's employee, for instance.

What follows from this:

- **Each party's relationship pod goes in the default space.** For a party the user deals with, there is typically one pod tagged with what that party is to the user — Immediate Family, Pets, Friends & Others, Work, a group, a company — with the party as its form topic or as one of its members. It holds whatever the user chooses to keep about them: name, contact details, birthday, preferences, notes and anything else. It is the one pod most parties ever need, and it stays in the default space even after the user creates a space for that party.
- **Pods about a party's own life go in that party's space**, whatever kind of information they hold: their health and the providers who care for them, their possessions, their finances and accounts, their schooling, their travel, their identity documents. A child's passport is the child's Government record, not the parent's, and a parent's car is the parent's Things. The same holds in the other branches: a pet's medical care and feeding go in the pet's space, an organization's employees and customers in the organization's.
- **Who a pod is about does not decide; whose life it is part of does.** A pod can be about another party and still be part of the user's life: a pod planning a friend's birthday party is the user's Occasions, and a pod about the user's own doctor is the user's Primary Care Physician. Both go in the default space. Conversely, the same party can be the topic of a pod in each space — once as the user's relation, once in their own life.
- **A space is for a life the user helps run, not for everyone the user knows.** A space for a party is worth creating once the user keeps pods about that party's own life — typically a child, an aging parent, a pet or an employer — and not before. Everything else the user knows about a party goes in the relationship pod, so most parties never need a space.
- **Placement is of pods, not claims.** The same claim about a party may be made in their relationship pod, in a pod in their space, or in both: the relationship pod holds whatever the user chooses to keep about them, and a pod about the party's own life holds what that pod is for. Each claim is made separately, in its own graph, and the model keeps no link between them. How the app helps the user update all, some or none of them is described in [Editing a Claim Made in Several Pods](app-behavior.md#editing-a-claim-made-in-several-pods) in app-behavior.md.
- **A pod with no category tag has no category to read.** Its principals come from its matter alone: the parties themselves when the matter is their relationship, otherwise whoever the matter serves, the user by default (see [The Placement Rules](#the-placement-rules)). Any space accepts it.

The app enforces only part of this test — that every tag falls under its space's root — and helps with the rest; see [Pod Spaces](app-behavior.md#pod-spaces) in app-behavior.md. The placement rules are stated in full, with the factors they weigh, in [The Placement Rules](#the-placement-rules) below. For the rule applied to a worked example, see [example.md](example.md#placing-pods-in-spaces).

#### The Placement Rules

Everything below is read from the copy of the pod held by the member doing the placing, called **M** here, since placement is per-member exactly as tags are. Nothing in it is stored: every factor is derived from data a pod already carries, and the word *factor* is used so that none is mistaken for a claim, a property or a field.

> **Principal** (defined at the top of this section): the party whose life the pod is part of. The pod goes in its principal's space, or in M's default space when M is among them. The steps below determine the matter, derive the principals from it, and then pick the space.

> **Matter** (defined at the top of this section): what the pod is about, exactly one of four values, listed under **Matter, in full** below.

**The factors.**

| # | Factor | Values | Decides? |
|---|---|---|---|
| F1 | **Parties among the members** — the members that are people or organizations; a service member (a backup service, a website, a provider's service) is never a party itself, though the organization behind a provider service is one in its place | one (M alone), two, three or more | Not by itself. It is evidence for the matter (F2) when nothing else, the Note, Chat and other tools' content included, says. |
| F2 | **Matter** — what the pod is about (defined above) | one of four: a party outside the pod's own parties, a thing, an (arrangement or event), or the relationship of the pod's own parties | Yes |
| F3 | **Tag kind** of M's category tags | *relationship* (under Family (Pets included), Friends & Others, Work, Groups and Companies, which hold the parties the user deals with; an extension concept counts by the core concept its `skos:broadMatch` names), or *life-aspect* (every other tag: Health & Wellness, Finances, Government, Things, Vehicles, Trips, Occasions and the like), or none | Yes: it says how the matter is read, and signals the matter when no form topic does |
| F4 | **Principals** of the matter — the parties whose lives it is part of (defined above) | M, one other party, or several | **The deciding factor** |
| F5 | **M's standing**, which follows from F4 | a *principal* when M is among the principals, otherwise a *steward* running someone else's affair (a parent, a caregiver) | Yes: a steward's pod is not part of the steward's own life |
| F6 | **Tag root** — `podcat:Person`, `podcat:Organization` or `podcat:Pet` | one per tag | Filters the candidate spaces; the app enforces it |
| F7 | **M's spaces and their subjects** | the default space and any M created | Supplies the candidates |

Not factors: who created the pod, who owns it, who claimed its graphs, how many tools it carries, who it is shared with, and M's own user tags. Two pods that differ only in these are placed alike.

**Matter, in full.** A pod has one matter, or one per form topic when its forms differ, its principals then being those of all of them together. It is **exactly one of these four, and no other**:

- **A party** — a person, an organization or a pet outside the pod's own parties.
- **A thing** — a vehicle, a document, an account.
- **An (arrangement or event)** — an *event* is a bounded occurrence (a dinner, a wedding, an appointment, a trip); an *arrangement* is a standing agreement or setup that continues (a marriage, a joint account, a care plan, a lease). They are one value because the placement rules never tell them apart.
- **The relationship** — of the pod's own parties; what a two-party pod with an empty Note is about.

The matter is not `pod:formTopic` (one form's topic, though the first thing it is derived from), not the pod's name or category tag (though the tag helps read it), and not the derived subject that links a pod to a space (see [Space Links](app-behavior.md#space-links) in app-behavior.md). It is derived, first match winning:

1. **Form topic.** If a form tool's `pod:formTopic` is not one of the pod's parties, the matter is that topic.
2. **Note, Chat and other tools.** Otherwise, if the pod's Note (`pod:Note`), its Chat (`pod:Chat`) when it has one, or the content of any other tool it carries (a form, calendar, canvas or map) makes plain what the pod is about, that is the matter, one of the four values.
3. **Relationship tag, or no tag.** Otherwise, if M's category tags are all of the *relationship* kind, or there are none, the matter is the **relationship** of the parties: M's own affairs when M is the only party, the two parties' relationship for two, the group for three or more.
4. **Anything else.** Otherwise the matter is the thing the tag names, shared by the parties.

What the Note, Chat and other tools hold is evidence the Assistant reads (see [assistant.md](assistant.md)), never a stored field, and it never overrides a form topic outside the parties. A Note about what the parties will cook, buy and eat for a holiday dinner makes the matter an event, so an untagged two-party pod is an event pod rather than a relationship pod.

So a two-party pod with no outside form topic is a relationship pod when it is untagged or tagged with a relationship, and a pod about a project the two share when it is tagged with a life-aspect tag such as Trips or Occasions, carries a form whose topic is the project, or has a Note or Chat that says so: the same two parties, a different matter, and so potentially a different space.

**Finding the principals.** A principal is a party, not a space: a space is the container M files a pod in, and its `pod:spaceSubject` names one party. Placement matches a pod's principals to a space whose subject is one of them; the default space's subject is M. A principal is also not a `pod:owner` (a pod's administrators) and not necessarily a member: a principal may hold no copy of the pod, and a member who only helps may be no principal. Principals are derived from the matter and the tag kind:

| Matter (or tag branch) | Principals |
|---|---|
| anything under a tag from the **Organization or Pet branch** | **the organization or pet whose life the tag names**: the matter itself when it is that party, otherwise the one the user says (an employee record of M is part of the employer's life) |
| a relationship (M alone, two parties, or a group), or a thing a tag names (step 4) | the parties themselves, **M included** |
| a party outside the pod's own parties, under a *relationship* tag | **M** — the party is in M's life ("M's Immediate Family") |
| a party outside the pod's own parties, under a *life-aspect* tag describing that party's own life (Health & Wellness, Government) | **that party** |
| a thing or an arrangement or event named by a form topic or by the Note, Chat or other tools (a vehicle, an account, a document, an appointment, a trip), a provider party (a doctor), or any matter in an untagged pod | whoever it serves or belongs to: **M**, unless the user says another party; a thing the user says other parties share with M (a trip with the pod's other member, a marriage to someone who is no member) has them as principals too. A party is a principal only if the matter serves or belongs to them: one who merely backs it, such as a co-signer, guarantor or payer who neither uses nor holds the thing, is a steward, not a principal. A field such as `ma:forPatient` is evidence of this; the placement hint and the Assistant surface it |

The last row, and the first when the matter is not itself the organization or pet, are the one input the data cannot always supply, and the single judgment the rules leave: *whose is this?*

**The rule.** A pod sits in the space of its principal. If M is among the principals, that is M's default space. As a procedure:

1. **Candidates.** The candidate spaces are M's spaces whose root is the root of the pod's tags (F6). An untagged pod may go in any space.
2. **M is a principal.** The pod goes in the **default space**, whenever the default is a candidate. This settles a matter that belongs to several lives at once — a joint account, a trip with a child, a marriage — in favor of the default space, even when another principal has a space of their own.
3. **Otherwise** — M is only a steward, or the default cannot hold the tag, as a tag from the Organization or Pet branch cannot sit in a Person-rooted default space — the pod goes in the candidate whose subject is a principal: a child's space for a steward's pod about the child's health, an employer's space for the employee record of M.
4. **No candidate's subject is a principal.** The pod is misplaced, and the user is offered a new space for the principal — worth creating only for a life the user helps run (see "A space is for a life the user helps run" above). If several principals each have a space and M is none of them, the user picks one.

The plain-language test above — "⟨subject⟩'s ⟨category⟩" — is steps 2 and 3 read aloud. For the factors and steps applied to every pod of a worked example, see [example.md](example.md#placing-pods-in-spaces).

### TemplatePod

A `pod:TemplatePod` individual, identified by its own `pod:category` value naming a category concept, serves as a **pod template** — a reusable, typically empty shape the application applies to a pod when a member adds a category tag naming that concept (see [Lazy Instantiation](app-behavior.md#lazy-instantiation) in app-behavior.md); finding the template for a given category tag is a reverse lookup (which `pod:TemplatePod` carries this concept as its `pod:category` value?), since `pod-categories.ttl` carries no forward pointer of its own. Such a pod is typed `pod:TemplatePod` only. An ordinary, already-instantiated pod is typed `pod:SecretPod` (and so `pod:SharedPod`) instead, carrying real member composition, creator, and content. `pod:TemplatePod` and `pod:SharedPod` are disjoint: a template pod is never also typed `pod:SharedPod` or `pod:SecretPod` — see [Pod Ontology File](#pod-ontology-files) below.

#### Properties

- **`pod:category`** — the category concept this template is for: a genuine `skos:Concept` individual, not a class, normally one in `podcat:PodCategoryScheme` (`pod-categories.ttl`) or one in a [category extension](#category-extensions)'s own scheme. Exactly one value on every `pod:TemplatePod` but one — the exception being `ctpl:UserDefinedTemplatePod`, which carries none and supplies the member baseline of a pod created with no category tag. Domain `pod:TemplatePod` only: `pod:category` never appears on a `pod:SharedPod`, whose classification is each member's own `pod:categoryTag` values, on `pod:SecretPod`, instead. A `pod:categoryTag` value is what the reverse lookup `?tc pod:category X` starts from. An `owl:ObjectProperty`, range `skos:Concept` (referenced by name, no `owl:imports`), at most one value (0..1) — see [Pod Ontology Files](#pod-ontology-files) below.

When a member adds a category tag whose concept has a template carrying a `pod:memberShape` value, or declaring a tool carrying a `pod:formShape` (see [Lazy Instantiation](app-behavior.md#lazy-instantiation) in app-behavior.md), the app sets each graph it creates from that template to the `pod:shape` value whichever of the two applies — a pod stores no shape of its own (see [SecretPod](#secretpod) below). The pod gains one live `pod:tool` per tool the template declares that it does not already carry.

- **`pod:memberShape`** — links a `pod:TemplatePod` individual to the `sh:NodeShape`(s) describing the content expected of a `pod:member` graph created from this template, and sets that graph's own `pod:shape` value — e.g. `ctpl:PassportTemplatePod` (which also carries `pod:category podcat:Passport`) carries `pshapes:ContactInfoShape`; its real document shape, `idocshapes:PassportShape`, is instead the `pod:formShape` of the tool it declares, since a Passport is a form tool's content (see `pod:declaresTool` below). An `owl:ObjectProperty`, domain `pod:TemplatePod`, range `sh:NodeShape`, zero or more values, no fixed upper bound.

- **`pod:declaresTool`** — names the tools a pod gains when tagged with this category, each value a `pod:Tool` node carrying its own `pod:formShape` and nothing else — e.g. `ctpl:MedicalAppointmentTemplatePod` (which also carries `pod:category podcat:MedicalAppointment`) declares one `pod:Form` carrying `mashapes:MedicalAppointmentRecordShape`. An `owl:ObjectProperty`, domain `pod:TemplatePod`, range `pod:Tool`, zero or more values, no fixed upper bound.

  Presence or absence is the whole of what a template says about tools: there is no boolean flag declaring whether a pod tagged with this category gains a tool, because declaring the tool already says it, and a second statement could only ever disagree with the first. 22 of the 155 templates declare a tool. One declares a `pod:Browser` connector: `ctpl:IdVerificationTemplatePod`, since every pod tagged with that category exists to hold the credentials a provider issues; the connector goes on the tagging member's own copy, not the shared pod (see [Connectors](#connectors)). The other 21 each declare a `pod:Form`, and 18 of those name the shape of a reified document, account, or organization record: `ctpl:PassportTemplatePod`/`ctpl:SSNTemplatePod`/`ctpl:BirthCertificateTemplatePod`/`ctpl:DriversLicenseTemplatePod` (a government-issued identity document or identifier); `ctpl:MarriageLicenseTemplatePod` (a marriage record — the license and the certificate it becomes); `ctpl:MedicalAppointmentTemplatePod` (an appointment record); `ctpl:PetTemplatePod`/`ctpl:PetProfileTemplatePod`/`ctpl:PetMedicationsTemplatePod` (a pet's own profile, both for the bare `podcat:Pet` top concept and for `podcat:PetProfile`, and its medications); `ctpl:VehicleProfileTemplatePod` (a vehicle); `ctpl:CompaniesTemplatePod`/`ctpl:TravelProviderTemplatePod`/`ctpl:HomeProviderTemplatePod` (the service or loyalty account held with a company, a travel provider, or a landlord or utility serving a home, all three `sashapes:ServiceAccountShape`); `ctpl:BankingPaymentsTemplatePod` (a service account, a debit card and the checking account it draws on, all three shapes on one tool); `ctpl:HomeTemplatePod` (a residence, current or previous); `ctpl:TripsTemplatePod` (a trip itinerary); and `ctpl:GroupsTemplatePod`/`ctpl:OrganizationTemplatePod`, whose tool's topic is an organization's own profile — a society or association a person belongs to, and the bare `podcat:Organization` top concept standing for an organization such as an employer. The remaining 3 name a shape for a more modest pattern, every property optional: `ctpl:HealthWellnessTemplatePod` (physical characteristics — height, eye color, hair color), `ctpl:PrimaryCarePhysicianTemplatePod` (a physician's medical specialty), and `ctpl:PetsCareAndFeedingTemplatePod` (a pet's own identifying properties, reused from `pets:Pet`). The other 133 declare none: `ctpl:FamilyTemplatePod`, its three relative children, `ctpl:OthersTemplatePod`, every other templated category (each purely organizational, with no document, account or record content of its own — see TTL-6 in integrity.md, which requires every `pod-categories.ttl` concept, the three top concepts included, to have a template), plus `ctpl:UserDefinedTemplatePod` (the fallback for a pod with no category tag, likewise with nothing beyond a contact-info member).

  What a template declares constrains only what Lazy Instantiation produces, never what the resulting pod may later hold: **any** pod may gain further tools at any time, as many as the user likes, whatever its categories' templates say. The user picks such a tool's own shape themselves, from the app's full list rather than from anything a category declares — see app-behavior.md's [Adding a Tool](app-behavior.md#adding-a-tool) — so neither a category's `pod:TemplatePod` nor integrity.md's TTL-4 constrains which shape it uses. A category that declares no tool offers no shape hint either.

### SharedPod

A `pod:SharedPod` is an actual pod as every one of its members holds it alike — one of the two disjoint kinds of an abstract `pod:Pod`, the other being `pod:TemplatePod`. It carries what is shared with every member: `pod:creator`, `pod:owner`, `pod:member` and one or more `pod:tool` values — the pod's note, and any optional tools — alongside the attachments it inherits from `pod:Pod`. What one member alone holds of the pod is on its subclass, [`pod:SecretPod`](#secretpod). There is no pod with no member content; a pod with nothing substantive to say yet still carries a minimal stub `pod:member` entry (claimed by and about `:Self`, who is then also that pod's sole `pod:owner`) rather than omitting member content altogether.

There is no subclass for a pod with a topic. Every pod is *about* something — a two-member pod with no tool but an empty note is about the relationship between its two members, and a pod whose note is about taking care of a pet is about taking care of that pet — so "has a topic" could never distinguish one kind of pod from another. What varies is which tools a pod carries beyond its note — a chat, structured content in a form, and so on: that is what `pod:tool` records, as a set of tools rather than as a type. See [Tools](#tools) below.

Reusable class-level templates (`pod-category-templates.ttl`) are the exception: each is typed solely `pod:TemplatePod`, never `pod:SharedPod` — the two are disjoint, so a template pod carries no member composition of its own and is never a `pod:SecretPod` either.

#### Properties

- **`pod:member`** — one or more values, required, no fixed upper bound. It is a list of `pod:MemberGraph`s (see [Graphs](#graphs) below for details). For an N-member `pod:SharedPod`, there are N subjects (one per member) and between N and N² `pod:MemberGraph`s. The floor of N `pod:MemberGraph`s obtains if each member self-asserts information about themselves but makes no claims about any other member. The ceiling of N² obtains when every member makes claims about every other member. In practice, we expect the number to be on average only slightly above N.

- **`pod:creator`** — required, exactly one value. Identifies who created this pod's content: a single `p:Person`. A pod is always created by a human, never by an `s:Service` and never by an `o:Organization`, whose participation in a pod is always through the `s:ServiceProvider` it provides.

- **`pod:owner`** — one or more values, required, no fixed upper bound. Identifies which of the pod's members hold the owner role, as opposed to the regular (non-owner) member role every other member defaults to. Always includes `pod:creator`'s own value — the creator is always the pod's initial (and, until any promotion, sole) owner — and any current owner may promote any other current regular member (a `p:Person`, never an `s:Service` — the same person-only range `pod:creator` uses) to owner, or demote another owner back to regular-member status — the `sh:minCount 1` floor keeps a pod's last remaining owner from being demoted. A claim is immutable at the PDN layer, so a member creates, reads, and deletes their own claims but never updates one — a correction is a retraction plus a fresh claim, which the app surfaces to the user as an ordinary edit. What an owner may do that a regular member may not is set out in [Permissions](app-behavior.md#permissions) in app-behavior.md.

### SecretPod

A `pod:SecretPod` is a `pod:SharedPod` as one member holds it: the shared pod plus what that member alone holds of it, which no other member ever sees, owner included. Every pod a user holds is typed `pod:SecretPod`, each member's copy being one such individual. It carries the `pod:space` the member keeps the pod in (see [Pod Spaces](#pod-spaces) above), the member's own `pod:connector`s (see [Connectors](#connectors) below), the three tag properties `pod:categoryTag`, `pod:userTag` and `pod:moduleTag`, and, documentation only, the member's `pod:metaNote` and `pod:toolData` (see [Documentation-only Properties](#documentation-only-properties) above). Nothing on it is ever sent as pod content; the one crossing point is that a sender's category tags accompany an invitation as suggestions only. A `pod:SharedPod` not also typed `pod:SecretPod` is the shared part alone — what a joining member receives before choosing a space or tags of their own (see [Joining a Pod](app-behavior.md#joining-a-pod) in app-behavior.md).

A secret tag can still change shared content: adding a category tag gives the pod, by [Lazy Instantiation](app-behavior.md#lazy-instantiation), each tool the tag's template declares, and tools are on `pod:SharedPod`, so the tool reaches every member though the tag does not.

#### Properties

- **`pod:categoryTag`** — the category concept the member has tagged this pod with: a genuine `skos:Concept` individual, not a string and not a class, from `podcat:PodCategoryScheme` or an installed [category extension](#category-extensions)'s scheme. Zero or more values, every one of them reaching the `pod:spaceRoot` of the pod's own `pod:space` — several may come from different branches beneath that root, Family and Things say, but never from two different top concepts — and a pod with none is of the Custom (user-defined) category, a display convention rather than a concept. Only the concepts the member chose are stored — every broader concept is an implied tag, derived on demand (see [Tags](#tags) above). Per-member state, never shared pod content, so members may tag the same pod differently: when the pod is shared, the sender's category tags accompany the invitation as suggestions only, each adopted or not (see [Joining a Pod](app-behavior.md#joining-a-pod) in app-behavior.md). Adding one naming a concept that has a template triggers [Lazy Instantiation](app-behavior.md#lazy-instantiation): the pod gains each tool that template declares and does not already carry. Removing one never removes a tool, the removed tag's tools included. An `owl:ObjectProperty`, domain `pod:SecretPod`, range `skos:Concept` (referenced by name, no `owl:imports`), zero or more values (0..N).

- **`pod:userTag`** — a free-text tag the user minted themselves. Unconstrained beyond being a non-empty string: there is no vocabulary, scheme, or registry a value must belong to, and neither the ontology nor the app supplies a list to pick from — the user simply types what they want. Repeating one string across several pods is the entire point, since that is what lets a single search gather them all; what integrity.md's YAML-9 flags is only the same value repeated within this one property on a single pod. Secret: it lives only in the tagging member's own copy of the pod, is never propagated to another member, and is never sent as a suggestion when the pod is shared. An `owl:DatatypeProperty`, domain `pod:SecretPod`, range `xsd:string`, zero or more values, no fixed upper bound.

- **`pod:moduleTag`** — a tag written by one member's own module — a connector such as `pod:Contacts`, or an invited `s:AgentService` — for that module's own bookkeeping, rather than by a person. Each value is a `pod:ModuleTag` node rather than a literal, carrying exactly one `pod:tagNamespace`, one `pod:tagKey` and one `pod:tagValue` (see [ModuleTag](#moduletag) below). That structure is what keeps two modules' labels from colliding: the namespace is a DNS domain the writing module's own developer controls, so no registry has to arbitrate between them and no module has to remember to prefix itself by hand. *Hidden* from the user end to end: the app never shows these in the pod's tag display alongside its `pod:userTag` values, and the user's own tag search never matches them either. Only modules (services and tools) reach them, through the app's Pod Interface, and each module reaches only its own — every operation there is scoped to the `pod:tagNamespace` the calling module's developer controls. Like every tag, a `pod:moduleTag` value is local to the instance that wrote it and is never propagated to another member when the pod is shared — and unlike a category tag, it is never offered as a suggestion either. The reason is meaning, not privacy: each principal's device hosts and runs its own modules independently, so bookkeeping written by one member's module means nothing to another member's instance running a different module, or none. Its consequence is that the same pod can legitimately carry different `pod:moduleTag` values on either side of a share, with nothing merging the two. One more follows from the value being a node: two identical tags do not collapse the way two identical literals do under RDF's set semantics, so a module adding a tag checks for a matching triple itself rather than relying on the graph to deduplicate for it. See [Tags](#tags) above. An `owl:ObjectProperty`, domain `pod:SecretPod`, range `pod:ModuleTag`, zero or more values, no fixed upper bound.

Note: none of the three is ever carried by a `pod:TemplatePod` — their domain is `pod:SecretPod` deliberately, so no tag is ever cloned into a pod by [Lazy Instantiation](app-behavior.md#lazy-instantiation); every tag is applied by a member to the real pod. A template's own `pod:category` is a different statement from a member's tag: it names the concept the template is for, and is what the reverse lookup from a `pod:categoryTag` value lands on.

Note: A pod stores no shape of its own, and its category tags are no reliable guide to one: tags are per-member, can be added or removed over time, and members may tag the same pod differently. Each graph's own `pod:shape`, recording the shape it was created with, is the validation authority instead, set when the graph was created from the templates that supplied it — every `pod:memberShape` of the templates the pod's category tags reach, for a `pod:member` graph, or the `pod:formShape` of the matching declared tool for a tool's own graph.

### ModuleTag

A `pod:ModuleTag` is one module-written tag on a `pod:SecretPod`: a namespaced label, recorded as a node rather than a literal so that the writing module's identity travels alongside the label instead of being encoded into it by a convention nothing enforces. It takes no part in the `pod:Pod` hierarchy — it is a value node `pod:moduleTag` points at, with no `rdfs:subClassOf` of its own — and is never shared between pods or reused: each `pod:moduleTag` value is its own node, and removing the tag removes the node with it. In practice it is a blank node, since a tag node has no identity worth naming and a pod DataBook's frontmatter has nowhere to mint an IRI; a named individual is equally legal.

The division of labor between its three parts is what makes one module's bookkeeping both legible and collision-free: the namespace separates developers from one another, the key separates one kind of recorded fact from another within a single developer's own module, and only the value is free-form.

#### Properties

- **`pod:tagNamespace`** — which module wrote this tag: a DNS domain the writing module's own developer controls, written in reverse-DNS order — two or more lowercase labels, e.g. `foundation.mee.applecontacts` — the same registry-free namespacing convention Java packages, Apple's uniform type identifiers, and D-Bus names already use. It is the *developer's* domain, not the external system's: an Apple Contacts connector written by Mee namespaces itself under `mee.foundation`, because a domain is only proof against collision for whoever actually controls it, and naming the synced system instead would be first-come squatting on a name nobody holds. Two competing connectors for one external system therefore write different namespaces for the same underlying fact, which costs nothing — a `pod:moduleTag` never propagates on a share, and the module that wrote a tag is the only one that ever reads it back. Lowercase is required rather than merely conventional: DNS is case-insensitive, so accepting `Foundation.Mee` would admit a second spelling of one namespace and silently split a module's own tags into two sets. Nothing links this string to an `s:AgentService` subclass, and nothing should — a third-party developer's module has no class in `service.ttl` to point at, and a tag has to stay interpretable without loading `service.ttl` at all. An `owl:DatatypeProperty`, domain `pod:ModuleTag`, range `xsd:string`, required, exactly one value.

- **`pod:tagKey`** — what kind of external fact this tag records, within its own namespace: e.g. `group` for the Apple Contacts *Group* a synced contact sat in, or `recordID` for the external record's own identifier. A letter followed by letters, digits, underscores or hyphens, with no dot, so a key can never be mistaken for a further namespace segment. The key exists so that one module can record several kinds of fact about a pod without encoding the kind into the label — which would be the same collision problem one level further down, inside a string something would then have to parse. Only the namespace/key pair has to be unique to one module's own vocabulary; the pair is deliberately *not* unique on a single pod, since a contact sitting in three Apple Contacts Groups is three tags sharing one namespace and one key, differing only in `pod:tagValue`. An `owl:DatatypeProperty`, domain `pod:ModuleTag`, range `xsd:string`, required, exactly one value.

- **`pod:tagValue`** — the label itself, the free-form payload the writing module needs to round-trip, e.g. the Apple Contacts Group name `"Christmas List"`. Free-form is the point: the namespace and key have already done all the qualifying, so nothing about the external system's own naming has to be escaped, abbreviated, or encoded to fit — a value may contain spaces, punctuation, and a slash, none of which can be confused for structure, since the structure lives in sibling properties rather than in this string. Constrained only to a non-empty, single-line string with no leading or trailing whitespace — surrounding whitespace is rejected for the same reason it is on `pod:userTag`, since a padded label silently fails to match its own unpadded twin in a search. No user-facing search ever matches this string, though — only the writing module reads it back, within its own namespace. An `owl:DatatypeProperty`, domain `pod:ModuleTag`, range `xsd:string`, required, exactly one value.

### Tools

A **tool** is an object a pod carries for every one of its members that adds a capability to it — its note, a chat, a form, a calendar, a drawing canvas, a map. Each kind brings two things at once: its own data format inside the pod, and its own contribution to the app's UI — the note's is the Note area, the chat's the Chat area. Tools are shared content: a pod carries them via `pod:tool` on `pod:SharedPod`, and every member holds the same ones. The note (`pod:Note`) is the one **required** tool: every pod has exactly one, created with the pod and never removed. Every other tool, the chat (`pod:Chat`) included, is **optional**, and a pod with nothing but its note is the ordinary case, not a lesser kind of pod. A link from one member's copy to something on their own device is not a tool but a [connector](#connectors). A tool is not a member of the pod, and the pod's Attachments area, Files area, Tags area and Member Info are not tools: every pod has them, and none is a tool's contribution. Six kinds are defined — `pod:Note`, `pod:Chat`, `pod:Form`, `pod:Calendar`, `pod:Canvas` and `pod:Map`. Every tool projects its content into the [pod graph](#the-pod-graph); `pod:Form` is the one whose suggested vocabulary is settled, the vocabulary for the note's and the chat's content is not yet defined, and the other three are deliberate extension points, awaiting a data format. A pod gains whatever tools the templates of its category tags declare, and the person may add more at any time. The ontology models only the data format; what a tool contributes to the interface is app-level, and [app-behavior.md](app-behavior.md) describes it.

<p align="center"><img src="images/pod-ontology/tool.png" alt="tool and connector hierarchies"></p>

A live tool — one a pod carries via `pod:tool` — is named by its own IRI, and that IRI is its id: minted when the tool is created, opaque, globally unique, and fixed for the tool's lifetime. It is what a block link in the pod's note resolves by, so renaming or reordering a pod's tools never retargets one. A tool a template declares via `pod:declaresTool` is anonymous: it is never a link target, and the live tool cloned from it is given a fresh id. See [Tool Ids](pod-databook.md#tool-ids) in pod-databook.md.

Six tool classes are defined. `pod:Note` is the pod's note — a rich-text document with Markdown-like formatting that every member may edit concurrently, carrying pod links and block links (see [Note Area](app-behavior.md#note-area) in app-behavior.md); no template declares one and the Add Tool action never offers one, since every pod already has it. `pod:Chat` is the pod's chat — a single group stream visible to every member (see [Chat Area](app-behavior.md#chat-area)); a pod carries at most one, added by a member or declared by a category template. Both carry no properties yet: each projects its content into the pod graph, but the vocabulary suggested for it is not yet defined. `pod:Form` is the one whose suggested vocabulary is settled, its graphs being its format: its data is graph DataBooks — one or more `pod:FormGraph` values, whose fields the app renders as a form from the SHACL shape governing the tool (see [Form Shapes](#form-shapes) below for the shapes themselves, and [Form Fields from SHACL Shapes](app-behavior.md#form-fields-from-shacl-shapes) in app-behavior.md for how a shape becomes a form). `pod:Calendar`, `pod:Canvas` and `pod:Map` carry no properties of their own yet — they are defined so the extension point is visibly plural, and so that adding a tool later is a new subclass rather than a new property on `pod:SharedPod`.

All three tool properties — `pod:formTopic`, `pod:formGraph` and `pod:formShape` — have domain `pod:Form`, and `pod:Tool` itself carries none. This follows from what a tool is; it is not an oversight: each kind brings its *own* data format, so there is nothing common to hoist onto the abstract class. A form's format is graphs conforming to a shape; a calendar's would be dated entries, a canvas's a drawing surface, and a map's placed features, none of them worked out. A property that proves common once those three have formats of their own can be hoisted up then — cheap, where retracting one asserted too early is not.

#### The Pod Graph

Every tool, whatever its kind, projects its content into the **pod graph**, and the pod graph is the single interface through which the app reads a pod's content into its UI. A tool may keep a working format of its own — the note's is suited to its links and to merging concurrent edits from several members — but everything it holds also appears as triples, and what the UI renders comes from those triples. How a tool represents its content as triples is the tool's own decision, weighing an efficient data layout against the ontology suggested for it: for `pod:Form` that suggested ontology is settled, since its graphs are its format, while the vocabulary suggested for the note's and the chat's content is not yet defined. Because every tool's content is in one graph, the user's Assistant ([`s:Assistant`](#service-ontology)) can understand a pod's content by reading it, and content across pods as its user's rules allow. Projected content keeps its own propagation rule: a member's meta note (`pod:metaNote`) projects into that member's own copy alone. The example DataBooks carry no note or chat triples; that is a gap in this repo's [scaffolding](storage.md#what-is-real-elepod-and-what-is-scaffolding) only, not in the model.

#### Properties

- **`pod:tool`** — links a pod to its tool node(s). An `owl:ObjectProperty`, domain `pod:SharedPod`, range `pod:Tool`, one or more values, no fixed upper bound: exactly one `pod:Note`, at most one `pod:Chat`, and any number of the rest. The example DataBooks write no tool node for a pod's note or chat — the note's scaffolding stand-in is the Markdown file named after the pod's folder, and a chat has no scaffolding at all; neither's projected triples appear either, a gap in the scaffolding only — so `shacl/pod-shacl.ttl` caps each at one without requiring the note. A pod receives one per tool declared via `pod:declaresTool` by the `pod:TemplatePod` of each of its category tags (including any tag added later), and may gain more at any time, chosen by the user. A tool gained by one member's tag reaches every member.

- **`pod:formTopic`** — what the tool's content is about. Any resource IRI: often a third party who is not a member of the pod, such as a non-member `p:Person`/`o:Organization` representable by the Persona or Organization Ontologies, but just as legitimately an entity described by one of the `other/` domain ontologies (e.g. a pet, via [Pets Ontology](other-ontologies.md#pets-ontology)'s `pets:Pet`), which has no PDN identity at all. An `owl:AnnotationProperty`, domain `pod:Form`, range `xsd:anyURI`, required on a live form tool, exactly one value.

  It is named *topic* rather than *subject* deliberately: "subject" is reserved for parties that hold a PDN node subject identity (`pod:claimant`, `pod:subject`), and a tool's topic carries no such guarantee. It is carried by the **tool**, not by each graph beneath it, because a form tool's several graphs are one claim apiece by different members about one and the same thing — stating it once is what makes their disagreeing about it unrepresentable rather than merely forbidden.

- **`pod:formGraph`** — links a `pod:Form` to the `pod:FormGraph`(s) holding its content. An `owl:ObjectProperty`, domain `pod:Form`, range `pod:FormGraph`, required on a live form tool, at least one value. The minimum is one; the maximum for an N-member pod is N, reached when every pod member creates their own `pod:FormGraph` about the tool's topic, claimed by themselves. That cap is per tool, not per pod. Note the different range from `pod:member`: a tool's graph is a `pod:FormGraph`, never a `pod:MemberGraph`, and the two are disjoint.

- **`pod:formShape`** — carried only by a *declared* tool, one reached by `pod:declaresTool` from a `pod:TemplatePod`: the `sh:NodeShape`(s) a live tool's graphs are expected to conform to. An `owl:ObjectProperty`, domain `pod:Form`, range `sh:NodeShape`, zero or more values — the same domain as the `pod:formGraph` values it governs, rather than one level up on the template. A live `pod:tool` node never carries one; a declared tool never carries `pod:formTopic` or `pod:formGraph`, a template being in no position to know what a future pod's tool will be about.

Any pod can be given a further tool at any time, the user picking both the tool and the shape its content should follow, from the full list in [Form Shapes](#form-shapes) below — see app-behavior.md's [Adding a Tool](app-behavior.md#adding-a-tool).

### Connectors

A **connector** links one member's own copy of a pod to a capability on that member's own device — their address book, a web browser with the Elepod extension installed. It is not a tool. A tool is shared content that every member holds alike, while a connector means nothing anywhere but on the device it connects to: a member on an Android phone gains nothing from another member's Apple Contacts link, and a member without the browser extension gains nothing from another's browser connection. So connectors sit on `pod:SecretPod`, each member their own, and none is ever sent when the pod is shared. Each member connects whatever their own device offers, through whichever module serves their platform, so two members of one pod may hold different connectors, or none.

A connector holds no pod content. What it brings in becomes ordinary pod content — a graph, a file in one, an attachment — and what it must remember for itself it writes as hidden [module tags](#tags) under its own module's namespace, which are per-member too.

A template declares connectors with the same `pod:declaresTool` it uses for tools, and [Lazy Instantiation](app-behavior.md#lazy-instantiation) sorts each declaration by its class: a declared tool goes on the shared pod, reaching every member, and a declared connector goes only on the copy of the member who added the tag, which fits the tag being theirs alone too. A live connector is named by its own IRI, as a live tool is, so the member's own note can link to it; such a link resolves only in that member's copy and fails closed everywhere else.

Two connector classes are defined, neither with any property of its own:

- **`pod:Contacts`** — syncs the pod's member info with the member's own address book: Apple Contacts, its Android equivalent or Windows People, each served by its own module. It is a connector rather than a service because it never joins the pod as a member — no claim in a pod is the address book's, so there is no party for a `pod:member` entry to name. See [Apple Contacts](app-behavior.md#apple-contacts) in app-behavior.md.
- **`pod:Browser`** — connects the app to a standalone web browser on the member's own device, through an Elepod browser extension installed there, letting the app act as a digital wallet for credentials of any format (e.g. a W3C verifiable credential or a KERI ACDC). It holds no content of its own: a credential is kept, exactly as issued, as a file in a graph of the pod whose `s:WebsiteService` member is the site it was issued by or presented to, claimed by its issuer or by the member who copied it there (or as an attachment of that pod when no party claims it). Holding a credential is not the same as being able to present it: a holder-bound credential is presentable only with the private key behind its holder's identifier, and that key never enters the pod — it stays in the key store of the holder's own device — so every member of the pod can read an attached credential, but only the member it was issued to can present it. It is a connector rather than a service for the same reason as `pod:Contacts`: the extension never joins the pod as a member, and the party in such a pod is the site. See [Browser Extension](app-behavior.md#browser-extension) in app-behavior.md for the issuing and presenting flows.

#### Properties

- **`pod:Connector`** — the abstract class of connectors, `owl:disjointWith pod:Tool`. Its two concrete subclasses are `pod:Contacts` and `pod:Browser`.
- **`pod:connector`** — links a member's own copy of a pod to its connector node(s). An `owl:ObjectProperty`, domain `pod:SecretPod`, range `pod:Connector`, zero or more values, no fixed upper bound. Per-member state, never shared pod content.

### Graphs

Pods link to *graphs* (`pod:Graph`) — named graphs containing sets of claims about some resource; that resource need not be a person (see `pod:formTopic` under [Tools](#tools)).

A graph is a container of structured information about a person, an organization, or any other topic. This information is expressed as a named graph of triples — typically using the Persona and Organization ontologies when the graph is about a person or organization, though the ontology does not require this — describing one facet of what it is about. The app holds it inside the pod, in its own protected store (see [storage.md](storage.md)); in this repo's development scaffolding it is written into the pod's **[DataBook](https://github.com/w3c-cg/holon/tree/main/architectures/databook)** (`.databook.md`) file (see [pod-databook.md](pod-databook.md#body-structure)). These claims may have originated from other graphs about the same subject.

<p align="center"><img src="images/pod-ontology/graph.png" alt="graph ontology"></p>

`pod:Graph` has one subclass, `pod:CGraph`, which in turn has two of its own — `pod:MemberGraph` and `pod:FormGraph`. Which of the two a graph is typed as follows from which of a pod's two lists links it: `pod:member`'s range is `pod:MemberGraph` and `pod:formGraph`'s is `pod:FormGraph`. The two are `owl:disjointWith` — a graph is always exactly one of them — and `pod:Graph` and `pod:CGraph` are both abstract, so every real graph is one leaf or the other.

**Why two leaves.** The split records which of a graph's values map to PDN node "subject" identities. A `pod:claimant` always does, since only a party holding one can make a claim; so does a `pod:subject`, since a pod's members are always parties in the relationship. The `pod:formTopic` standing above a `pod:FormGraph` need not, and routinely does not: a tool's topic may be another user's `p:Person` or an `o:Organization`, both of which do have PDN identities, but it is just as legitimately a `pets:Pet`, a `v:Vehicle`, an `idoc:Passport`, an `itineraries:Itinerary`, a recipe or a poem — none of which has a PDN subject identity or could be given one. Folding both into one property would erase exactly the distinction a consumer needs when it tries to resolve a graph's IRIs over the PDN. With the split, the graph's own type says which of its values are resolvable identities, with nothing to look up.

One property applies to every `pod:Graph`, both leaves included:

**`pod:shape`** — present only on graphs that contain instances of a template; its value is a SHACL shape (`sh:NodeShape` individual) CURIE (e.g. `"idocshapes:BirthCertificateShape"`, `"pshapes:ContactInfoShape"`, `"idocshapes:DriversLicenseShape"`, `"idocshapes:PassportShape"`, `"mashapes:MedicalAppointmentRecordShape"`) — the same value a category's `pod:TemplatePod` carries via `pod:memberShape`, or the tool it declares via `pod:formShape`, so a graph's declared value can be checked directly against its pod's own requirement.

A graph carries no field pointing back at the pod that references it — that link is asserted only on the pod side, via `pod:member` or a tool's own `pod:formGraph` (see above).

One property applies to every graph a pod actually links to, which is what `pod:CGraph` exists to carry, and every such graph can hold files:

**`pod:claimant`** — Who is making the claim. Values are local IRIs of `p:Person`, `o:Organization`, or `s:Service` individuals. Which of the three a graph names turns on who is really making the claim, not on who mechanically entered it:
- `:Self` — the user who is entering the data, even if the underlying information originates from some other party such as a company, government agency, or another person.
- a named individual of class `p:Person` — another user is claiming the data directly.
- a named individual of class `o:Organization` — an organization is claiming the data.
- a named individual of class `s:Service` — a service with no organization standing behind it in the relationship is claiming the data, e.g. an invited backup service's own `pod:member` self-claim (see [Service Ontology](#service-ontology)). Where an organization *does* stand behind the service, that `o:Organization` is named instead — the bank, not its `s:ServiceProvider`, since the organization is the party responsible for the claim and the one an eventual cryptographic signature would name. A claimant need not itself be one of the pod's members: a provider service's organization is reachable from a member subject via `s:providedBy` rather than being a member subject itself.

**Files** — a graph's files are the `sources:SourceItem` individuals asserted in its own content, shown in the app's **Files area** (📎) — in practice each is one of the concrete kinds, `sources:Image`, `sources:Document`, `sources:TextBlob` or `sources:Video`, describing the file by its media type, name, size, content hash and any text read off it (see [Sources Ontology](other-ontologies.md#sources-ontology)). No property on the graph lists them: asserting the item in the graph is what puts the file there, so the graph and its list of files can never disagree. A file is a claim like any other value in the graph, so its claimant is the graph's `pod:claimant` and no attribution property of its own exists; a file no party stands behind is a `pod:attachment` of the pod instead (see [Pod Properties](#pod-properties)). A file about a form's topic is asserted in the `pod:FormGraph` of the tool whose `pod:formTopic` it is about; a file in a pod with no form tool is asserted in the claimant's `pod:MemberGraph`. It travels with the graph that holds it, to whoever holds that graph. A file is immutable, as a source item is: a correction is a new item. The pod's note is not a file, keeping its special role and its own **Note area**, and another pod is never part of this one's content, even when the note links to it. For worked files, see [example.md](example.md#birth-certificate-drivers-license-and-marriage-license).

Each leaf then carries exactly one further property of its own, and never the other's:

**`pod:subject`** (`pod:MemberGraph` only) — The party whose `pod:member` entry this graph is. Always a real participant in the pod's relationship, and so always a PDN-mappable identity:
- `:Self` — the graph is the user's own member entry.
- a named individual of `p:Person` — another user's member entry.
- a named individual of `s:Service` — an invited service's own self-claimed member entry, or the `s:ServiceProvider` through which an organization takes part.

An `o:Organization` is never a `pod:subject`: an organization reaches a pod only as a `pod:claimant` or a `pod:formTopic`.

A `pod:FormGraph` carries no about-ness property of its own: what its content is about is the holding tool's single `pod:formTopic` (see [Tools](#tools) above). Value is any resource IRI; unlike `pod:subject`, it carries no guarantee of being a PDN identity at all:
- a named individual of `p:Person` — a non-member third party the pod concerns (e.g. a family member's physician).
- a named individual of `o:Organization` — an organization the pod is about (e.g. an employer's own company profile).
- an individual of one of the `other/` domain ontologies — something the user merely *has* rather than *is* (`pets:Pet`, `v:Vehicle`, `idoc:Passport`, `residences:Residence`, `itineraries:Itinerary`, `sa:ServiceAccount`). Such a thing is never a `pod:subject`, since it is never a member.

Not to be confused with a *pod's* own subject — see [The `tpod` Block](pod-databook.md#the-tpod-block) in pod-databook.md for how the two relate; a pod has no `pod:subject` value of its own.

The diagram below shows four kinds of graphs related to a hypothetical user, Alice, and her interactions with a Department of Motor Vehicles (DMV) agency. Across the top are two graphs about the DMV, and along the bottom two about Alice. (The diagram's "Subject" axis means what a graph is about, not `pod:subject`: an organization is never a `pod:subject`, so a graph about the DMV is a tool's graph whose `pod:formTopic` is the DMV.) At the left are graphs where Alice has made the claims (e.g. Alice's own app instance has written the claims into the graph) and at the right are graphs where the DMV as the "other" has written the claims.

<p align="center"><img src="images/pod-ontology/quadrants.png" alt="a quadrant of graph types"></p>

The lower left shows a graph that Alice might share with other people or companies. In it, she claims that her driver's license number is S43228943, having copied that number from her physical driver's license. The graph in the lower right carries the same information as the lower left, but because it is being claimed by the DMV it is more likely to be trusted by a recipient (especially if this information is conveyed via a secure channel and the claims are cryptographically bound to the identity of the DMV).

### Files and Attachments

Every fact in a pod is a claim: a `pod:CGraph` carries one `pod:claimant`, and everything in it is that party's assertion. A file brought into a pod is one of two things. Either some party stands behind it, as a person stands behind an image of their own identity document, or it is an item the pod's members simply share, which no one asserts. One mechanism cannot say both, so a pod has two:

| | File | Attachment |
|---|---|---|
| How it is held | a `sources:SourceItem` asserted in a `pod:CGraph` (a `pod:MemberGraph` or a `pod:FormGraph`) | `pod:attachment`, on `pod:Pod` |
| Claimant | the graph's `pod:claimant` | none |
| Who receives it | whoever holds the graph it is a value in | every member of the pod |
| Shown in | the **Files area** | the **Attachments area** |
| Described as | `sources:SourceItem` | `sources:SourceItem` |

- **A file is a claim.** Its claimant is the claimant of the graph that holds it, so a file has no attribution property of its own. A file about a form's topic sits in that tool's `pod:FormGraph`, beside the values it backs, so the record and the image of the paper come from the same claimant and travel together. A file in a pod with no form tool sits in the claimant's own `pod:MemberGraph`.
- **An attachment is not a claim.** It has no claimant, belongs to the pod as a whole, and reaches every member alike.
- **Third-party artifacts are claims too.** A credential an issuer signs is a file in a graph that issuer claims: an organization, or the `s:providedBy` organization behind an `s:ServiceProvider`. A member's exact copy of it, kept in another pod, is a file in a graph that member claims. The payload stays an opaque file addressed by its content hash, so its signature still verifies wherever it is copied.
- **Both are immutable**, as a source item is: a correction is a new item, never an edit in place. Each follows its own permissions: a file those of the claim it is, an attachment its own table (see [Attachment Permissions](app-behavior.md#attachment-permissions) and [File Permissions](app-behavior.md#file-permissions) in app-behavior.md).
- **Neither is part of a document's values.** A record such as an `idoc:DriversLicense` is the set of claims, and BFO lets many artifacts carry it: the paper original or card, and a verifiable credential file when the authority issued one, are each its carrier (`is carrier of`), while a scan of the paper pictures the paper (CCO's `represents`) rather than carrying the record. `sources:authoritativeSource` names the carrier that wins when they disagree: the paper when the person has only paper, the credential when an authority issued one beside a paper copy. See [Records, Paper Originals, Scans and Credentials](other-ontologies.md#records-paper-originals-scans-and-credentials) in other-ontologies.md. A value that is itself an image, such as the portrait `p:hasPhoto` names on a driver's license, is a different thing.
- **The note is neither**, keeping its own **Note area**, and another pod is never part of this one's content, even when the note links to it.

How a user, or the Assistant, chooses between the two for a loose file that no form asks for is still open (see [notes/open-items.md](notes/open-items.md#files-and-attachments)). For worked files, see [example.md](example.md#birth-certificate-drivers-license-and-marriage-license), for a credential claimed by its issuer [example.md](example.md#storing-and-presenting-credentials), and for an attachment [example.md](example.md#boston-hub-society).

### Representative Pods

The diagram below shows seven representative pods.

<p align="center"><img src="images/representative-pods.png" alt="Pods, categories, and graphs"></p>

Each pod box shows the pod's name in bold black, its category tags on a green `#label` line, and any user tags as grey `#tag` text, each written without spaces (see [Finding Pods by Tag](app-behavior.md#finding-pods-by-tag) in app-behavior.md). The box's fill follows the top concept (`podcat:Person`, `podcat:Organization` or `podcat:Pet`) that the pod's category tags reach — always one, the root of the pod's space: tan for Person, light blue for Organization, pale yellow for Pet, and purple for a pod with no category tag at all. A category extension's concept reaches a top concept through its `skos:broadMatch`. Fill and tag lines are display choices drawn from the pod's own tags, not separate RDF properties; see [Scaffolding: This Repo's Filesystem Tree](app-behavior.md#scaffolding-this-repos-filesystem-tree) in app-behavior.md for the same fill convention on this repo's folders. Each box is an independent pod, and the diagram's vertical order means nothing.

Regular pods contain one or more circles that represent structured information about the pod members. A pod carrying a form tool also contains a square, holding structured information about whatever that tool is about — a non-member person, an organization, or anything else.

Two independent facts are drawn on each graph shape. **Shape** says what the graph is and, for a member, who that member is: a square for a tool's own graph, a circle for a `pod:member` whose subject is a human (`p:Person`), and an octagon for a `pod:member` whose subject is an `s:Service` — an invited agent service (such as a backup service) or an organization's own service (see [Service Ontology](#service-ontology)). **Fill color** says only who claimed that graph: green for a graph claimed by anyone other than the self, and an outlined (unfilled) shape for one claimed by the self (the user). The two are deliberately orthogonal, so a shape's fill can be read without knowing anything about its claimant's type — a service's claims are green like any other non-self party's, and the fact that it *is* a service is carried by its octagon, not by its fill. For example, the `Bob Johnson` pod has four circles — two claimed by Bob, two claimed by Self. The `Boston Hub Society` pod, which carries a form tool, has two circles (Self's and Bob's member graphs), an octagon (BHS's own member graph, whose subject is the `s:ServiceProvider` the society provides), and one square (BHS's organization profile, held by the form tool). The `Medical Appointment` pod shows that a single topic can be claimed more than once: it has two squares alongside its two member circles — both about the same topic, one claimed by each side. A tool only ever has one topic; what `pod:formGraph` holds is one graph per member asserting it. The `Kyoto Trip 2027` box matches the real example pod (see example.md's [Planning a Trip with an Agent](example.md#planning-a-trip-with-an-agent)): two member circles, Self's and Dave's, and two tool-graph squares about the same trip, one claimed by each. A member's Assistant, helping them draft their square, draws nothing of its own, since it writes as that member. With one tool-graph square per member, this pod also demonstrates `pod:formGraph`'s real upper bound in practice (see [Tools](#tools) above).

A pod's member count is never stored; it is derived by counting distinct `pod:subject` values among its member graphs when needed, and is not visualized in any diagram.


### Pod Ontology Files

**`pod.ttl`** — The Pod ontology, defining:
  - *Classes*: `pod:Pod`, splitting into two disjoint kinds, `pod:TemplatePod` (abstract, reusable class-level template) and `pod:SharedPod` (concrete, an actual pod, carrying what every member holds alike) — a pod is always exactly one, never both (`owl:disjointWith`) — with `pod:SharedPod`'s one subclass `pod:SecretPod` (concrete, a member's own copy, adding what that member alone holds; every pod a user holds is typed it); `pod:Tool` (abstract) and its six concrete subclasses `pod:Note`/`pod:Chat`/`pod:Form`/`pod:Calendar`/`pod:Canvas`/`pod:Map` — the shared objects a pod carries, `pod:Note` on every pod and the rest optional, each with its own data format, pointed at by `pod:tool` and `pod:declaresTool` rather than sitting in the `pod:Pod` hierarchy; `pod:Connector` (abstract, disjoint with `pod:Tool`) and its two concrete subclasses `pod:Contacts`/`pod:Browser` — a member's own links to capabilities on their own device, pointed at by `pod:connector` and `pod:declaresTool`. Also `pod:PodSpace` — the life a pod belongs to, which a pod points at with `pod:space`; it takes no part in the `pod:Pod` hierarchy, and spaces never nest or point at one another. Also `pod:ModuleTag` — the value node `pod:moduleTag` points at, carrying a namespace, a key and a label; it takes no part in the `pod:Pod` hierarchy, having no `rdfs:subClassOf` of its own. Also the graph-DataBook hierarchy: `pod:Graph` (abstract, any graph DataBook, carrying `pod:shape`); `pod:CGraph` (abstract, its subclass, carrying the `pod:claimant` every graph a pod links to must have); and that class's two `owl:disjointWith` leaves, `pod:MemberGraph` (Subject-Claimant graph, `pod:member`'s range, carrying `pod:subject`) and `pod:FormGraph` (Tool-Claimant graph, `pod:formGraph`'s range, carrying no about-ness of its own — that is the holding tool's `pod:formTopic`) — neither has subclasses of its own, and a graph is always exactly one of the two. The two leaves are split apart because a `pod:subject` always maps to a PDN node subject identity while a `pod:formTopic` need not. A graph DataBook only ever exists to be linked from a pod, so its classes live here too.
  - *Annotation properties*: `pod:abstract` (marks a class as not directly instantiated in DataBooks); `pod:spaceSubject` (domain `pod:PodSpace`, range `xsd:anyURI`, at most one value — the person, organization or pet whose life a pod space holds; see [Pod Spaces](#pod-spaces) above); `pod:shape` (domain `pod:Graph`, range `sh:NodeShape` — present only on graphs that contain instances of a template, naming the same shape CURIE its pod's `pod:TemplatePod` carries via `pod:memberShape`/`pod:formShape`); `pod:claimant` (domain `pod:CGraph`, range a union of `p:Person`, `o:Organization`, `s:Service` — who is making the graph's claims, common to both leaves); `pod:subject` (domain `pod:MemberGraph`, range `xsd:anyURI` — the party whose `pod:member` entry a graph is, always a PDN-mappable identity); `pod:formTopic` (domain `pod:Form`, range `xsd:anyURI` — what a form tool's content is about, stated once by the tool rather than repeated on each graph beneath it; any resource IRI, not necessarily a `p:Person`/`o:Organization`, and explicitly not required to hold a PDN identity at all). There is no *pod-level* subject property — who or what a pod's own relationship is about is derived from its tools' own `pod:formTopic` values, or failing those from its linked graphs' own `pod:subject` values, rather than independently asserted on the pod itself (see [The `tpod` Block](pod-databook.md#the-tpod-block)); those two are real, asserted properties, just scoped to `pod:Form`/`pod:MemberGraph` rather than to `pod:Pod`/`pod:SharedPod`.
  - *Object properties*: `pod:attachment` (domain `pod:Pod`, range `sources:SourceItem`, zero or more values — the unclaimed files every member of the pod receives); `pod:category` (domain `pod:TemplatePod`, range `skos:Concept` — the one category concept a template is for; at most one value, exactly one on every template but `ctpl:UserDefinedTemplatePod`; never asserted on a `pod:SharedPod`); `pod:categoryTag` (domain `pod:SecretPod`, range `skos:Concept`, zero or more values — the member's own category tags; see [Tags](#tags) above); `pod:space` (domain `pod:SecretPod`, range `pod:PodSpace`, exactly one value), `pod:spaceRoot` (domain `pod:PodSpace`, range `skos:Concept`, exactly one value) — see [Pod Spaces](#pod-spaces) above; `pod:memberShape` (domain `pod:TemplatePod`, zero or more values — see [TemplatePod](#templatepod) above); `pod:creator`/`pod:owner`/`pod:member` (domain `pod:SharedPod` — every pod a user holds is typed `pod:SecretPod`, and so `pod:SharedPod`, never `pod:TemplatePod`, so every such pod carries all three; the reusable class-level templates in `pod-category-templates.ttl` are typed `pod:TemplatePod` instead and carry none of them); `pod:tool` (domain `pod:SharedPod`, range `pod:Tool`, one or more values — exactly one `pod:Note`) and `pod:formGraph` (domain `pod:Form`, range `pod:FormGraph`, at least one on a live form tool); `pod:connector` (domain `pod:SecretPod`, range `pod:Connector`, zero or more values — the member's own connectors; see [Connectors](#connectors) above); `pod:declaresTool` (domain `pod:TemplatePod`, range the union of `pod:Tool` and `pod:Connector`, zero or more values) and `pod:formShape` (domain `pod:Form`, range `sh:NodeShape`, zero or more values, carried only in the declared-tool role); `pod:moduleTag` (domain `pod:SecretPod`, range `pod:ModuleTag`, zero or more values, no fixed upper bound). A pod stores no shape of its own — each graph's own `pod:shape`, set when the graph was created from the template that supplied it, is the validation authority (see [SharedPod](#sharedpod) above).
  - *Datatype properties*: `pod:spaceName` (domain `pod:PodSpace`, range `xsd:string`, exactly one value — see [Pod Spaces](#pod-spaces) above); `pod:userTag` (domain `pod:SecretPod`, range `xsd:string`, zero or more values, no fixed upper bound — the member's own secret free-text tags; see [SecretPod](#secretpod) above); and `pod:tagNamespace`, `pod:tagKey` and `pod:tagValue` (domain `pod:ModuleTag`, range `xsd:string`, each required exactly once — the three parts of one module-written tag; see [ModuleTag](#moduletag) below). A tag's *kind* is carried entirely by which of the three tag properties holds it — there is no kind marker — and no tag property is ever asserted on a `pod:TemplatePod`.
  `pod:creator`'s range is `p:Person` — referenced by name without `owl:imports`, the same by-name pattern `pod:claimant`, above, uses for its own wider three-way union; `pod:owner`'s range is the same `p:Person` as `pod:creator`'s, never an `s:Service`. `pod:category`'s and `pod:categoryTag`'s range is `skos:Concept` — `pod-categories.ttl`'s hierarchy is a SKOS concept scheme, not an OWL class hierarchy, so each value is a genuine individual, not a class-value-punned class. `pod:memberShape`'s and `pod:formShape`'s range is `sh:NodeShape` — see [Pod Ontology](#pod-ontology) above — describing what a `pod:member` graph, or a graph beneath a declared tool, created from a template should look like. `pod:member`'s range is `pod:MemberGraph` and `pod:formGraph`'s is `pod:FormGraph` — the former is the required per-member baseline, the latter the graphs a tool holds beyond it. `pod:moduleTag`'s range is `pod:ModuleTag`, a value node rather than a literal, which is what carries the writing module's namespace alongside the label; `pod:userTag`'s stays `xsd:string`, a user's own tags having no second author to collide with.
  These terms are referenced by name in the YAML frontmatter of each pod DataBook file. `pod.ttl` carries no `owl:imports` of its own for any of this — `p:`/`o:`/`s:` (for `pod:creator`/`pod:owner`/`pod:claimant`'s ranges) and `sources:` (for `pod:attachment`'s) are referenced by name only; `sh:NodeShape` (for `pod:shape`'s and `pod:memberShape`/`pod:formShape`'s shared range) comes from the standard SHACL vocabulary. `pod-categories.ttl` carries no `owl:imports` of its own at all — `pod:category`'s and `pod:categoryTag`'s range `skos:Concept` is referenced by name only, the same by-name pattern.

**`shacl/pod-shacl.ttl`** — SHACL shapes for pod DataBook instances, split across shapes matching `pod.ttl`'s two-kind split: `:PodShape` (target `pod:Pod`) constrains `pod:attachment` values to the four concrete `sources:SourceItem` kinds and requires `rdf:type` to be exactly one of `pod:TemplatePod`/`pod:SharedPod` (`sh:xone`, mirroring `pod.ttl`'s `owl:disjointWith` — never both, never neither); it carries no category constraint, classification being kind-specific. `:TemplatePodShape` (target `pod:TemplatePod`) constrains `pod:category` to at most one value (0..1 — exactly one in practice on every template but `ctpl:UserDefinedTemplatePod`), each a `skos:Concept` conforming to `:InSchemeConceptShape`, and `pod:memberShape` and `pod:declaresTool`, each to zero or more values, no fixed upper bound. `:SharedPodShape` (target `pod:SharedPod`) constrains `pod:creator` to exactly one value, which must be a `p:Person`, `pod:owner` to one or more values (each a `p:Person`, no fixed upper bound), `pod:member` to one or more values (each a `pod:MemberGraph`, no fixed upper bound), and `pod:tool` values to each be a `pod:Tool`, with at most one `pod:Note` and at most one `pod:Chat` among them — a pod stores no validation shape of its own, so there's nothing to constrain there. `:SecretPodShape` (target `pod:SecretPod`) constrains `pod:categoryTag` to zero or more values, no fixed upper bound, each a `skos:Concept` conforming to `:InSchemeConceptShape` and, by a SPARQL constraint, reaching the `pod:spaceRoot` of the pod's own space; and `pod:space` to exactly one value, a `pod:PodSpace`. `:PodSpaceShape` (target `pod:PodSpace`) constrains `pod:spaceRoot` to exactly one of `podcat:Person`/`podcat:Organization`/`podcat:Pet`, `pod:spaceName` to exactly one non-empty string, and `pod:spaceSubject` to at most one IRI. What no shape on one space can say — exactly one default space (the one whose subject is the user), and each subject typed as the person, organization or pet its root implies — reads across every pod and graph at once, and is integrity.md's TTL-9. `:InSchemeConceptShape`, shared by `pod:category` and `pod:categoryTag`, requires at least one `skos:inScheme` value that is a `skos:ConceptScheme`, deliberately not pinned to `podcat:PodCategoryScheme` — pinning it would make every category-extension concept illegal, an extension publishing its concepts in its own scheme — while `sh:class skos:Concept` alone would accept a free-floating SKOS concept from anywhere; the other half, that an extension concept carries exactly one `skos:broadMatch` into a core one, needs two files at once and is integrity.md's TTL-8. `:SecretPodShape` also constrains `pod:userTag` and `pod:moduleTag`, each to zero or more values with no `sh:minCount` and no `sh:maxCount`: a pod need carry no tags at all, and nothing caps how many it may carry. Neither gets an `sh:in` list, since neither belongs to any vocabulary. They are held to different depths, though. `pod:userTag` is a non-empty `xsd:string` and nothing more (`sh:minLength 1`), which catches only the empty string, so the rules SHACL can't see for it — leading/trailing whitespace, a YAML value that isn't a string at all, and duplicates (RDF is a set, so a repeated literal collapses before validation runs) — are integrity.md's YAML-9 instead. `pod:moduleTag` is held here only to its value's *kind* (`sh:class pod:ModuleTag`, `sh:nodeKind sh:BlankNodeOrIRI`), which also rejects a plain string value outright; the node's own three parts are `:ModuleTagShape`'s business. `:ModuleTagShape` (target `pod:ModuleTag`) requires `pod:tagNamespace`, `pod:tagKey` and `pod:tagValue` exactly once each and pattern-checks all three — reverse-DNS well-formedness on the namespace, an identifier token on the key, and a non-empty single-line label with no surrounding whitespace on the value. What that leaves to YAML-9 is only what no SHACL constraint can reach: a YAML sub-value that isn't a string, an entry that isn't a mapping at all, an unrecognized extra sub-key, and the same `(namespace, key, value)` triple twice on one pod. The two tool shapes target `sh:targetObjectsOf` rather than a class, since the same tool classes serve both roles: `:LiveToolShape` (objects of `pod:tool`) requires each to be one of the six tool kinds and, on a live `pod:Form`, requires `pod:formTopic` exactly once — this is what makes a pod's derived subject well-defined whenever a tool is present (see [The `tpod` Block](pod-databook.md#the-tpod-block)) — requires each `pod:formGraph` value to be a `pod:FormGraph`, and forbids `pod:formShape`; `:DeclaredToolShape` (objects of `pod:declaresTool`) admits any tool kind but `pod:Note`, or a connector, constrains `pod:formShape` and forbids both `pod:formTopic` and `pod:formGraph`, a template being in no position to know what a future pod's tool will be about. SHACL enforces only those minima; `pod:formGraph`'s real upper bound — one value per pod member, each with a distinct claimant — is a cross-property invariant SHACL can't express, so it's checked by integrity.md's YAML-8 instead. `pod:memberShape` and `pod:formShape` are deliberately not constrained to `sh:class sh:NodeShape`: the individuals they point at are only typed `sh:NodeShape` in the per-template `*-shacl.ttl` files, which the pod pass deliberately excludes from its shapes (see [Validation](example.md#validation)), so that constraint would spuriously fail there. There is no pod-level subject shape, since a pod's own subject is derived, not stored — the three graph shapes below constrain the graph-level properties instead, mirroring `pod.ttl`'s three levels. `:CGraphShape` constrains `pod:claimant` to exactly one value, which must be a `p:Person`, `o:Organization`, or `s:Service`; it targets `pod:MemberGraph` and `pod:FormGraph` explicitly rather than their shared `pod:CGraph` superclass, since `helpers/validate.py` runs no reasoner and the synthesized data carries only the leaf type. `:MemberGraphShape` (target `pod:MemberGraph`) constrains `pod:subject` to exactly one value, which must be an IRI. `:FormGraphShape` (target `pod:FormGraph`) constrains `pod:subject` to zero — a tool's graph records who is claiming, never who a member is, its about-ness being carried by the tool — and that `sh:maxCount 0` guard is how the `owl:disjointWith` between the leaves becomes something a validator can fail on. `pod:formTopic` gets no `sh:class` or `sh:or`: its value may be an individual of any `other/` domain ontology, so nothing could enumerate what is allowed.

How these terms are written into an actual `.databook.md` file — its filename, its frontmatter fields, its `tpod.` block, and its body — is documented in [pod-databook.md](pod-databook.md). What a pod actually holds, and how pod naming, renaming, and sharing work, are app/display-level behavior, not ontology rules; see [Pod Contents](app-behavior.md#pod-contents) and [Naming, Renaming, and Sharing](app-behavior.md#naming-renaming-and-sharing) in app-behavior.md.

### Pod Ontology Validation

Pod DataBook instances are validated by `shacl/pod-shacl.ttl`: `categoryTag`/`userTag`/`creator`/`owner`/`member`/`tool` exist solely as `tpod.` YAML frontmatter fields on pod DataBooks, so `helpers/validate.py`'s pod pass synthesizes the corresponding `pod:` triples (`rdf:type pod:Pod`, one `pod:categoryTag` per `tpod.categoryTag` list entry, plus `rdf:type pod:SharedPod`/`rdf:type pod:SecretPod`/`pod:creator`/`pod:owner`/`pod:member` unconditionally, and one `pod:tool` blank node per `tpod.tool` entry, carrying its own type, `pod:formTopic` and `pod:formGraph` links) directly from frontmatter, letting `:PodShape`/`:SharedPodShape`/`:SecretPodShape`/`:LiveToolShape` actually fire against real instance data — see [Validation](example.md#validation). No pod DataBook ever carries `pod:category`, whose domain is `pod:TemplatePod`. Every pod DataBook is always typed `rdf:type pod:SecretPod` and `rdf:type pod:SharedPod` unconditionally by that synthesis — satisfying `:PodShape`'s `pod:TemplatePod`/`pod:SharedPod` `sh:xone` requirement via the `pod:SharedPod` branch — so `:SharedPodShape`'s required `pod:owner`/`pod:member` always applies; a pod with nothing substantive to say uses a minimal stub `pod:member` entry (and matching `pod:owner` value) rather than omitting member content (and, having nothing structured to hold, carries no `pod:tool`). (`pod:TemplatePod` individuals live only in `pod-category-templates.ttl`, a plain `.ttl` file rather than a DataBook, and deliberately excluded from the pod pass's base merge — see [Validation](example.md#validation) — so they need no such synthesis either.) There is no pod-level `tpod.subject` or subject property to synthesize — a pod's own subject is derived, not stored; `pod:subject` is scoped to `pod:MemberGraph`, synthesized from each member entry's own `subject:` key.

The three graph shapes (see above) target `pod:MemberGraph`/`pod:FormGraph`, but that typing is itself only ever asserted from a graph's own `tpod.member[]`/`tpod.tool[].graph[]` entry, never as a literal `rdf:type` triple in the graph's own extracted Turtle body — and nothing in the entry marks its kind, since the list it sits in already does. The pod pass synthesizes it directly from the pod DataBook's frontmatter: a `tpod.member` entry becomes `rdf:type pod:MemberGraph` plus `pod:claimant`/`pod:subject`, a graph under a `tpod.tool` entry becomes `rdf:type pod:FormGraph` plus `pod:claimant` alone, each asserted on the graph's plain `id` (that same entry's own `id` value), not the `#graph`-suffixed `graph.named_graph` IRI — so all three shapes actually fire against real instance data; see [Validation](example.md#validation).

**The template pass** — the per-template SHACL shapes referenced throughout this document — is driven entirely by each graph's own `pod:shape` value, processed one pod at a time: for every graph in a pod that carries a `pod:shape` value, `helpers/validate.py` validates that graph against the shape that value names directly (since `pod:shape`'s range is `sh:NodeShape`), targeting whichever individual(s) the shape's own logic selects — by `rdf:type`, for a narrow document/account class (e.g. `idoc:Passport`, asserted on a reified document individual, not necessarily the tool's own `pod:formTopic`), or by carrying real content rather than just the bare `rdf:type` triple the self-containment convention re-asserts, for the one broad `p:Person`-targeting shape (`ContactInfoShape`) — never simply the graph's declared `pod:subject` or its tool's `pod:formTopic` itself, since either can legitimately name a party the shape isn't about (e.g. an `s:Service` member whose own ContactInfo-conformant content sits on a different individual in the same graph). A graph with no `pod:shape` value is skipped by that pass. See [Validation](example.md#validation) for the full mechanism and commands.

## Pod Categories

To help the user organize their information, the app comes with a pre-defined, hierarchical taxonomy of categories. It is a recommended classification vocabulary, and a pod relates to it only through the category tags its member gives it (`pod:categoryTag`), zero or more, all beneath the one top concept its pod space is rooted at (see [Pod Spaces](#pod-spaces)). The taxonomy's hierarchy is what powers broader-category search — searching for a concept also finds every pod tagged with a concept beneath it (see [Tags](#tags)).

The hierarchy below is the taxonomy the app ships with. An organization can add a category of its own without it being added here, by publishing a **category extension** — its own SKOS concept scheme, linked into this taxonomy by `skos:broadMatch`. See [Category Extensions](#category-extensions).

<p align="center"><img src="images/pod-categories/pod-categories.png" alt="Category hierarchy"></p>

These categories vary in scope from broad groupings of information to narrower ones. In the social domain, for example, a category might be about "Family", or more narrowly about "Immediate Family", and ultimately about just one family member. Most person-to-person categories are *symmetric*. For example, "Extended Family" is symmetric because if one person is a member of another's extended family, the reverse is also always true. Some are not: a manager tags a relationship Direct Reports that each report tags Manager(s), and a patient's Primary Care Physician is not the physician's own.

The category taxonomy is modeled as a `skos:ConceptScheme` (`podcat:PodCategoryScheme`), not an OWL class hierarchy — each category is a plain `skos:Concept` individual, connected to its broader concept via `skos:broader`, rooted at three top concepts, `podcat:Person`, `podcat:Organization` and `podcat:Pet` (`skos:hasTopConcept`). This is a deliberate choice: an OWL class hierarchy would carry real subsumption semantics — `podcat:Things rdfs:subClassOf podcat:Person` would mean "every Thing is a Person," which is never what's intended. `skos:broader` carries no such entailment: `podcat:Things skos:broader podcat:Person` means only that Things is a narrower *topic* within the Person-rooted branch of information a user tracks about themselves — a taxonomy of information *about* a person, organization or pet, not a taxonomy of *kinds of* person. Every concept in this scheme has "starter" content, found via `pod-category-templates.ttl`: each of its `pod:TemplatePod` individuals carries its own `pod:category` value naming the concept it's a template for — the *pod template* for that concept.

When a member adds a category tag to a pod, the app looks for the `pod:TemplatePod` whose `pod:category` matches that concept and applies it: the pod gains each tool the template declares and does not already carry — this is how a **pod template** supplies starter content (see [Lazy Instantiation](app-behavior.md#lazy-instantiation) in app-behavior.md). A pod created with no category tag takes its member baseline from `ctpl:UserDefinedTemplatePod`.

As we've mentioned, the user is free to create pods that fit none of the pre-defined categories. These simply carry no `pod:categoryTag` value, and are shown as Custom. The user is also free to retag their pods at any time, adding or removing a pod's category tags as they see fit, from the branch its pod space uses.

### Personal Categories

`podcat:Person` categories organize a person's mostly non-employment-related information:

1. **Family** (`podcat:Family`) — your family: your relatives — immediate, extended, and by marriage or guardianship — and the pets you count among them. A search for Family finds every relative's pod and every pet's pod; `skos:broader` is topical, so placing Pets here says a pet is part of the user's family, not that it is a person.
    - **Immediate Family** (`podcat:ImmediateFamily`) — your closest living relatives, which generally include parents, siblings, spouses/partners, and children.
    - **Extended Family** (`podcat:ExtendedFamily`) — relatives outside the immediate nuclear group, such as grandparents, aunts, uncles, cousins, nieces and nephews.
    - **In-Laws / Step-Family** (`podcat:InLawsStepFamily`) — relatives gained through marriage or legal guardianship, including a spouse's parents and siblings, or children from a previous relationship.
    - **Pets** (`podcat:Pets`) — a pet in the user's life, and part of their family — the pod about the pet itself, as a pod about a relative is about that person. Everything about the pet's own life — its medical care, feeding, providers and records — is tagged from `podcat:Pet`'s branch, in a pod space for that pet (see [Pet Categories](#pet-categories)).
1. **Friends & Others** (`podcat:Others`) — people you know socially or professionally who are not part of your family — friends, acquaintances, neighbors, or other connections. Use this category for people not otherwise tied to a specific domain — a pod about a bookkeeper you know is better tagged Advisory Firms (within Finances), and one about your primary care physician Primary Care Physician (within Health & Wellness), rather than this one.
1. **Groups** (`podcat:Groups`) — a catch-all for clubs, charities, faith groups, and other groups that are not covered by a more specific category (e.g. `podcat:SportsEntertainment`, `podcat:Food`, etc.).
1. **Health & Wellness** (`podcat:HealthWellness`) — personal health and wellness information. Medical history, allergies, medications, vaccinations, prescriptions, eyeglasses, ethnicity, gender, age.
    - **Medical** (`podcat:Medical`) — medical (as opposed to dental or vision) care — diagnoses, treatments, providers, and insurance.
        - **History** (`podcat:MedicalHistory`) — past diagnoses, conditions, surgeries, and treatments.
        - **Insurance** (`podcat:MedicalInsurance`) — medical health insurance policies, providers, and coverage.
        - **Provider** (`podcat:MedicalProvider`) — medical providers and practices you see for care.
            - **Primary Care Physician** (`podcat:PrimaryCarePhysician`) — your primary care doctor, the physician you generally see first for checkups, referrals, and everyday health concerns, including name, contact information, and the name of the provider they are associated with.
            - **Medical Appointment** (`podcat:MedicalAppointment`) — a medical appointment and associated information required by the provider to arrange this appointment.
    - **Dental** (`podcat:Dental`) — dental care — diagnoses, treatments, providers, and insurance.
        - **History** (`podcat:DentalHistory`) — past dental treatments, procedures, and conditions.
        - **Insurance** (`podcat:DentalInsurance`) — dental insurance policies, providers, and coverage.
        - **Provider** (`podcat:DentalProvider`) — dental providers and practices you see for care.
            - **Dentist** (`podcat:Dentist`) — a dentist you see for care, including name, contact information, and the name of the provider they are associated with.
            - **Dental Appointment** (`podcat:DentalAppointment`) — a dental appointment and associated information required by the provider to arrange this appointment.
    - **Vision** (`podcat:Vision`) — vision and eye care — diagnoses, treatments, providers, and insurance.
        - **History** (`podcat:VisionHistory`) — past eye-care prescriptions, treatments, and conditions.
        - **Insurance** (`podcat:VisionInsurance`) — vision insurance policies, providers, and coverage.
        - **Provider** (`podcat:VisionProvider`) — vision care providers and practices you see for care.
            - **Eye Doctor** (`podcat:EyeDoctor`) — an eye doctor you see for care, including name, contact information, and the name of the provider they are associated with.
            - **Vision Appointment** (`podcat:VisionAppointment`) — a vision appointment and associated information required by the provider to arrange this appointment.
    - **Fitness** (`podcat:Fitness`) — general fitness and preventive physical health — exercise, gyms, trainers, and other non-clinical well-being information.
        - **Provider** (`podcat:FitnessProvider`) — fitness providers and practices you see for care, e.g. gyms, trainers, and coaches.
            - **Personal Trainer** (`podcat:PersonalTrainer`) — a personal trainer you see for care, including name, contact information, and the name of the provider they are associated with.
    - **Nutrition** (`podcat:Nutrition`) — nutritionists and dietitians.
        - **History** (`podcat:NutritionHistory`) — past nutritional consultations, diet plans, and dietary conditions.
        - **Provider** (`podcat:NutritionProvider`) — nutritionists and dietitians you see for care.
    - **Mental Health** (`podcat:MentalHealth`) — mental and behavioral health care.
        - **History** (`podcat:MentalHealthHistory`) — past diagnoses, treatments, and mental health conditions.
        - **Insurance** (`podcat:MentalHealthInsurance`) — mental health insurance policies, providers, and coverage.
        - **Provider** (`podcat:MentalHealthProvider`) — mental health providers and practices you see for care, e.g. therapists, counselors, and psychiatrists.
            - **Therapist** (`podcat:Therapist`) — a therapist you see for care, including name, contact information, and the name of the provider they are associated with.
    - **Physical Therapy** (`podcat:PhysicalTherapy`) — physical therapy and rehabilitative care.
        - **History** (`podcat:PhysicalTherapyHistory`) — past physical therapy treatments, injuries, and rehabilitation plans.
        - **Provider** (`podcat:PhysicalTherapyProvider`) — physical therapy providers and practices you see for care.
1. **Personality** (`podcat:Personality`) — self-assessments of personality, temperament, or social style — e.g. Myers-Briggs (MBTI) type, Big Five, DISC, Enneagram, or similar self-assessment instruments.
1. **Finances** (`podcat:Finances`) — information about personal finances, bookkeeping, budgets, payment cards, bank accounts, brokerage accounts, insurance policies, financial advisors, etc.
    - **Bookkeeping** (`podcat:Bookkeeping`) — budgeting, expense tracking, income, debts, IOUs, and savings goals.
    - **Banking & Payments Firms** (`podcat:BankingPayments`) — firms that help you store, access, and move your cash for daily living. These include Retail Banks & Credit Unions, which provide checking accounts, savings accounts, and debit cards. These also include Payment Processors like Visa, Mastercard, or PayPal that let you buy things online and in stores, and Remittance Firms like Western Union or Wise used to send money to family or friends, especially overseas.
    - **Investment Firms** (`podcat:Investing`) — firms that help you buy assets, so your money can grow over time for goals like buying a house or retiring. These include Brokerage Firms like Charles Schwab or Robinhood where you buy and sell stocks, bonds, and ETFs; Robo-Advisors, computer-run investing platforms like Betterment or Wealthfront that manage your portfolio for a low fee; and Mutual Fund companies like Vanguard or Fidelity that pool your money with other investors to buy a large bundle of stocks.
    - **Lending & Credit Firms** (`podcat:LendingCredit`) — firms that lend you money when you need to buy something expensive that you cannot pay for all at once. These include Mortgage Lenders, banks or specialized companies that give you loans specifically to buy a home; Consumer Finance Companies, which give out personal loans, auto loans (see `podcat:AutoLoans`), or student loans; and Credit Card Issuers, banks that give you a plastic card to borrow money on the spot for daily purchases.
        - **Auto Loans** (`podcat:AutoLoans`) — loans taken out to buy a vehicle, one pod per loan — the lender, the lien, the payment schedule, and the payoff. See `podcat:Vehicles` for the vehicle itself and its title and lien paperwork.
    - **Insurance Firms** (`podcat:Insurance`) — firms that protect you and your family from financial ruin if something bad happens. These include Life & Health Insurance firms that cover medical bills or provide money to your family if you pass away, and Property & Casualty Insurance firms that insure your car (see `podcat:AutoInsurance`), home, or apartment against accidents and theft.
        - **Auto Insurance** (`podcat:AutoInsurance`) — a car insurance policy — its coverage, claims, and proof of insurance. See `podcat:Vehicles` for the vehicle it insures.
    - **Advisory Firms** (`podcat:Advisory`) — firms and individuals who do not just hold your money, but tell you the best ways to use it. These include Financial Planners (Wealth Advisors), human experts who help you build a custom roadmap for taxes, retirement, and budgeting, and Estate Planners, specialized professionals who help you write wills and plan how to pass your money to your children. Also includes Accountants and Bookkeepers, who track your income and expenses and prepare your taxes.
1. **Home** (`podcat:Home`) — owning or renting a home, apartment, or other dwelling — the residence itself, its address and dates, leases and deeds. See `podcat:HomeProvider` for the landlords, utilities and other firms that serve it.
    - **Previous** (`podcat:Previous`) — a previous home or residence, no longer current.
    - **Provider** (`podcat:HomeProvider`) — firms that serve a home you own or rent, one pod per firm, including the account held with each — landlords, property managers and rental companies; real estate brokers; electricity, gas, heating oil and propane suppliers; water and sewer; trash, recycling and sanitation; and homeowners associations. See `podcat:Insurance` for homeowners or renters insurance and `podcat:LendingCredit` for a mortgage.
1. **Work** (`podcat:Work`) — professional roles. Employment history, resume/CV, job level, job function, industry.
1. **Things** (`podcat:Things`) — owned assets, property, and other possessions. See `podcat:Vehicles` for cars and other vehicles.
1. **Vehicles** (`podcat:Vehicles`) — related to owning and maintaining a vehicle. Each pod tagged with it holds one particular vehicle, with its registration, title, maintenance and repair history. The vehicle's paperwork — title and lien applications, odometer disclosure, purchase agreement, arbitration agreement, insurance acknowledgment, powertrain warranty and service agreement — is kept as the pod's attachments or as files in its graphs. See `podcat:VehiclesProvider` for the firms and shops that service a vehicle, `podcat:AutoLoans` for its financing, and `podcat:AutoInsurance` for its insurance.
    - **Provider** (`podcat:VehiclesProvider`) — firms and shops that keep a vehicle on the road — roadside assistance, dealerships, accessory vendors, and repair shops. See `podcat:AutoInsurance` for vehicle insurance.
1. **Travel** (`podcat:Travel`) — travel plans, trips, and related information. Loyalty programs, airlines, bus lines, trains.
    - **Trips** (`podcat:Trips`) — an individual trip being planned or taken — its own itinerary, dates, and destination-specific details, as distinct from `podcat:Travel`'s broader loyalty-program/airline/general travel information.
    - **Provider** (`podcat:TravelProvider`) — travel providers you book with — airlines, hotels, rail and bus lines, car rental companies, cruise lines, and travel agencies, including the loyalty program accounts and preferences held with each.
1. **Food** (`podcat:Food`) — food preferences, dietary restrictions, favorite restaurants, recipes, shopping lists, and other food-related interests.
1. **Sports & Entertainment** (`podcat:SportsEntertainment`) — sports events (watching or participating) and entertainment (movies, plays, jazz clubs). Favorite teams/groups, venues, streaming services, ticketing. See `podcat:Information` for other interests.
1. **Education** (`podcat:Education`) — educational history and ongoing learning — schools, degrees, certifications, transcripts, enrolled courses, and conferences attended for professional development or life-long learning.
1. **Legal** (`podcat:Legal`) — legal matters, contracts, agreements, trusts, wills, and professional legal relationships. Includes durable power of attorney and healthcare proxy agreements.
1. **Projects** (`podcat:Projects`) — involvement in a specific project or initiative.
1. **Occasions** (`podcat:Occasions`) — participation in or relationship to a specific occasion or gathering. Sporting events, concerts, etc. would be in `podcat:SportsEntertainment`. Events put on by clubs, faith groups, and other groups would be in `podcat:Groups`.
    - **Holidays** (`podcat:Holidays`) — a holiday celebrated or observed, one pod per holiday.
        - **New Year's** (`podcat:NewYears`) — New Year's Day, the first day of the calendar year.
        - **Valentine's Day** (`podcat:ValentinesDay`) — February 14, a day for romantic partners and loved ones.
        - **Easter** (`podcat:Easter`) — the Christian celebration of the resurrection of Jesus.
        - **Christmas** (`podcat:Christmas`) — December 25, the Christian celebration of the birth of Jesus, widely observed as a secular holiday.
        - **Ramadan** (`podcat:Ramadan`) — the Islamic holy month of fasting from dawn to sunset.
        - **Divali** (`podcat:Divali`) — the Hindu festival of lights (also spelled Diwali), also observed by Sikhs and Jains.
        - **Hanukkah** (`podcat:Hanukkah`) — the eight-day Jewish festival of lights.
        - **Thanksgiving** (`podcat:Thanksgiving`) — the fall harvest holiday and family meal.
        - **Halloween** (`podcat:Halloween`) — October 31, with costumes, trick-or-treating, and parties.
        - **Eid al-Fitr** (`podcat:EidAlFitr`) — the Islamic festival marking the end of Ramadan.
        - **Lunar New Year** (`podcat:LunarNewYear`) — the new year of the lunisolar calendar, celebrated across East and Southeast Asia.
        - **Independence Day** (`podcat:IndependenceDay`) — July 4, the US national holiday.
        - **Passover** (`podcat:Passover`) — the Jewish festival commemorating the Exodus from Egypt, with the Seder meal.
        - **Eid al-Adha** (`podcat:EidAlAdha`) — the Islamic festival of sacrifice, at the end of the Hajj.
        - **Mother's Day** (`podcat:MothersDay`) — a day honoring mothers.
        - **Father's Day** (`podcat:FathersDay`) — a day honoring fathers.
    - **Birthdays** (`podcat:Birthdays`) — a birthday celebration, your own or someone else's.
    - **Anniversaries** (`podcat:Anniversaries`) — a wedding, relationship, or other anniversary being marked.
    - **Weddings** (`podcat:Weddings`) — a wedding you are part of or attending.
    - **Funerals** (`podcat:Funerals`) — a funeral, memorial, or wake you are part of or attending.
1. **Information** (`podcat:Information`) — information about anything; articles, web links, documents, images. Includes topics that interest and inspire you (e.g. drawing, painting, dancing, religion, gaming, music). See `podcat:SportsEntertainment` for sports and entertainment, and `podcat:Groups` for formal memberships tied to a hobby or interest.
1. **Government** (`podcat:Government`) — government-issued credentials, tax records, and civic relationships.
    - **Federal** (`podcat:Federal`) — federal government topic (e.g. passport, federal tax records).
        - **SSN** (`podcat:SSN`) — Social Security number issued by the federal Social Security Administration.
        - **Passport** (`podcat:Passport`) — passport issued by the Department of State.
    - **State** (`podcat:State`) — state government topic (e.g. driver's license, state tax records).
        - **Birth Certificate** (`podcat:BirthCertificate`) — a birth certificate issued by a state agency that issues and holds these records.
        - **Drivers License** (`podcat:DriversLicense`) — a driver's license issued by a state agency that issues and holds these records.
        - **Marriage License** (`podcat:MarriageLicense`) — a marriage license, and the certificate it becomes once the marriage is solemnized and recorded, issued under state law.
1. **Companies** (`podcat:Companies`) — a catch-all for your relationships with companies and organizations that provide services and/or products to you that are not included in more specific categories such as `podcat:Finances`, `podcat:HealthWellness`, `podcat:Food`, etc. — the firms that serve a home (landlords, utilities) belong in `podcat:HomeProvider`, travel firms in `podcat:TravelProvider`, and the shops that service a vehicle in `podcat:VehiclesProvider`.
    - **IdVerification** (`podcat:IdVerification`) — companies that verify who you are, or a single fact about you such as your age, and issue you a credential attesting to it — age-verification providers, identity-proofing services, and other credential issuers. A pod of this category holds the credentials a provider issued you, as files, alongside that provider as an `s:WebsiteService` member.

### Organizational Categories

`podcat:Organization` categories organize a person's professional and organizational-role information:

1. **Customers** (`podcat:Customers`) — customer organizations. Can be renamed, e.g. to "Clients".
1. **Sales & Marketing** (`podcat:SalesMarketing`) — sales and marketing activities, campaigns, and related organizations.
    - **Prospects** (`podcat:Prospects`) — customer prospects. Can be renamed, e.g. to "Client prospects".
1. **Products & Services** (`podcat:ProductsServices`) — pods about a specific product or service the organization offers. Work in progress toward one is Research or Development.
    - **Research** (`podcat:Research`) — research behind the organization's products or services. Most relevant to product companies, though a services firm may research its own service offerings.
    - **Development** (`podcat:Development`) — development of the organization's products or services. Most relevant to product companies, though a services firm may develop specific service offerings.
1. **Partners** (`podcat:Partners`) — firms that provide goods and services.
1. **People (org)** (`podcat:People(org)`) — people the organization interacts with in a working capacity.
    - **Employees** (`podcat:Employees`) — related to employees.
    - **Consultants** (`podcat:Consultants`) — engaged consultants.
    - **Others (org)** (`podcat:Others(org)`) — people associated with the organization who don't fit Employees, Consultants, or Colleagues.
    - **Colleagues** (`podcat:Colleagues`) — coworkers and peers within the organization not tracked as formal Employee records.
    - **Advisors** (`podcat:Advisors`) — individuals who advise the organization in a non-employee capacity.
    - **Board of Directors** (`podcat:BoardOfDirectors`) — the organization's board members.
    - **Direct Reports** (`podcat:DirectReports`) — employees who report directly to a specific manager or role within the organization.
    - **Manager(s)** (`podcat:Managers`) — the manager or managers a specific employee or role reports to within the organization.
1. **KB** (`podcat:KB`) — corporate knowledge bases.
1. **Projects (org)** (`podcat:Projects(org)`) — projects related to R&D, manufacturing, sales, marketing, operations, HR, etc.
1. **Meetings** (`podcat:Meetings`) — face-to-face or online meetings, whether internal or with clients/customers. See also Events (org) for external, travel-to or larger-scale gatherings.
1. **Events (org)** (`podcat:Events(org)`) — external events that people travel to, or larger-scale gatherings — conferences, webinars, town halls, and similar events. See also Meetings for ordinary internal or client/customer meetings.
    - **Conferences** (`podcat:Conferences`) — a conference or professional gathering.
1. **Suppliers** (`podcat:Suppliers`) — companies that supply goods or services to this organization.
1. **Legal (org)** (`podcat:Legal(org)`) — contracts and agreements.
1. **Government (org)** (`podcat:Government(org)`) — interactions with government organizations.
1. **Finances (org)** (`podcat:Finances(org)`) — corporate finance-related matters.
    - **Banking & Payments (org)** (`podcat:BankingPayments(org)`) — firms that help organizations store, access, and move their cash. These include Retail Banks & Credit Unions, which provide checking accounts, savings accounts, and debit cards. These also include Payment Processors like Visa, Mastercard, or PayPal.
    - **Investing (org)** (`podcat:Investing(org)`) — investment firms, private equity firms, venture capitalists, brokerage firms like Charles Schwab, and mutual fund companies like Vanguard or Fidelity.
    - **Lending & Credit (org)** (`podcat:LendingCredit(org)`) — banks or specialized companies that give loans for specific purposes, and Credit Card Issuers that give employees a card for travel and related expenses.
    - **Insurance (org)** (`podcat:Insurance(org)`) — firms that protect organizations from risks.
    - **Advisory (org)** (`podcat:Advisory(org)`) — financial planners, outsourced CFO consultants, accountants, bookkeepers, and tax preparers.

### Pet Categories

`podcat:Pet` categories organize the information about one pet's life, in a pod space rooted at `podcat:Pet` — one space per pet. A pod about the pet itself, in its owner's own space, is tagged `podcat:Pets` from the Person branch instead.

1. **Health** (`podcat:PetHealth`) — a pet's health: its medical care and the insurance that pays for it.
    - **Medical** (`podcat:PetsMedical`) — a pet's medical care — veterinarians, prescriptions, medications and dosing instructions, devices, diagnoses, and treatments.
        - **Veterinarians** (`podcat:PetsVeterinarians`) — veterinary practices and providers a pet sees for care.
        - **Vet Visits** (`podcat:PetVetVisits`) — appointments with a veterinarian, and the record of each visit — reason, findings, and follow-up.
        - **Medications** (`podcat:PetMedications`) — medicines a pet takes, with dosage, schedule, and refill details.
        - **Vaccinations** (`podcat:PetVaccinations`) — a pet's vaccination history and certificates, e.g. a rabies certificate, and when each booster is due.
        - **Devices** (`podcat:PetsDevices`) — medical devices and supplies used in a pet's care, e.g. syringes, nebulizers, and injection solutions.
    - **Insurance** (`podcat:PetInsurance`) — a pet's health insurance policy, its coverage, and claims.
1. **Care & Feeding** (`podcat:PetsCareAndFeeding`) — day-to-day instructions for someone else to take care of a pet — a pet's diet, food providers, feeding instructions and schedule, dietary restrictions, where they sleep, and other routine care.
    - **Diet** (`podcat:PetDiet`) — what a pet eats — food brands and where to buy them, portions, feeding schedule, treats, and dietary restrictions.
    - **Grooming** (`podcat:PetGrooming`) — grooming routines — bathing, brushing, nail trimming, and dental care. See `podcat:PetGroomers` for the people who do it.
    - **Exercise** (`podcat:PetExercise`) — walks, play, and other exercise a pet needs, and when.
1. **Care Providers** (`podcat:PetCareProviders`) — people and businesses who look after a pet, other than for medical care. See `podcat:PetsVeterinarians` for veterinary care.
    - **Sitters & Walkers** (`podcat:PetSitters`) — pet sitters and dog walkers.
    - **Boarding** (`podcat:PetBoarding`) — kennels and other boarding facilities that keep a pet while its owner is away.
    - **Groomers** (`podcat:PetGroomers`) — groomers and grooming salons.
    - **Trainers** (`podcat:PetTrainers`) — trainers and behaviorists, and the classes a pet attends.
1. **Records** (`podcat:PetRecords`) — official and identifying records about a pet.
    - **Registration** (`podcat:PetRegistration`) — a pet's license or registration with a city or county, and its license tag.
    - **Microchip** (`podcat:PetMicrochip`) — a pet's microchip number and the registry it is enrolled with.
    - **Adoption & Pedigree** (`podcat:PetOrigin`) — where a pet came from — adoption papers, breeder, purchase records, and pedigree.
1. **Things** (`podcat:PetThings`) — a pet's belongings and supplies — crate, carrier, bed, collar, and toys.
1. **Travel** (`podcat:PetTravel`) — traveling with a pet — pet passport, health certificates for travel, and airline or hotel pet rules.

### Pod Categories File

**`pod-categories.ttl`** — The pod categories, defining a `skos:ConceptScheme` rather than an OWL class hierarchy:
  - *Individuals*: `podcat:PodCategoryScheme` (a `skos:ConceptScheme`), `podcat:Person`/`podcat:Organization`/`podcat:Pet` (its three `skos:hasTopConcept` top concepts), and every other category concept — each a plain `skos:Concept`, with a `skos:prefLabel` for its display name, a `skos:broader` value naming its parent concept, and `skos:inScheme podcat:PodCategoryScheme`. A category concept's type is just `skos:Concept`, scoped to the app's own scheme via `skos:inScheme`.
  - No `podcat:` property of its own — each `pod-category-templates.ttl` template pod instead carries its own `pod:category` value naming the concept it's a template for (see [Pod Ontology File](#pod-ontology-files) above).

### Category Extensions

A **category extension** (`pod-category-ext/`) is a bundle an organization publishes so that other instances of the app can tag, search and validate pods of a category the app's own taxonomy does not define. One self-contained file per publisher carries three things: the publisher's own `skos:ConceptScheme`, the `skos:Concept` individuals in it, and a `pod:TemplatePod` for each. The member shape those templates name sits beside it in `pod-category-ext/shacl/`.

#### Why an extension rather than a new category concept

`podcat:PodCategoryScheme` is this app's curated taxonomy of the *kinds* of thing a person tracks — Groups, Medical, Vehicles. A single named organization is not one of those kinds; it is an instance of one. Adding it there would grow the shipped taxonomy by one concept per organization anyone ever joins, and would oblige `pod-category-templates.ttl` to grow with it (integrity.md's TTL-6 requires a template per concept).

Neither `pod-categories.ttl` nor `pod-category-templates.ttl` changes to accommodate an extension. Two useful consequences follow: `images/pod-categories/pod-categories.png` (PNG-5) stays correct as extensions are added, and TTL-7's invariant — every template in `pod-category-templates.ttl` carries `pod:memberShape pshapes:ContactInfoShape`, with no exception — stays **true**, because an extension's template is not in that file. Variation arrives only with an extension.

#### How an extension links to the taxonomy

With `skos:broadMatch`, never `skos:broader`. SKOS reserves `skos:broader` for hierarchy *within* one concept scheme and provides the `skos:mappingRelation` family — of which `skos:broadMatch` is one — for links *between* schemes. An extension concept is by definition in another scheme, so `skos:broadMatch` is the correct predicate and `skos:broader` would be a misuse.

That link is load-bearing, not decorative, in two ways. It is what lets a broader-category search reach an extension concept: a search for the `broadMatch` target, or for any concept above it, matches a pod tagged with the extension concept. And it is the fallback suggestion on a share: a recipient whose app does not have the extension installed cannot adopt the extension concept as a category tag, so the `broadMatch` target is suggested in its place. `shacl/pod-shacl.ttl`'s `:InSchemeConceptShape`, which both `pod:category` and `pod:categoryTag` values must conform to, accordingly requires a concept in *some* `skos:ConceptScheme` rather than in `podcat:PodCategoryScheme` specifically; integrity.md's **TTL-8** carries what SHACL cannot, requiring every extension concept to sit in its own file's scheme, carry exactly one `skos:broadMatch` to a `podcat:` concept, never use `skos:broader` across schemes, and have a matching `pod:TemplatePod` in the same file.

#### What a bundle contains

One file per publisher, holding three things:

- a `skos:ConceptScheme` of the publisher's own;
- one or more `skos:Concept` individuals in it, each carrying exactly one `skos:broadMatch` into `podcat:PodCategoryScheme`;
- a `pod:TemplatePod` per concept, naming whichever `pod:memberShape` that publisher requires.

Its shapes file sits beside it in `pod-category-ext/shacl/`.

That third item is the point of the mechanism. Every template in `pod-category-templates.ttl` names the same `pod:memberShape`, `pshapes:ContactInfoShape`, so a member graph is validated as a generic contact-info profile whatever its category. An extension's template may name a different shape — which is what makes `pod:memberShape` a genuine per-category hook rather than a constant.

An extension is expected to mint **no vocabulary of its own**. The terms its shape constrains should already exist in `persona.ttl`, `other/`, or `persona-ext/`; what belongs to the publisher is the shape — which fields it requires, how many values it permits, and which values it recognizes. See [Where a New Term Goes](CLAUDE.md#where-a-new-term-goes), whose rule 5 is what usually leaves an extension with nothing to declare beyond its scheme, template, and shape.

For a worked extension — a society's member directory form, its concept, template and shape, and the pod whose member graphs it validates — see [example.md](example.md#boston-hub-society).

## Persona Ontology

The Persona ontology defines a formal, machine-readable model of a person. It is used by triples stored in `pod:Graph` instances.

We represent a person with the `p:Person` class — an app-specific subclass of CCO `Person` (`cco:ont00001262`). The user's own `p:Person` individual always uses the IRI `:Self` across all of their graphs; other people are assigned locally-minted named IRIs of the form `:Given_Family`, and organizations named IRIs of their own.

<p align="center"><img src="images/persona-ontology/persona.png" alt="Persona model"></p>

The persona ontology is used to describe the contents of **graphs** of **pods** (see [Pod Ontology](#pod-ontology), including its [Graphs](#graphs) subsection). These graphs, when describing people, function as *named-graph slices* — each is an independent facet of an identity in a specific pod context, carrying the claims relevant to that graph: names, addresses, phone numbers, SSNs, physical characteristics, parent-child relationships, social connections, payment cards, and more. The Persona ontology reuses existing well-known ontologies wherever possible and defines new terms only where no suitable existing term exists.

### Key Properties and Classes

This section describes the most fundamental properties and classes in the Persona ontology. A person's identity data is spread across multiple named-graph slices — each a graph embedded in some pod DataBook, and within each one the person is a single `p:Person` individual. The user's slices share the IRI `:Self`; each other person's slices share their locally-assigned named IRI.

**Classes:**

- `p:Person` — an app-specific subclass of CCO `Person` (`cco:ont00001262`). Within a graph (named-graph slice), each person is a single `p:Person` individual, and a graph may name several — a social network names each of its members. The user's own `p:Person` always uses the IRI `:Self`, shared across all of their graphs. Other people, groups, and organizations are assigned locally-minted named IRIs of their own. `:Self` is a local IRI and is never exposed externally over the PDN, so there are no collisions between instances of the app. All identity data — names, identifiers, addresses, social networks, payment cards, and more — attaches to that person's individual.

### Social Classes and Properties

This section describes classes and properties related to a person's social network.

**Classes:**

- `cco:ont00001183` — Social Network

**Properties:**

- `p:hasSocialNetwork` — a social network — other people known by the `p:Person` carrying the social network. The holder is not included as a member part of the social network object, but *is* considered to be a part of it by virtue of holding the network entity.
- `BFO_0000115` — has member part. Links to `p:Person` members of this network.

#### Named Graph Scoping and Graph-Specific Membership

A `BFO_0000115` (has member part) triple on a Social Network individual — a person's family network naming one of its members, say — targets that member as a person entity, not as a graph-specific slice of their data. The named graph architecture provides the isolation: that triple lives inside its own named graph, and when an application needs one person's family graph data it queries that graph together with the other graphs about them, rather than the full merged dataset. (For a worked instance of this pattern, see [example.md](example.md#taking-care-of-sophia).)

This is the correct design for three reasons:

- **BFO semantics**: changing the range of `BFO_0000115` to a DataBook document IRI (e.g. `<http://www.example.org/tpod/graphs/graph-NN>`) would be a semantic error — the range of `has member part` must be a continuant (a person or group), not a document.
- **Model simplicity**: introducing graph-specific "view" individuals — one per person per graph — would add a layer of per-graph person individuals that the model deliberately does without.
- **Tooling maturity**: annotating the triple with RDF-star (`<< :FamilyNetwork BFO_0000115 :Member >> tpod:inContext <...>`) is a valid future option, but is not yet supported by Protégé and remains non-standard.

The practical implication is that the **merged whole-dataset dump** (see [Validation](example.md#validation)) correctly finds all reachability links across the full dataset, while **application queries** that display a social network's members should join against specific named graphs rather than the full triplestore merge.

### Possession-Related Classes and Properties

This section describes properties and classes related to things a person has, holds, possesses, has purchased, or rents.

- Physical plastic/paper cards are `MaterialArtifact` subclasses that include driver's license, health insurance card, payment card, etc.
- Physical wallets — `p:hasPhysicalCard` records that a `p:Person` possesses a card, wallet-contained or not; BFO `located in` separately records that a specific card is currently inside a specific `p:Wallet`. It is `located in` rather than `continuant part of`, because a card kept in a wallet is not part of the wallet. These are independent, complementary facts, not alternatives — a wallet-contained card carries both.

<p align="center"><img src="images/persona-ontology/persona-card.png" alt="Card possessions model"></p>

**Classes:**

- `p:PhysicalCard` — a physical plastic or paper card (held in a wallet or carried directly). A CCO Information Bearing Artifact: the card is the object, carrier of the record printed on it, and a scan of it is a file that pictures it (see [Records, Paper Originals, Scans and Credentials](other-ontologies.md#records-paper-originals-scans-and-credentials) in other-ontologies.md).
- `p:PhysicalHealthInsuranceCard` (subclass of `p:PhysicalCard`) — a physical health insurance membership card.
- `p:PhysicalDriversLicense` (subclass of `p:PhysicalCard`) — a state-issued driver's license card.
- `p:PhysicalPaymentCard` (subclass of `p:PhysicalCard`) — a physical credit or debit card.
- `p:PhysicalSocialSecurityCard` (subclass of `p:PhysicalCard`) — a paper or plastic card issued by the Social Security Administration.
- `p:Wallet` — a physical wallet that can hold cash as well as various kinds of paper or plastic identity or payment cards.

**Properties:**

- `is carrier of` (from BFO) — links a physical card to the record printed on it, such as an `idoc:DriversLicense`.
- `p:hasWallet` — links a `p:Person` to a physical wallet.
- `p:hasPhysicalCard` — links a `p:Person` to a `p:PhysicalCard` they possess, whether carried directly or held inside a wallet.
- `p:hasPet` — links a `p:Person` to a `pets:Pet` individual (range referenced by name only, no `owl:imports`). What a pet *is* — species, breed, medications — is modeled entirely in the [Pets Ontology](other-ontologies.md#pets-ontology), a separate `other/pets.ttl` peer ontology; `persona.ttl` holds only this thin link, keeping it scoped to a person's own identity rather than accumulating unrelated domains.
- `p:hasVehicle` — links a `p:Person` to a `v:Vehicle` individual (range referenced by name only, no `owl:imports`). What a vehicle *is* — type, make, model, specifications — is modeled entirely in the [Vehicles Ontology](other-ontologies.md#vehicles-ontology), a separate `other/vehicles.ttl` peer ontology, following the exact same thin-link pattern as `p:hasPet`.
- `p:hasIdentityDocument` — links a `p:Person` to an `idoc:IdentityDocument` individual (range referenced by name only, no `owl:imports`). What an identity document *is* — its subclasses `idoc:BirthCertificate`/`idoc:DriversLicense`/`idoc:Passport` and their identity claims — is modeled entirely in the [Identity Documents Ontology](other-ontologies.md#identity-documents-ontology), a separate `other/identity-documents.ttl` peer ontology, following the exact same thin-link pattern as `p:hasPet`/`p:hasVehicle` — and the one place where that pattern's abstract-superclass fan-out really earns its keep, since a single link property here serves three concrete document subtypes there.
- `p:hasBankAccount` — links a `p:Person` to a `banking:CheckingAccount` individual (range referenced by name only, no `owl:imports`). What a checking account, and the `banking:DebitCard` that draws on it, *are* is modeled entirely in the [Banking Ontology](other-ontologies.md#banking-ontology), a separate `other/banking.ttl` peer ontology, following the same thin-link pattern. See [Finance-Related Classes and Properties](#finance-related-classes-and-properties).
- `p:hasEducation` — links a `p:Person` to an `education:EducationRecord` individual (range referenced by name only, no `owl:imports`). What a stage of schooling *is* — institution, location, year, degrees — is modeled entirely in the [Education Ontology](other-ontologies.md#education-ontology). Repeat the property for each stage; which stage a record represents is carried there by `education:educationLevel`, so one link property serves them all.
- `p:hasMarriage` — links a `p:Person` to a `marriages:MarriageRecord` individual (range referenced by name only, no `owl:imports`). What a marriage record *is* — its two spouses, date, issuing state, ceremony, and recording — is modeled entirely in the [Marriages Ontology](other-ontologies.md#marriages-ontology). Repeat the property for each marriage; either spouse may assert it to the same record, since which persons the record names as spouses is carried there, by `marriages:party`, not by this link.

### Accounts

This section describes properties and classes related to a person's relationship with an online service provider. An online service account (`OnlineServiceAccount`, CCO `ent00000033`) records a person's credentials and identity with an online service provider such as Google or AT&T. `sa:ServiceAccount` (`other/service-accounts.ttl` — see [Service Accounts Ontology](other-ontologies.md#service-accounts-ontology)) is the template label for a graph whose purpose is to carry one of these accounts' login credentials; the individual it labels is always multi-typed `ent00000033` as well, so the properties below apply to it directly, with no change to any of their domains. There is no `p:hasServiceAccount` link property: CCO's own `holds user account` already plays that role, so `persona.ttl` adds nothing of its own here.

**Properties:**

- `holds user account` (CCO) — links a `p:Person` to an `OnlineServiceAccount`.
- `has service name` (CCO) — the name of the online service (e.g. "Google").
- `has service URI` (CCO) — the URI of the online service.
- `has user handle` (CCO) — the user's handle or username on the service.
- `sa:hasPassword` — the password credential for an `OnlineServiceAccount` (defined in `other/service-accounts.ttl`, alongside the class it constrains rather than in `persona.ttl`, since neither its domain nor its range is a `p:Person`).

### Finance-Related Classes and Properties

This section describes properties and classes related to a person's interactions with financial institutions. The classes themselves live in the separate `other/banking.ttl` peer ontology — see [Banking Ontology](other-ontologies.md#banking-ontology) — leaving `persona.ttl` with just the thin link into them.

**Classes** (in `other/banking.ttl`):

- `banking:CheckingAccount` — a bank checking account held by a person, linked to a debit card.
- `banking:DebitCard` — a debit card, multi-typed alongside CCO `ent00000051`.

**Properties:**

- `p:hasBankAccount` (`persona.ttl`) — links a `p:Person` to a `banking:CheckingAccount` they hold.
- `banking:accessesBankAccount` (`other/banking.ttl`) — links a `banking:DebitCard` to the `banking:CheckingAccount` it draws funds from; it lives there rather than in `persona.ttl` because neither of its endpoints is a `p:Person`.

### Contact-Related Classes and Properties

The table below maps every JSContact (RFC 9553) property to its representation in the Persona ontology. Properties `persona.ttl` defines for JSContact alignment are marked **JSC**.

| JSContact Property | Card. | Ontology Representation | Via | SHACL constraint |
|---|:---:|---|---|:---:|
| `name.full` | 0..1 | `cco:ent00000001` FullName | `designated by` | max 1 |
| `name.given` | 0..1 | `cco:ent00000002` GivenName | `designated by` | max 1 |
| `name.surname` | 0..1 | `cco:ent00000004` FamilyName | `designated by` | max 1 |
| `name.given2` | 0..1 | `cco:ent00000003` AdditionalName | `designated by` | max 1 |
| `name.surname2` | 0..1 | `cco:ent00000058` Surname2 | `designated by` | max 1 |
| `name.prefix` | 0..1 | `cco:ent00000057` Title/HonorificPrefix | `designated by` | max 1 |
| `name.suffix` | 0..1 | `cco:ent00000005` Suffix (Jr., Sr., III) | `designated by` | max 1 |
| `name.credential` | 0..1 | **JSC** `p:Credential` (MD, PhD, Esq.) | `designated by` | max 1 |
| `nicknames` | 0..1 | `cco:ont00000990` Nickname | `designated by` | max 1 |
| `name.altName` | 0..1 | `cco:ent00000006` AlternateName | `designated by` | max 1 |
| `emails` | 0..N | `cco:ent00000024` EmailAddress | `designated by` | — |
| ↳ `contexts` | 0..N | **JSC** `p:contactContext` annotation | annotation property | — |
| `phones` | 0..N | `cco:ent00000023` TelephoneNumber | `designated by` | — |
| ↳ `contexts` | 0..N | **JSC** `p:contactContext` annotation | annotation property | — |
| ↳ `features` | 0..N | **JSC** `p:phoneFeature` annotation | annotation property | — |
| `addresses` | 0..N | `cco:ent00000010` USPostalAddress | (address pattern) | — |
| ↳ `contexts` | 0..N | **JSC** `p:contactContext` annotation | annotation property | — |
| `anniversaries` (birth) | 0..1 | `cco:ent00000046` Birthdate | `designated by` | max 1 |
| `anniversaries` (other) | 0..N | **JSC** `p:Anniversary` | `p:hasAnniversary` | — |
| ↳ `kind` | — | **JSC** `p:anniversaryKind` | datatype property | — |
| ↳ `date` | — | **JSC** `p:anniversaryDate` | datatype property | — |
| ↳ `label` | — | **JSC** `p:anniversaryLabel` | datatype property | — |
| `organizations[].name` | 0..1 | `cco:ent00000047` OrganizationName | `designated by` | max 1 |
| `organizations[].units` | 0..1 | **JSC** `p:OrganizationUnit` | `designated by` | max 1 |
| `titles[].name` | 0..1 | **JSC** `p:JobTitle` | `designated by` | max 1 |
| `onlineServices` (account) | 0..N | `cco:ent00000033` OnlineServiceAccount | `holds user account` | — |
| `onlineServices` (URL) | 0..N | **JSC** `p:WebURL` | `designated by` | — |
| ↳ `service` | 0..N | **JSC** `p:serviceLabel` annotation | annotation property | — |
| `personalInfo` | 0..N | **JSC** `p:PersonalInfo` | `p:hasPersonalInfo` | — |
| ↳ `kind` | — | **JSC** `p:personalInfoKind` | datatype property | — |
| ↳ `value` | — | **JSC** `p:personalInfoValue` | datatype property | — |
| ↳ `level` | — | **JSC** `p:personalInfoLevel` | datatype property | — |
| `photos[].uri` | 0..N | **JSC** `p:hasPhoto` (xsd:anyURI) | datatype property | — |
| `legalName` | 0..1 | `cco:ont00001331` Legal Name | `designated by` | — |
| `uid` | 1 | IRI of the `p:Person` individual | — | — |
| `notes` | 0..N | `Person` Note via `has text value` | `designated by` | — |
| `relatedTo` | 0..N | `BFO_0000115` (member) | object property | — |
| `updated` | 0..1 | [`version:`](pod-databook.md#version) in the DataBook YAML frontmatter | YAML field | — |
| `language` | 0..1 | *(not yet mapped)* | — | — |
| `preferredLanguages` | 0..N | *(not yet mapped)* | — | — |

### Personality-Related Classes and Properties

This section describes the class and properties, defined in `persona.ttl`, that model a self-assessed personality result from a named framework (MBTI, Big Five, DISC, Enneagram, etc.).

**Classes:**

- `p:PersonalityAssessment` — a self-assessment of personality, temperament, or social style from a named framework.

**Properties:**

- `p:hasPersonalityAssessment` — links a `p:Person` to one of their `p:PersonalityAssessment` individuals; repeatable (a person may record results from more than one framework).
- `p:personalityFramework` — the named framework or instrument (e.g. `"MBTI"`, `"Big Five"`, `"DISC"`, `"Enneagram"`) (domain `p:PersonalityAssessment`).
- `p:personalityResult` — the self-assessed result or type code within that framework, e.g. `"INFJ"` (domain `p:PersonalityAssessment`).
- `p:personalityAssessmentDate` — the date the self-assessment was taken or last confirmed (domain `p:PersonalityAssessment`).

### Modeling Details

This section describes a few details related to modeling names and addresses.

**Peer name pattern**: All name types (FullName, GivenName, FamilyName, AlternateName) connect directly to a `p:Person` via `designated by` (`ont00001879`). They are siblings, not nested under a PersonName parent. Legal names belong to the birth certificate graph (annotated `pod:shape idocshapes:BirthCertificateShape`); a preferred/goes-by name (AlternateName) belongs to each social or professional graph where it applies.

**Address history**: Each address graph carries a `p:Person` with a USPostalAddress and an `AddressDesignation` with a `TemporalInterval` (start date required; no end date = current address).

### Persona Templates

Every graph is classified by a **template type label class** — a documentation-only grouping, not an `rdfs:subClassOf` hierarchy — asserted via `rdf:type` directly on the graph's own real content individual (except `p:ContactInfo`, never asserted anywhere — see its own bullet below). A graph declares its template as the `shape` field of its own `tpod.member[]`/`tpod.tool[].graph[]` entry (inside its owning pod DataBook's frontmatter — see [pod-databook.md](pod-databook.md#the-tpod-block)) — as the shape CURIE that validates it (`pod:shape`'s range is `sh:NodeShape`, not the template label class itself), e.g. `sashapes:ServiceAccountShape` for a graph carrying `sa:ServiceAccount` content; `pod:shape` is 0..N, so a single graph may declare more than one value when it holds more than one template's worth of content at once (e.g. a bank's own claimed graph carrying `sashapes:ServiceAccountShape`, `bankingshapes:DebitCardShape`, and `bankingshapes:CheckingAccountShape` together).

`persona.ttl` itself declares exactly one such label — `p:ContactInfo`, the generic contact-info profile every core category's `pod:member` graphs are validated against, reused across so many unrelated categories that it has no single category concept of its own to attach a template pod to. Every other template label class listed below lives in an `other/*.ttl` peer ontology alongside the rest of its own domain's modeling (the organization-profile, physical-characteristics and physician forms instead target `o:Organization` and `p:Person` directly — see [Form Shapes](#form-shapes)), each linked from its class-level `pod:TemplatePod` template (in `pod-category-templates.ttl`) via `pod:formShape` (`pod.ttl`) — so the shape is reachable by looking up the `pod:TemplatePod` whose own `pod:category` value names the corresponding concept, see [Lazy Instantiation](app-behavior.md#lazy-instantiation) in app-behavior.md:

| Template label class | Ontology |
|---|---|
| `pets:Pet`, `pets:PetMedicationRecord` | [`other/pets.ttl`](other-ontologies.md#pets-ontology) |
| `v:Vehicle` | [`other/vehicles.ttl`](other-ontologies.md#vehicles-ontology) |
| `idoc:BirthCertificate`, `idoc:DriversLicense`, `idoc:Passport` | [`other/identity-documents.ttl`](other-ontologies.md#identity-documents-ontology) |
| `ma:MedicalAppointmentRecord` | [`other/medical-appointments.ttl`](other-ontologies.md#medical-appointments-ontology) |
| `sa:ServiceAccount` | [`other/service-accounts.ttl`](other-ontologies.md#service-accounts-ontology) |
| `banking:DebitCard`, `banking:CheckingAccount` | [`other/banking.ttl`](other-ontologies.md#banking-ontology) |
| `residences:Residence` | [`other/residences.ttl`](other-ontologies.md#residences-ontology) |
| `itineraries:Itinerary` | [`other/itineraries.ttl`](other-ontologies.md#itineraries-ontology) |

Which SHACL shape validates each of these, which `*-shacl.ttl` file defines it, and which categories declare it up front are all in [Form Shapes](#form-shapes) below, generated from the `.ttl` files rather than maintained here.

The SSN designator class `cco:ent00000008` has no template label class of its own — it's just a designator on `:Self` directly — so `podcat:SSN` reuses `pshapes:SSNShape` from `shacl/persona-shacl.ttl` rather than adding one.

**Government-issued identity documents** — `idoc:BirthCertificate`, `idoc:DriversLicense`, and `idoc:Passport` are also subclasses of `idoc:IdentityDocument` (artifact instance use), on top of their template-label use. `idoc:IdentityDocument` is the class for government-issued documents that formally identify a person, defined in the separate `other/identity-documents.ttl` peer ontology — see [Identity Documents Ontology](other-ontologies.md#identity-documents-ontology). The property `p:hasIdentityDocument` (`persona.ttl`; domain: `p:Person`, range: `idoc:IdentityDocument`) links a person to the government document they hold. Each government-ID graph declares one named individual of the document type and links it from `:Self`, held by that pod's form tool. `p:ContactInfo` is a format label only — not a government-issued document, and not a subclass of `idoc:IdentityDocument`.

- `p:ContactInfo` — label for graphs that carry a person's contact details in the JSContact (RFC 9553) format. A digital contact format (RFC 9553) — not a government-issued identity document, and therefore not a subclass of `idoc:IdentityDocument`. Declared as `shape: "pshapes:ContactInfoShape"` in the graph's own `tpod.member[]`/`tpod.tool[].graph[]` entry. SHACL shape `:ContactInfoShape` (in `shacl/contactinfo-shacl.ttl`) enforces:
  - **Required**: exactly one `GivenName` designator.
  - **Optional**: `OrganizationName`, all other name components, `OrganizationUnit`, `JobTitle`, contact channels (`Email`/`TelephoneNumber`), addresses, online services, anniversaries, personal info, photo.
  - **Max 1** on all single-valued name and organization components.

  Its `sh:targetClass` is the broad `p:Person` rather than a narrow reified document class, since it validates a member's own individual in place rather than a separate document. integrity.md's TTL-3, which otherwise requires a graph to assert its shape's target class via `rdf:type`, therefore exempts it — together with a category extension's member shape, such as `bhsshapes:MemberShape`, for the same reason — since a `pod:member` stub graph need carry no `p:Person` individual at all (e.g. an organization's own self-claimed member stub).

  See the [JSContact field coverage table](#contact-related-classes-and-properties) above for the complete mapping.

### Persona Ontology Files

- **`persona.ttl`** — The Persona ontology. Imports the domain ontologies above and documents which classes and properties the app uses (required vs. optional). Defines `p:Person` (Elepod-specific subclass of CCO `Person`), the thin `hasX` link properties into the `other/` peer ontologies (`p:hasPet`, `p:hasVehicle`, `p:hasIdentityDocument`, `p:hasBankAccount`, `p:hasEducation` — each referenced by name with no `owl:imports` in either direction), app-specific extension properties (`p:hasSocialNetwork` and others), the physical card and wallet classes, and the whole JSContact (RFC 9553) alignment layer: `p:ContactInfo` (the one template type label class this file declares — never asserted via `rdf:type` anywhere), the designator classes `p:Credential`/`p:WebURL`/`p:OrganizationUnit`/`p:JobTitle`, the annotation properties `p:contactContext`/`p:phoneFeature`/`p:serviceLabel`, `p:hasPhoto`, and the `p:Anniversary`, `p:PersonalInfo`, and `p:PersonalityAssessment` classes with their own properties (see [Contact-Related Classes and Properties](#contact-related-classes-and-properties) and [Personality-Related Classes and Properties](#personality-related-classes-and-properties)). Everything here is either a property of a `p:Person` directly or a thin link out to a domain modeled elsewhere; each record/document class a person merely *has* lives in its own `other/*.ttl` peer ontology instead. Also defines `p:specialty` — a physician's medical specialty (e.g. "Cardiology"), domain `p:Person` directly rather than `ma:MedicalAppointmentRecord`, since it describes the physician themselves, not the appointment; backs the tool `podcat:PrimaryCarePhysician`'s template declares.

- **`pod-category-templates.ttl`** — Class-level `pod:Pod` templates for category concepts, 155 in total. Holds one template pod individual per `pod-categories.ttl` concept, the three SKOS top concepts `podcat:Person`/`podcat:Organization`/`podcat:Pet` included (see integrity.md's TTL-6 — a pod may legitimately be tagged with any of them — a pod standing for an organization, in a space for it, is tagged `podcat:Organization`) — plus one, `ctpl:UserDefinedTemplatePod`, with **no** `pod:category` value at all, which supplies the member baseline of a pod created with no category tag (the Custom/UserDefined case — see [Lazy Instantiation](app-behavior.md#lazy-instantiation) in app-behavior.md). Each of the other 154 carries its own `pod:category` value naming the concept it's a template for — the sole route to a template individual (Lazy Instantiation applies it to a pod when a member adds a category tag naming that concept). Each is typed solely `pod:TemplatePod` — `pod:TemplatePod` and `pod:SharedPod` are disjoint, so a template pod carries no member composition of its own, just its shape property/properties pointing to SHACL shape(s) — in `shacl/persona-shacl.ttl` or `shacl/contactinfo-shacl.ttl` for a template targeting a `persona:`-defined class, otherwise in the `other/shacl/*-shacl.ttl` file paired with whichever `other/*.ttl` peer ontology declares that template label class (see the table in [Persona Templates](#persona-templates)) — following two patterns: (1) `pod:memberShape pshapes:ContactInfoShape` plus a `pod:declaresTool` node whose `pod:formShape` carries the category's own real shape — the 21 whose real content is held by a form tool (Passport, SSN, BirthCertificate, DriversLicense, MarriageLicense, MedicalAppointment, Pet, PetMedications, PetProfile, VehicleProfile, Companies, BankingPayments, Home, HomeProvider, Trips, TravelProvider, Groups, Organization — each a reified document/account/organization type, TravelProvider's and HomeProvider's being the loyalty/service account held with that provider — plus HealthWellness, PrimaryCarePhysician, and PetsCareAndFeeding, each a more modest shape with every property optional) — plus `ctpl:IdVerificationTemplatePod`, whose declared tool is a `pod:Browser` rather than a form — `podcat:BankingPayments` carries three `pod:formShape` values at once (`ServiceAccountShape`, `DebitCardShape`, `CheckingAccountShape`), since a single bank-claimed tool graph there holds all three templates' content together — `podcat:PrimaryCarePhysician` similarly carries two (`PrimaryCarePhysicianShape`, `ContactInfoShape`), since a physician's own tool graph doubles as both an optional specialty record and a contact-info profile; (2) `pod:memberShape pshapes:ContactInfoShape` alone, declaring no tool, for every other templated category (132 of them, including `ctpl:PersonTemplatePod`, `ctpl:FamilyTemplatePod`, its three relative children, `ctpl:OthersTemplatePod`), plus `ctpl:UserDefinedTemplatePod` — each either a purely organizational category or the fallback for a pod with no category tag, with no document type or tool content of its own. `pod:memberShape pshapes:ContactInfoShape` itself is asserted directly and identically on all 155 individuals in this file, with no exception (integrity.md's TTL-7) — a uniformity scoped to `pod-category-templates.ttl` on purpose, since a template published by a [category extension](#category-extensions) may name any member shape it likes — not hoisted onto the `pod:TemplatePod` class via an OWL restriction, since nothing in this project's validation pipeline runs a reasoner to materialize such an entailment. A template's declaring a tool, or not, is the whole of what it says on the matter: there is no separate boolean, since declaring the tool already says it. Imports `pod.ttl` directly — `pod-categories.ttl` is referenced by name only in each `pod:category` value, no `owl:imports` either direction.

- **`other/shacl/*-shacl.ttl`** — the per-template shapes, each paired with the `other/*.ttl` peer ontology whose template label class it targets, and each linked from the tool its `pod-category-templates.ttl` template pod declares, via that tool's `pod:formShape` (not merely co-located by naming convention). Every one of these templates holds its real content in a form tool, alongside a separate bare-given-name `pod:member` stub. See the table in [Persona Templates](#persona-templates) for which file holds which shape, and each ontology's own section for its field-level requirements: [Pets](other-ontologies.md#pets-ontology), [Vehicles](other-ontologies.md#vehicles-ontology), [Identity Documents](other-ontologies.md#identity-documents-ontology), [Medical Appointments](other-ontologies.md#medical-appointments-ontology), [Service Accounts](other-ontologies.md#service-accounts-ontology), [Banking](other-ontologies.md#banking-ontology), [Residences](other-ontologies.md#residences-ontology), [Itineraries](other-ontologies.md#itineraries-ontology).

- **`shacl/contactinfo-shacl.ttl`** — SHACL shapes for ContactInfo graphs (`pod:shape pshapes:ContactInfoShape`) — a standalone file, since ContactInfo is reused across many unrelated categories with no single category concept of its own to attach a template pod to. Validates `p:Person` instances:
  - GivenName required (exactly 1); every other name component, OrganizationName, OrganizationUnit and JobTitle optional, at most one each; contact channels (emails, phones), addresses and the rest optional and repeatable.

- **`shacl/persona-shacl.ttl`** — SHACL constraint rules for all `p:Person` individuals across all graphs. Validates properties including:
  - *All `p:Person` instances*: SSN format (`NNN-NN-NNNN`), email format, phone (E.164), address cardinality, payment cards, wallet, social network, bank account (the `:DebitCardShape`/`:CheckingAccountShape` themselves live in `other/shacl/banking-shacl.ttl` — see [Banking Ontology](other-ontologies.md#banking-ontology))
  - *US Postal Address*: required street, city, state (USPS 2-letter), ZIP; optional country
  - *`p:Person`*: scalp hair (0..1); the kinship properties `has mother` (0..1), `is mother of`, `has daughter` and `is daughter of` must each point to a `p:Person`
  - `:HealthWellnessShape` — the `pod:formShape` of the tool `podcat:HealthWellness` declares — targets `p:Person` directly. Formalizes a person's physical-characteristics graph: height (a CCO Height quality plus its Ratio Measurement ICE, linked to the quality by `cco:ont00001983` "is a ratio measurement of" — not a `bearer of` value — with the decimal value and unit on a separate Information Bearing Entity that is carrier of it), eye color, and scalp hair/hair color (self-contained, duplicating `:ScalpHairShape`/`:HairColorShape`'s own constraints inline rather than deferring to them) — every property optional
  - *Social Network*: sub-groups (via `has part`) must be Social Networks; members (via `has member part`) must be `p:Person` instances
  - `:PrimaryCarePhysicianShape` — one of the two `pod:formShape` values on the tool `podcat:PrimaryCarePhysician` declares, alongside `pshapes:ContactInfoShape` — targets `p:Person` directly, since a physician has no reified document individual of their own. One optional property: `p:specialty` (e.g. "Cardiology"). Since both shapes target `p:Person`, a physician's own tool graph is validated as a contact-info profile in addition to their specialty
  - *`p:Wallet`*: items declaring themselves `located in` this wallet must be `p:PhysicalCard` instances
  - *`p:PhysicalCard`*: each record it is carrier of must be an IRI; `located in` target, if present, must be an IRI (max 1) — a wallet, or any other place the card is kept

### Persona Ontology Validation

`shacl/persona-shacl.ttl` runs against one pod's data at a time, in the pod pass. Every per-template shape — all of `other/shacl/*-shacl.ttl`, plus ContactInfo's own standalone `shacl/contactinfo-shacl.ttl` — instead runs against individual graphs (the template pass), selected purely by each graph's own `pod:shape` value — see [Pod Ontology Validation](#pod-ontology-validation) above and [Validation](example.md#validation) for the mechanism and commands.

## Directory Profile Ontology

The Directory Profile ontology (`persona-ext/directory-profile.ttl`) is the first **persona extension** — the sibling family to `other/`, for terms whose subject is the `p:Person` themselves but which are too narrow to earn a place in `persona.ttl`.

The two families are told apart by one test, the **subject** of the properties in the file. An `other/` file's properties describe a record, document, or possession — an *independent* continuant with an existence of its own (`pets:hasSpecies` on a `pets:Pet`, `education:school` on an `education:EducationRecord`). A `persona-ext/` file's properties take the `p:Person` as their subject, in either of two ways: with domain `p:Person` directly, or with domain a *specifically dependent* continuant inhering in them — a BFO role or quality that could not exist without that person, and that the person reaches by `BFO_0000196` (bearer of). `other/` never takes a `p:Person` property — that is what this folder exists to prevent.

What keeps these particular terms out of `persona.ttl` is breadth rather than subject: `persona.ttl` carries what any application recording a person needs, and — per `p:ContactInfo`'s own comment — what is "reused across every category's member graph". These are fields that membership directories and the like ask for.

No individual organization's requirements appear in this file. Which of these fields a given organization requires and caps is a SHACL matter, carried by that organization's own shape — see [Category Extensions](#category-extensions). A fixed value list follows whoever owns it: an organization's own arbitrary list belongs in that organization's shape, whereas a published national standard is nobody's to vary and is frozen once in this ontology's own shape instead. Any club, alumni association, or professional directory can reuse the whole file.

Throughout this section, `dp:` is the doc alias; the file's own real Turtle prefix is the verbose `directoryprofile:` (`http://mee.foundation/ontologies/directory-profile#`), the same verbose-internal/short-alias split as `v:` and `idoc:`.

### Directory-Profile-Related Classes and Properties

**Classes:**

- `dp:DirectoryProfile` — label for a graph whose purpose is to carry a person's entry in a membership directory. Never asserted via `rdf:type` anywhere — a label only, exactly like `p:ContactInfo`, and for the same reason: the individual a directory profile describes is already a `p:Person`. An organization's member shape therefore targets `p:Person`, not this class.

**Properties** (all with domain `p:Person`, bar `dp:jobFunction`):

*Membership*

- `dp:memberSince` — the date the person joined, an `xsd:date`. Which organization is settled by the pod the graph sits in, not by the property.
- `dp:sponsoredBy` — the member who sponsored or nominated them, where the organization admits members that way, as a [`mention:PersonMention`](other-ontologies.md#mentions-ontology): the name given on the form, and the `p:Person` it is only once the user has confirmed the match.

*Professional*

- `dp:industry` — the industry the person works in; repeat for several. Deliberately left unenumerated in the ontology, since every directory has its own list — the permitted values are fixed by the asking organization's shape.
- `dp:industryOther` — the free-text industry given when none of an organization's listed industries fits. Separate from `dp:industry` precisely because that property's values are constrained to a list.
- `dp:jobFunction` — the broad functional area of the person's work. Where `dp:industry` says what the employer does, this says what the person does inside it. Optional, at most one value, and constrained by SHACL to the 23 job families of the 2018 US Standard Occupational Classification, as O*NET publishes them: `Management`, `Business and Financial Operations`, `Computer and Mathematical`, `Architecture and Engineering`, `Life, Physical, and Social Science`, `Community and Social Service`, `Legal`, `Educational Instruction and Library`, `Arts, Design, Entertainment, Sports, and Media`, `Healthcare Practitioners and Technical`, `Healthcare Support`, `Protective Service`, `Food Preparation and Serving Related`, `Building and Grounds Cleaning and Maintenance`, `Personal Care and Service`, `Sales and Related`, `Office and Administrative Support`, `Farming, Fishing, and Forestry`, `Construction and Extraction`, `Installation, Maintenance, and Repair`, `Production`, `Transportation and Material Moving`, `Military Specific`. Unlike `dp:industry`, whose list each directory sets for itself, this one is a published national standard and so is frozen once in this ontology's own shape rather than in each asking organization's. There is no companion `Other` property either: the 23 families partition the entire civilian and military labor force, so a value outside them means the person was mis-classified, not that the list is short.
- `dp:assistant`, `dp:assistantEmail` — the person's work assistant, where a directory routes contact through one: the assistant as a `mention:PersonMention`, and their email on the member beside it. `dp:assistantEmail` is a bare string rather than a CCO `EmailAddress` designator: it designates the assistant, not the member.
- `dp:previousPositions` — previous work and life positions, including military service, with years.
- `dp:directorships` — board directorships, past and present.
- `dp:nonProfitPositions` — positions held with non-profit organizations.
- `dp:recognitions` — awards, honors, and recognitions.

*Family*

- `dp:spousePartner` — the spouse or partner, as a `mention:PersonMention`: the name the directory prints, and the `p:Person` it is only once the user has confirmed the match. The link says who is named, not how the two are related: where a real modeled relationship is wanted, that belongs in a pod of its own tagged `podcat:ImmediateFamily`.
- `dp:spousePartnerBirthDate` — their birth date, an `xsd:date`, on the member beside the mention. Both are single-valued, so the two stay paired.
- `dp:family` — children and other family, with years of birth.

*Background and personal*

- `dp:hometown` — the city, state, and country where the person grew up. Free text, not a CCO `PostalAddress`: a place a person names, not an address anything is delivered to.
- `dp:dietaryRestrictions` — restrictions the organization needs when catering events.
- `dp:personalGoals` — what the person is working toward, in their own words.
- `dp:lifeExperiences` — the biographical answer a directory prints alongside the factual fields. Distinct from `p:PersonalInfo`, which carries hobbies, interests, and expertise as structured kind/value pairs — a directory's Interests/Hobbies question reuses that class rather than adding a property here.

The free-text properties above are free text on purpose: **one text box on a form is one string property**. A directory asks "Recognitions" as a single written answer, so it is stored as one rather than acquiring a structure the question never had.

#### The Occupation Role behind `dp:jobFunction`

`dp:jobFunction` is the one property here that does not hang off the `p:Person`. Its domain is CCO's Occupation Role (`cco:ont00000984`) — a role that inheres in an agent in virtue of the responsibilities they are expected to fulfill within some act of employment — and the person reaches it by `BFO_0000196` (bearer of), the same relation `persona.ttl` already uses to reach a person's physical qualities:

```turtle
:Self <http://purl.obolibrary.org/obo/BFO_0000196> [  # bearer of → Occupation Role
    rdf:type cco:ont00000984 ;
    directoryprofile:jobFunction "Computer and Mathematical"
] .
```

The indirection earns its keep twice over. A job function classifies an *employment*, not a person, so putting it on the role is what CCO's own vocabulary already says; and it leaves room for a second employment without either answer contradicting the other. It also keeps `dp:jobFunction` distinct from `p:JobTitle`, which names the post ("Software Engineer") rather than classifying it — the two are independent, and a person may carry either, both, or neither.

A pair of constraints on `dpshapes:DirectoryProfileShape` enforces this. The first reaches the value along the sequence path `BFO_0000196` / `dp:jobFunction` from the person and holds it to the list; the second sets `sh:maxCount 0` on `dp:jobFunction` at the person, so a job function hung straight off a `p:Person` is refused rather than quietly ignored. The list is enforced on the sequence path rather than through a `sh:qualifiedValueShape` on `BFO_0000196`, because a qualified shape only *counts* conforming values — a job function outside the list would stop counting instead of failing, the same trap that leaves a category extension's middle-initial convention unenforced.

### Directory Profile Ontology Files

- **`persona-ext/directory-profile.ttl`** — Defines the class and properties above. Carries no `owl:imports`; `p:Person` is referenced by name.
- **`persona-ext/shacl/directory-profile-shacl.ttl`** — `:DirectoryProfileShape`, targeting `p:Person`. Datatypes and a single-value cap on every field a directory asks as one question; nothing required, and `dp:industry` left uncapped and unenumerated on purpose. `dp:jobFunction` is the one enumerated property, its 23 values being a national standard rather than any organization's list; it is constrained on a path from the same target, together with an `sh:maxCount 0` refusing it on the person directly.

### Directory Profile Ontology Validation

`persona-ext/shacl/directory-profile-shacl.ttl` runs against individual graphs (the template pass). Because `:DirectoryProfileShape` targets `p:Person`, it is subject to the same substantive-person retargeting as `pshapes:ContactInfoShape`. See [Validation](example.md#validation).

## Organization Ontology

The Organization ontology models organizations — companies, government agencies, nonprofits, and other institutions — that participate in the Personal Data Network. An `o:Organization` is not itself member-capable: it participates in a pod through the `s:ServiceProvider` it provides (see [Service Ontology](#service-ontology)), and otherwise reaches a pod only as a `pod:claimant` or a `pod:formTopic`.

<p align="center"><img src="images/organization-ontology/organization.png" alt="Organization model"></p>

**Classes:**

- `o:Organization` — an organization (company, government agency, corporation, nonprofit, etc.) on the Personal Data Network.

**Properties:**

- **`o:hasWebsite`** — optional. The organization's own public website URL. An `owl:DatatypeProperty`, domain `o:Organization`, range `xsd:anyURI`.
- **`o:numMembers`** — optional. The number of members the organization currently has — a plain count asserted by whoever claims the graph, not derived from any modeled membership relation. An `owl:DatatypeProperty`, domain `o:Organization`, range `xsd:integer`.

### Organization Ontology File

- **`organization.ttl`** — The Organization ontology.

### Organization Ontology Validation

`shacl/organization-shacl.ttl`'s `:OrganizationShape` targets `o:Organization` instances and constrains both of the class's properties, each optional and at most one value: `o:hasWebsite` must be an `xsd:anyURI`, and `o:numMembers` a non-negative `xsd:integer`. Both are optional because an organization is often named only as a `pod:claimant` or a `pod:formTopic`, with no profile of its own — an organization is never a `pod:member` subject, since it participates in a pod through the `s:ServiceProvider` it provides (see [Service Ontology](#service-ontology)). `:OrganizationShape` doubles as a per-graph template shape (`pod:shape oshapes:OrganizationShape`) for a graph that does carry such a profile — the same dual role `pshapes:SSNShape` and `pshapes:HealthWellnessShape` already play from within `shacl/persona-shacl.ttl`. An organization that runs no PDN node of its own cannot claim its profile, so a member may enter it instead, as their own claim. For a worked organizational profile claimed by the organization, see [example.md](example.md#boston-hub-society), and for one entered by a member, [example.md](example.md#chestnut-hill-village-association).

## Service Ontology

A **service** is a software module that connects some local or remote system to a pod, and in doing so becomes a genuine non-human member of it — the second kind of first-class, member-capable participant, peer to a person. A pod's members are only ever `p:Person` or `s:Service` individuals. An `o:Organization` is **not** member-capable: an organization participates in a pod through the `s:ServiceProvider` it provides, and otherwise reaches a pod only as a `pod:formTopic` or a `pod:claimant`.

<p align="center"><img src="images/service-ontology/service.png" alt="Service model"></p>

An `s:Service` is never a [`pod:creator`](#pod-ontology), and can never be promoted to `pod:owner` either — a pod is always created by, and only ever owned by, a `p:Person` — but it is a genuine `pod:member` participant, and the [`pod:claimant`](#graphs) of the graphs it contributes, including a tool's own graph about whatever the pod's relationship concerns — unless an organization stands behind it, as with an `s:ServiceProvider`, in which case that `o:Organization` is the claimant instead. Whatever it does outside the pod, every `s:Service` reaches the pod itself through one surface — the **[Pod Interface](app-behavior.md#pod-interface)**, the same read/write surface a human member's own UI uses, which is why an invited service needs no special-case permission logic.

Services fall into three branches, according to whom the service acts for: an **agent service** (`s:AgentService`) acts on behalf of exactly one `p:Person` member of the pod, named by its required `s:actsFor` value — a backup service (`s:ArcaBackup`) is one; a **service provider** (`s:ServiceProvider`) acts on behalf of the `o:Organization` that provides it, named by `s:providedBy`; and a **website service** (`s:WebsiteService`) acts for none of these: it stands for a website a credential is issued by or presented to, known by its domain.

A user's personal agent is not a service at all. The **Assistant** (`s:Assistant`) acts for exactly one user (`s:actsFor`), under rules that user sets, and is never a pod member: whatever it writes into a pod it writes as that user, who is the content's `pod:claimant`. It produces its replies with a **language model** (`s:LLMService`, via `s:usesLLM`), which a company or an individual may host (`s:hostedBy`). Neither is an `s:Service`, since every `s:Service` is member-capable and neither ever becomes a member. See [assistant.md](assistant.md) for how the app runs it.

**Classes:**

- `s:Service` — the member-capable class for every pod participant that is not a person. Every service the app offers is one of the classes below. No class here is declared disjoint from any other, so one real service can be more than one kind at once.
- `s:AgentService` — a service that acts on behalf of exactly one `p:Person` member of the pod, named by its required `s:actsFor` value. That mandate is what defines the class, not what the service does with it. Directly instantiable: an agent service with no vendor class of its own is typed `s:AgentService` and nothing more.
- `s:ArcaBackup` — the pod backup service Arca provides, joining a pod as a real member; a leaf under `s:AgentService`. It carries both `s:actsFor` (the member who invited it, whose copy of the pod it preserves) and `s:providedBy` (Arca, genuinely a party to the arrangement). A backup service is modeled as a member rather than as an external service the app merely talks to because membership is what scopes it: a pod is backed up exactly when the service is one of its members, so whether a pod is backed up is a fact the pod carries in its own member list.
- `s:Assistant` — a user's own AI agent, acting for that one user alone (`s:actsFor`) under the rules the user sets. It is never a pod member: what it writes into a pod it writes as the user (see [assistant.md](assistant.md) for how it behaves). Not an `s:Service`.
- `s:LLMService` — the language model a user's Assistant uses. Directly instantiable, so a self-hosted model needs no vendor class. Not an `s:Service`.
- `s:ChatGPT` — OpenAI's model, a leaf under `s:LLMService`. Carries no `s:providedBy`, since the class already names the vendor.
- `s:ServiceProvider` — the service an `o:Organization` provides to a person, standing in for that organization inside a shared pod. It is the `pod:member` subject, but not the `pod:claimant`, of the content the organization contributes — those claims are attributed to the providing `o:Organization` itself.
- `s:WebsiteService` — a website that issues a credential to the person (e.g. a W3C verifiable credential or a KERI ACDC), or asks for one, standing in for that site as a member of the pod the credential is kept in. Its required `s:siteDomain` is the key on which the `pod:Browser` connector's credential flows match a site to its pod. A site takes part in its pod in one of two ways. Most do not take part at all: the app mints the website service itself, the site never receives the pod or writes to it, and so it claims nothing — its `pod:member` entry is claimed by the person whose app minted it, and it carries neither `s:actsFor` nor `s:providedBy`, since a domain alone does not say which organization runs the site. A site that supports the Pod Interface natively joins the pod and writes to it itself: its website service is also typed `s:ServiceProvider`, carrying `s:providedBy` the organization behind the site, which claims the member entry as it would for any `s:ServiceProvider`.

The hierarchy branches on **whom the service acts for**: an `s:AgentService` acts for one member (`s:actsFor`), an `s:ServiceProvider` acts for the organization that provides it (`s:providedBy`), and an `s:WebsiteService` is known by its site's domain (`s:siteDomain`), with nobody it is known to act for unless it is also an `s:ServiceProvider`. That is the whole of the difference between the three branches.

**Properties:**

- **`s:actsFor`** — required, exactly one value. Identifies the one `p:Person` an agent service or a user's Assistant is a delegate for — a backup service a member invites into a pod carries `s:actsFor` naming that member, and the Assistant names its user. An `owl:ObjectProperty`, domain `s:AgentService` or `s:Assistant`, range `p:Person`. The one-principal rule is also why a `pod:moduleTag` written by an agent service never propagates on a share: the tag means something only in the instance of the member the service acts for. The range is `p:Person` alone, not the wider member union: an agent's principal is always a human, mirroring `pod:creator`'s and `pod:owner`'s own person-only ranges.
- **`s:providedBy`** — identifies the `o:Organization` that provides this service. An `owl:ObjectProperty`, domain `s:Service`, range `o:Organization`. At most one value on an `s:Service` generally (0..1 — a service with no organization behind it simply omits it), and required, exactly one value on `s:ServiceProvider` and `s:ArcaBackup`. This is the only route by which an organization reaches a pod's member list at all, and it is what identifies the party a provider service's claims are attributed to.
- **`s:usesLLM`** — required, exactly one value. The `s:LLMService` that produces the Assistant's replies and contributions. Domain `s:Assistant`.
- **`s:hostedBy`** — optional, at most one value. The `p:Person` or `o:Organization` that runs a language model — a company offering hosting, or an individual hosting it themselves, the agent's own user included. Domain `s:LLMService`.
- **`s:siteDomain`** — required, exactly one value. The DNS domain of the website an `s:WebsiteService` stands for, lowercase and in ordinary order (`example.com`, not the reverse-DNS form `pod:tagNamespace` uses). It is the key both credential flows match on: the app files a site's credentials in the pod that has a member with that site's `s:siteDomain`, and mints a new pod only when none has one. An `owl:DatatypeProperty`, domain `s:WebsiteService`, range `xsd:string`. Named `siteDomain` rather than `domain` so it cannot be misread as `rdfs:domain`.

**CCO grounding.** `s:Service rdfs:subClassOf cco:ont00001017` — CCO's own Agent class, "A Material Entity that bears an Agent Capability", itself a BFO Material Entity (`BFO_0000040`). This is what grounds a service as a thing that genuinely acts, which is what a pod member has to be, and it parallels `o:Organization`'s own `cco:ont00001180` (Organization) parent — so every pod participant, human or service, is a CCO Agent.

**PROV-O alignment.** `s:Service`/`s:actsFor` are also aligned with the [W3C PROV Ontology](https://www.w3.org/TR/prov-o/) (PROV-O), the standard vocabulary for describing provenance and delegation, rather than inventing an equivalent from scratch: `s:Service rdfs:subClassOf prov:Agent`, `s:AgentService`, `s:Assistant` and `s:LLMService` each `rdfs:subClassOf prov:SoftwareAgent` (`s:Assistant` and `s:LLMService` also `rdfs:subClassOf cco:ont00001017` directly, having no `s:Service` parent), and `s:actsFor rdfs:subPropertyOf prov:actedOnBehalfOf` — all narrower `rdfs:subClassOf`/`rdfs:subPropertyOf` relations, not `owl:equivalentClass`/`owl:equivalentProperty`, since `s:Service`'s membership ("invited to collaborate inside a shared pod") is narrower than any `prov:Agent`, and `s:actsFor`'s domain/range are narrower than PROV-O's own `prov:Agent`-to-`prov:Agent` relation. `s:ServiceProvider` stays at its parent's `prov:Agent` alignment rather than narrowing to `prov:SoftwareAgent`, since what an organization provides need not be running software at all. This is the same external-vocabulary-reuse pattern already used for DrOn/NCBITaxon/VBO ([Pets Ontology](other-ontologies.md#pets-ontology)) and Wikidata ([Vehicles Ontology](other-ontologies.md#vehicles-ontology)): a hand-curated subset — `project_files/prov-upper.ttl` — vendors just `prov:Agent`, `prov:SoftwareAgent`, `prov:Person`, `prov:Organization`, and `prov:actedOnBehalfOf`, each cited under its real upstream IRI.

See example.md's [Planning a Trip with an Agent](example.md#planning-a-trip-with-an-agent) for a worked example of a member working with their Assistant in a shared pod, and [Backing Up Pods](example.md#backing-up-pods) for a backup service joining a pod as a real member.

### Service Ontology Files

- **`service.ttl`** — The Service ontology, defining `s:Service`, its three branches (`s:AgentService` with its `s:ArcaBackup` leaf, `s:ServiceProvider`, and `s:WebsiteService`), the non-member `s:Assistant` and the `s:LLMService` it uses (with its `s:ChatGPT` leaf), and `s:actsFor`/`s:usesLLM`/`s:hostedBy`/`s:providedBy`/`s:siteDomain`. Referenced by name from `pod.ttl` (`pod:member`'s and `pod:owner`'s comments, and `pod:claimant`'s range) with no `owl:imports` either direction — the same convention `pod.ttl` already uses for `p:Person`/`o:Organization` (`persona.ttl`/`organization.ttl`). It carries two imports of its own: CCO's `AgentOntology`, for the `cco:ont00001017` parent described above (the same by-import pattern `organization.ttl` uses for `cco:ont00001180`), and `project_files/prov-upper.ttl` (via `http://mee.foundation/ontologies/prov-upper-subset`) for the PROV-O alignment.
- **`project_files/prov-upper.ttl`** — A hand-curated subset of the [W3C PROV Ontology](https://www.w3.org/TR/prov-o/) (PROV-O) — `prov:Agent`, `prov:SoftwareAgent`, `prov:Person`, `prov:Organization`, and `prov:actedOnBehalfOf`, cited by their real upstream IRIs with definitions adapted from the PROV-O Recommendation, not a full mirror (PROV-O also defines `prov:Entity`/`prov:Activity` and the relations connecting them, e.g. `prov:wasGeneratedBy`/`prov:used`, none of which is referenced anywhere in this project yet). Published under the W3C Document License. `owl:import`ed by `service.ttl`.

### Service Ontology Validation

`shacl/service-shacl.ttl` targets each class in turn. `:ServiceShape` (target `s:Service`) constrains `s:providedBy` and `s:actsFor` to at most one value each, an `o:Organization` and a `p:Person` respectively. `:AgentServiceShape` (target `s:AgentService`) raises `s:actsFor` to exactly one value, inherited by its leaf; `:AssistantShape` (target `s:Assistant`) requires exactly one each of `s:actsFor` (a `p:Person`) and `s:usesLLM`; `:LLMServiceShape` allows at most one `s:hostedBy`, a `p:Person` or an `o:Organization`; `:ServiceProviderShape` and `:ArcaBackupShape` each raise `s:providedBy` to exactly one value. `:WebsiteServiceShape` (target `s:WebsiteService`) requires exactly one `s:siteDomain`, a lowercase domain of two or more labels. `s:ChatGPT` gets no shape of its own, since it adds no constraint beyond `:LLMServiceShape`. No shape forbids `s:actsFor` on `s:ServiceProvider` — since no class is disjoint from any other, that would be unsatisfiable against `:AgentServiceShape`'s own minimum for any service typed both an agent service and a provider.

## Form Shapes

A **form shape** is an `sh:NodeShape` that the content of a `pod:Form` tool's `pod:FormGraph` conforms to — the value a graph carries as its `pod:shape`, and the value a category's `pod:TemplatePod` declares on its tool as `pod:formShape` (see [Tools](#tools) above). The app presents this same set to the user as **form types**, one entry per shape in its **Add Tool** dialog; what the app does with the user's pick — stamping the shape onto the new graph and rendering its fields — is app behavior, described in app-behavior.md's [Adding a Tool](app-behavior.md#adding-a-tool) and [Form Fields from SHACL Shapes](app-behavior.md#form-fields-from-shacl-shapes). The two words name one thing from two sides: *form shape* is what it is, *form type* is what the user picks.

Each shape is defined in the `*-shacl.ttl` file paired with the ontology that declares the class it targets; the second column links to that file, and the same file is described in that ontology's own *Validation* section above and listed in [core-files.md](core-files.md). The repo declares many more `sh:NodeShape`s than appear here; three kinds are deliberately not form shapes:

- **Component shapes**, which validate a node nested inside a form rather than the form itself — `petshapes:BodyWeightShape`, `petshapes:MedicationShape`, `vehicleshapes:OdometerReadingShape`, and the name-, address- and physical-trait-component shapes in `shacl/persona-shacl.ttl`. A parent shape reaches them; the user never picks one.
- **Structural shapes**, which validate the pod, tool and graph skeleton or a service rather than any form's content — all of `shacl/pod-shacl.ttl` (see [Pod Ontology Validation](#pod-ontology-validation) above) and all of `shacl/service-shacl.ttl`.
- **A shape named only as a template's `pod:memberShape`**, which governs that category's member graphs rather than a form — today `bhsshapes:MemberShape` alone. The converse is not an exclusion: `pshapes:ContactInfoShape` is both every core template's `pod:memberShape` *and* a form shape, so it is listed.

Membership is not an editorial judgment. It is exactly `helpers/validate.py`'s own shape registry — the registry that resolves a graph's `pod:shape` value — minus the member-shape-only entries, which is what generates the table below.

The last column names the categories whose template declares that shape up front, so a pod of that category is created carrying the form already (see [Lazy Instantiation](app-behavior.md#lazy-instantiation) in app-behavior.md). A dash means no template declares it — the shape is reachable only by adding the tool by hand, which is exactly what the dialog is for. Either way the full list is offered regardless of the pod's own category.

<!-- BEGIN GENERATED: form-types (helpers/form-types.py) -->
| Form type | `pod:shape` value — file | What the form records | Declared by |
|---|---|---|---|
| **Contact Info** | `pshapes:ContactInfoShape` — [`shacl/contactinfo-shacl.ttl`](shacl/contactinfo-shacl.ttl) | A person's names, organization name and unit, job title, emails and phones, postal addresses, online services, anniversaries, personal info and photo. Given name required, at most one of each name and organization component. The dialog's default, and the same shape every core template names as its `pod:memberShape` | `podcat:PrimaryCarePhysician` |
| **Health & Wellness** | `pshapes:HealthWellnessShape` — [`shacl/persona-shacl.ttl`](shacl/persona-shacl.ttl) | A person's physical characteristics — height, eye color, hair color; all optional | `podcat:HealthWellness` |
| **Primary Care Physician** | `pshapes:PrimaryCarePhysicianShape` — [`shacl/persona-shacl.ttl`](shacl/persona-shacl.ttl) | A physician's medical specialty; optional, and paired with Contact Info on the same form | `podcat:PrimaryCarePhysician` |
| **Directory Profile** | `dpshapes:DirectoryProfileShape` — [`persona-ext/shacl/directory-profile-shacl.ttl`](persona-ext/shacl/directory-profile-shacl.ttl) | What a membership directory asks of a member — member since, sponsor, industry, job function, previous positions, directorships, non-profit positions, recognitions, spouse or partner, family, hometown, dietary restrictions, personal goals, life experiences; nothing required | — |
| **Education Record** | `educationshapes:EducationRecordShape` — [`other/shacl/education-shacl.ttl`](other/shacl/education-shacl.ttl) | One stage of a person's schooling — school name (required), education level, school city and state, year graduated, degree | — |
| **Social Security Number** | `pshapes:SSNShape` — [`shacl/persona-shacl.ttl`](shacl/persona-shacl.ttl) | A US Social Security Number, in `NNN-NN-NNNN` form | `podcat:SSN` |
| **Passport** | `idocshapes:PassportShape` — [`other/shacl/identity-documents-shacl.ttl`](other/shacl/identity-documents-shacl.ttl) | Name, date of birth, passport number and expiration date (all required); additional name, issue date, issuing country, place of birth, gender marker and photo | `podcat:Passport` |
| **Driver's License** | `idocshapes:DriversLicenseShape` — [`other/shacl/identity-documents-shacl.ttl`](other/shacl/identity-documents-shacl.ttl) | Name, date of birth, license number and expiration date (all required); additional name, postal address, issuing jurisdiction and photo | `podcat:DriversLicense` |
| **Birth Certificate** | `idocshapes:BirthCertificateShape` — [`other/shacl/identity-documents-shacl.ttl`](other/shacl/identity-documents-shacl.ttl) | A full name, or a given plus family name; additional name, alternate name, nickname and legal name are optional | `podcat:BirthCertificate` |
| **Marriage Record** | `marriageshapes:MarriageRecordShape` — [`other/shacl/marriages-shacl.ttl`](other/shacl/marriages-shacl.ttl) | The record of a marriage, as a US marriage license and the certificate it becomes — its two spouses, marriage date and issuing state (all required); issuing county, license number and dates, ceremony location, officiant, witnesses, recorded date and certificate number, and for each spouse their names before and after, birth date and place, residence, parents and prior marriages | `podcat:MarriageLicense` |
| **Service Account** | `sashapes:ServiceAccountShape` — [`other/shacl/service-accounts-shacl.ttl`](other/shacl/service-accounts-shacl.ttl) | An online account — username and password (required); service name, service URI and loyalty program ID | `podcat:BankingPayments`, `podcat:Companies`, `podcat:HomeProvider`, `podcat:TravelProvider` |
| **Debit Card** | `bankingshapes:DebitCardShape` — [`other/shacl/banking-shacl.ttl`](other/shacl/banking-shacl.ttl) | Card number and expiration date (required); CVV, and a link to the checking account it draws on | `podcat:BankingPayments` |
| **Checking Account** | `bankingshapes:CheckingAccountShape` — [`other/shacl/banking-shacl.ttl`](other/shacl/banking-shacl.ttl) | Exactly one account number and one routing number | `podcat:BankingPayments` |
| **Residence** | `residenceshapes:ResidenceShape` — [`other/shacl/residences-shacl.ttl`](other/shacl/residences-shacl.ttl) | A place lived in — exactly one address and one temporal interval (an open-ended one meaning current), plus the resident | `podcat:Home` |
| **Vehicle** | `vehicleshapes:VehicleShape` — [`other/shacl/vehicles-shacl.ttl`](other/shacl/vehicles-shacl.ttl) | Vehicle type, make, model and model year (all required); VIN, color, body type, fuel type, drive wheel configuration, odometer reading and engine specification | `podcat:Vehicles` |
| **Pet** | `petshapes:PetShape` — [`other/shacl/pets-shacl.ttl`](other/shacl/pets-shacl.ttl) | A pet's name and species (required); breed, birth date, body weight, sex and spay/neuter status | `podcat:Pet`, `podcat:Pets` |
| **Pet Care & Feeding** | `petshapes:PetsCareAndFeedingShape` — [`other/shacl/pets-shacl.ttl`](other/shacl/pets-shacl.ttl) | The same fields as Pet, every one optional, so day-to-day care instructions may identify the pet by any subset of them or none | `podcat:PetsCareAndFeeding` |
| **Pet Medications** | `petshapes:PetMedicationRecordShape` — [`other/shacl/pets-shacl.ttl`](other/shacl/pets-shacl.ttl) | At least one medication, each with its active ingredients, dosage amount and administration schedule | `podcat:PetsMedical` |
| **Medical Appointment** | `mashapes:MedicalAppointmentRecordShape` — [`other/shacl/medical-appointments-shacl.ttl`](other/shacl/medical-appointments-shacl.ttl) | Patient, insurance provider and policy number (required); primary care physician, insurance group number, preferred pharmacy and medical history notes | `podcat:MedicalAppointment` |
| **Trip Itinerary** | `itineraryshapes:ItineraryShape` — [`other/shacl/itineraries-shacl.ttl`](other/shacl/itineraries-shacl.ttl) | A trip's plan as free text — at least a human-readable label or description, the itinerary being drafted and revised in prose rather than in fixed fields | `podcat:Trips` |
| **Organization** | `oshapes:OrganizationShape` — [`shacl/organization-shacl.ttl`](shacl/organization-shacl.ttl) | An organization's own profile — website and member or employee count, alongside its name and self-description | `bhscat:BostonHubSociety`, `podcat:Groups`, `podcat:Organization` |
<!-- END GENERATED: form-types -->

An installed [category extension](#category-extensions) can reach this list from either side. Its template may declare a shape already here — `bhscat:BostonHubSociety` declares `oshapes:OrganizationShape`, which is why that row's last column names a concept outside `podcat:PodCategoryScheme` — or it may publish a shape of its own, which then joins the dialog alongside these. What an extension publishes as its template's `pod:memberShape` is a different matter: `bhsshapes:MemberShape` governs that category's member graphs rather than a form, so it is not a form type and is not offered here.

The table above is generated from the `.ttl` files by `helpers/form-types.py` — the shape CURIEs, their file links and the last column all come from `helpers/validate.py`'s own shape registry and from every `pod:formShape` in `pod-category-templates.ttl` and `pod-category-ext/`, so a new shape or a newly-declaring template shows up as drift rather than being missed. The names and descriptions are written by hand. Run `python3 helpers/form-types.py --check`, or `/sync-form-types`, to reconcile the two.

---

See [**example.md**](example.md) for a worked illustrative example (Alice Walker) showing how these ontologies are used together in practice, plus diagram-generation instructions and the full validation pipeline for the example dataset, [**storage.md**](storage.md) for where Elepod actually keeps this data and what in this repo is development scaffolding, and [**app-behavior.md**](app-behavior.md) for how the app behaves on top of this data.
