# App Behavior

This file continues [README.md](README.md) and [example.md](example.md), which describe the Category, Pod, Graph, Persona, Organization, and Service ontologies and illustrate them with a worked example. This file documents how the app behaves *on top of* that data — pod lifecycle, storage, sharing, permissions, naming/renaming, what actions a user can take on a pod, what happens when a shared pod arrives somewhere new, and so on. The user's personal agent, the Assistant, is documented separately, in [assistant.md](assistant.md).

Nothing in this file changes any `.ttl` file or DataBook triple — every rule here is app-level behavior, not an ontology rule. This file is also written at the **user level** throughout: it describes what a member can do and sees in the app, not how the PDN layer beneath implements it. The two can legitimately differ, and where they do this file follows the user's view — see [Tool & Member Form Permissions](#tool--member-form-permissions) for the case where they diverge most visibly.

## Pod Storage

Pods are stored on the user's device(s) or, for an organization's own `s:ServiceProvider`, on Personal Data Network (PDN) nodes hosted by that organization. **A pod lives in the app's local database**: its entire content is held in that protected, app-managed store, encrypted at rest — see [storage.md](storage.md) for where pod content lives and why. Apart from one exception a member opts into, no pod is ever stored by any cloud provider, or any third party of any kind, including The Mee Foundation: a member who invites a backup service into a pod as a member (see [Inviting Backup Services](#inviting-backup-services) below) has that service's provider keep a copy of the pod, and only of that pod. When a pod is shared, changes to its contents — including its own name, except in a bare two-member pod (see [Naming, Renaming, and Sharing](#naming-renaming-and-sharing) below) — propagate to every member over the PDN; see [Pod Contents](#pod-contents) and [Naming, Renaming, and Sharing](#naming-renaming-and-sharing) below for what stays independent per member instead. Two things a member holds in a pod never propagate at all: their own **meta note** about the pod (see [Pod Contents](#pod-contents) below); their own **tags** and **pod space** — `pod:categoryTag` and `pod:userTag` values they chose, `pod:moduleTag` values their own module wrote (see [Tags](README.md#tags) in README.md), and the `pod:space` they placed the pod in (see [Pod Spaces](#pod-spaces) below), though a sender's category tags accompany an invitation as suggestions (see [Joining a Pod](#joining-a-pod) below). The first is the member's own note to themselves, the second their own way of classifying and finding the pod.

### Pod Contents

A pod is a unit the app manages, identified by its own stable id (see [Deriving and Checking a Pod Id](#deriving-and-checking-a-pod-id) below). A user's pods are a flat set. What gathers pods together is their **tags** — see [Finding Pods by Tag](#finding-pods-by-tag) and [Persistent Views](#persistent-views) below. A member's tags on a pod are per-member state in that member's own store, never shared content, which is what lets two members of a shared pod each classify it however they like without touching what the other sees.

A pod sits in exactly one of the member's own **pod spaces** — the life it belongs to (see [Pod Spaces](#pod-spaces) below) — and carries zero or more `pod:categoryTag` values per member, every one falling under that space's root. Each is a category concept — a `skos:Concept`, always ultimately reachable from `podcat:Person`, `podcat:Organization` or `podcat:Pet` — that the member has tagged the pod with, whether from `podcat:PodCategoryScheme` or from an installed [category extension](README.md#category-extensions)'s scheme (see [Pod Spaces](README.md#pod-spaces) in README.md for how each reaches its root). The member adds and removes category tags freely. A pod's **category type** is derived from the top concept its category tags reach — always one, its space's root: **Person** when they reach `podcat:Person`, **Organization** when they reach `podcat:Organization`, **Pet** when they reach `podcat:Pet`, and **Custom** when the pod carries no category tag at all. Custom is identified precisely, not by judgment call: the pod simply carries no `pod:categoryTag` value.

A pod's own **name** is a separate, purely display-level choice, independent of the above: the name may be copied verbatim from one of its category tags' own `skos:prefLabel` (e.g. a pod named "Things" tagged `podcat:Things`), or the user may give it a different name entirely (e.g. a pod named after a friend, tagged `podcat:FriendsOthers`). The user may also give it no name at all, and the app then assigns `Untitled-N`, the lowest number free among their own pods (see [Naming, Renaming, and Sharing](#naming-renaming-and-sharing) below). Names need not be unique: everything that refers to a pod — a note's link, a search result, a persistent view — resolves it by its stable id, never by its name. The app's own record of the name is authoritative. Except in a bare two-member pod, this name is part of the pod's own shared content: it is kept in sync and identical across every member's copy, exactly like its graphs, the files in them, its attachments, its note (a note's own text, including any links it contains, but not necessarily the resolvability of a link pointing outside the pod — see the note description below), its chat stream when it has a chat (see [Chat Area](#chat-area) below), and everything else the pod carries (see [Introduction to Pods](README.md#introduction-to-pods) in README.md). What stays independent per member is their own **tags** — category, user and module tags alike — and the pod space they place the pod in. A bare two-member pod — one between two people, carrying no form about anyone or anything but themselves — is the one exception: there, the name itself is also independent per member, alongside the tags, rather than shared — see [Naming, Renaming, and Sharing](#naming-renaming-and-sharing) below.

- A pod's **attachments** are the unclaimed files every member of the pod receives, shown in the app's **Attachments area**, and they travel with the pod when it's shared. No party stands behind an attachment: it has no claimant, and it belongs to the pod as a whole. Each is a `pod:attachment` value, described as a `sources:SourceItem` (see [Pod Properties](README.md#pod-properties) in README.md). Attachments are flat, like email attachments.
- A pod's **files** are shown in the app's **Files area**. A file is a claim like any other value in a graph: it sits in a graph and is claimed by that graph's claimant, so a file a member adds is a claim that member makes. Each is a `sources:SourceItem` asserted in a `pod:CGraph`'s own content, and asserting it there is what makes it one of that graph's files; which graph a file sits in is set out in [Files and Attachments](README.md#files-and-attachments) in README.md. A file travels with the graph that holds it, to every member who holds that graph, and so with the pod when it's shared. The Files area lists every file in the pod's graphs, flat.
- A pod's **note** is a tool, `pod:Note`, and the one tool every pod carries, shown in the app's Note area. A pod has exactly one, never more. The app adds it automatically whenever a pod is created, with or without a category tag, and no member, owner or service can remove it (see [Note Permissions](#note-permissions) below). It is a rich-text document with Markdown-like formatting, which every member may edit, at the same time if they like (see [Note Area](#note-area) below). The note is not stored as Markdown. Its working format is the app's own, tuned to the two things Markdown handles badly — links that must resolve by id rather than by text, and concurrent edits from several members that must merge rather than overwrite one another — and any member can export it as a Markdown file. Like every tool, the note projects its content into the pod graph, and the Note area renders from that graph (see [The Pod Graph](README.md#the-pod-graph) in README.md). Besides formatting, a note carries two kinds of link:
  - **Pod links** work the way links do in PKM (Personal Knowledge Management) tools: a note may link to any other pod the user holds, not just to content within its own pod. Once a link's target has actually been instantiated as a pod (see [Wikilink-Triggered Pod Creation](#wikilink-triggered-pod-creation) below for the one case where it hasn't been yet), the link resolves by that target pod's own stable, globally unique id (see [Pod Id](pod-databook.md#id)) — not by matching its display text. The user types one with the wikilink syntax those same tools use, `[[foo]]`, and the Markdown export writes a resolved one in their alias syntax — `[[7f3a9c2e5d41b08f…|foo]]`, id before the pipe, display text after — and an unresolved one with no target yet (see below) as plain `[[foo]]`, no pipe at all. Inside the app neither string is what is stored: the link is an element of the note that carries its display text and, once resolved, the target's id. A link's own display text travels with the pod's note when the pod is shared, but resolution never falls back to text-matching. This matters because pod names are not unique (see [Naming, Renaming, and Sharing](#naming-renaming-and-sharing) below) — a recipient can easily hold an unrelated pod that happens to share a display name with the intended target, and id-based resolution is what keeps a link from ever silently jumping to that wrong pod instead. What id-based resolution can't fix is the linked-to pod itself not traveling with the note: if the target lies outside this pod's own boundary (i.e. it isn't part of this pod's own graphs, files or note) and the recipient doesn't independently have a pod carrying that id — because it was never shared with them — the link simply won't resolve on their side; it fails closed (inert, shown as unresolved) rather than open (silently pointing somewhere else). This is an accepted limitation of cross-pod linking, not a defect.
  - **Block links** point at structured content inside the note's own pod: one of its tools (a form, a calendar, a map, the chat), one of its graphs (a `pod:MemberGraph` or a `pod:FormGraph`), one of its files, or one of its attachments. Clicking one opens that content in its own area of the pod. Because the target sits inside the same pod as the note, it travels with the note when the pod is shared, so a block link resolves for every member, not only for its author. A block link whose target is later removed — a tool deleted, a graph withdrawn, a file or attachment deleted — is shown as unresolved and is never retargeted to some other block. The Markdown export has no equivalent for a block link and writes its display text instead. Every block-link target is resolved by its own IRI — a tool's id, a graph's id, a file's or attachment's `sources:SourceItem` IRI — never by its name or its position, so renaming a tool or reordering the pod's tools never retargets a link (see [Tool Ids](pod-databook.md#tool-ids) in pod-databook.md).

- A pod's **meta note** is each member's own personal note about the pod, shown in the Note area beside the note and badged (🔒) as secret. Every member has one, empty until they write in it. It is written in the same editor and the same working format as the note, carries the same two kinds of link, and projects into the pod graph the same way, but into the member's own copy alone. But it is not shared pod content: it stays in the member's own copy of the pod, syncs across their own devices like the rest of that copy, and never reaches another member, owner included. It is never sent when the pod is shared, either. A meta note is the place for what a member wants to remember about a pod without telling the others: why they joined it, what they still owe someone in it, how they feel about it. Because only its author ever sees it, a link in a meta note fails closed only where the same link would for that member anywhere else.
- A pod's **chat**, when it has one, is a tool too, `pod:Chat` — optional, at most one per pod, added by a member through [Adding a Tool](#adding-a-tool) or gained from a category template by [Lazy Instantiation](#lazy-instantiation). It is shown in the app's Chat area (see [Chat Area](#chat-area) below). Like every tool, it projects its messages into the pod graph, each keeping its own reach.

### Scaffolding: This Repo's Filesystem Tree

The app does not exist yet, so this repository carries its worked example on disk, under `example/pod-spaces/`: one folder per pod space, and in it one folder per pod in that space, `example/pod-spaces/<Space>/<Name>/`, no pod folder nested inside another, each marked as a pod by a reserved `_pod-files` folder directly inside it, holding that pod's structured content as a `.databook.md` file, its note, when it has any content, as a Markdown file named after the folder (a stand-in approximating what the app's Markdown export of the note would write, not the note's own format; an empty note has no file), the holding member's own meta note, when they have written one, as a Markdown file `<Name>.meta.md` beside it, its files inside the reserved folder, each listed by the one graph that claims it, and, when it has attachments, those in an optional `_attachment-files` folder beside it, listed nowhere. **All of that is development scaffolding** — a way to carry, validate and diagram real pod content before there is an app to hold it — and none of it is a commitment about how Elepod stores anything. It is specified in [Development Scaffolding](pod-databook.md#development-scaffolding) in pod-databook.md, which is the file to read wherever this repo's layout and the model above appear to disagree; [storage.md](storage.md) draws the boundary between the two.

<p align="center"><img src="images/folder-mapping.png" alt="This repo's scaffolding: a pod-spaces folder holding one folder per pod space and, in each, one folder per pod, one of them expanded to show its pod DataBook, its note file, its _pod-files folder holding two files, and its _attachment-files folder holding two attachments"></p>

The diagram above shows that layout. `pod-spaces` (`example/pod-spaces/`) is not itself a pod, so its folder is drawn white, and neither is a space folder inside it, such as `Alice Walker (default)`, also drawn white. Inside a space folder sit its pods, side by side and neither nested in the other. The expanded one, Fred Flintstone, holds:

- its pod DataBook, `Fred Flintstone.databook.md`;
- its note file, `Fred Flintstone.md`;
- its `_pod-files` folder, the marker that makes the folder a pod, holding two example files, A and B, each named (by `sources:fileName`) by the source item asserted in the graph that claims it;
- its `_attachment-files` folder, present because the pod has attachments, holding two example attachments, C and D, which every member of the pod receives and no graph names.

A folder that is a pod is drawn with its pod's fill, set by its category type (see [Pod Contents](#pod-contents) above): tan for Person, light blue for Organization, purple for a pod with no category tag. Both pods here are tagged under Person, so both are tan. Every other folder, `_pod-files` and `_attachment-files` included, stays white. A pod folder's name is the pod's name, carried in the DataBook's `title:` field, which mirrors the folder and the `<Name>.databook.md` filename verbatim (integrity.md's YAML-5; see the [Filename Convention](pod-databook.md#filename-convention) in pod-databook.md).

A pod's own folder holds nothing besides its DataBook, its note and meta note files, its reserved `_pod-files` folder, and, when the pod has attachments, its `_attachment-files` folder.

### Deriving and Checking a Pod Id

The creating device derives a new pod's id (see [Pod Id](pod-databook.md#id)) at the moment of creation and writes the pod's founding event. Every member device checks the founding event when it arrives, a newly linked device's first sync included: it recomputes the id, verifies the signature, and drops the event on any mismatch.

## Pod Management

This section is about how the app manages a **pod** specifically — its lifecycle, membership, permissions, naming, and what happens when one is shared.

### Lazy Instantiation

A pod is not created until the user wants one, and a template is applied to it whenever the member adds a category tag naming a concept that is templated — one for which some `pod:TemplatePod` carries a matching `pod:category` value. That happens equally when the pod is created with the tag and when the tag is added to an existing pod, and it happens once per tag: a pod given several templated tags gains what each of their templates declares. The pod gains one live `pod:tool` for each tool the template declares via `pod:declaresTool` that it does not already carry, and the tagging member's own copy gains one live `pod:connector` for each [connector](#connectors) it declares (which templates declare what is listed under [TemplatePod](README.md#templatepod) in README.md). Each live tool is minted a fresh id of its own as it is created — the declaration it was cloned from has none (see [Tool Ids](pod-databook.md#tool-ids) in pod-databook.md).

A tool already present is not added twice. Tools are shared content, so a tool gained this way reaches every member of the pod, even though the category tag that prompted it stays in the tagging member's own copy. A connector is not: it links the tagging member's own device, so it goes on their copy alone, like the tag that prompted it. **Removing a category tag never removes a tool or a connector**: a tool the removed tag's template supplied, and whatever claims its graphs hold, stay exactly as they are, and a newly added tag only adds whatever its template declares that the pod lacks.

If the user instead creates a pod with **no category tag** at all (the Custom case), there is no concept to drive the usual reverse lookup, so this one case falls back to a fixed template instead, `ctpl:UserDefinedTemplatePod`, the one template with no category (see [TemplatePod](README.md#templatepod) in README.md). It declares no tool, so it supplies only the pod's member baseline — a contact-info view of its member(s).

A pod stores no shape of its own (see [SecretPod](README.md#secretpod) in README.md for why). Instead, when a member fills in a `pod:member` graph or a tool's own graph, the app stamps that graph's own `pod:shape` value from the template or templates that supplied it — every `pod:memberShape` of the templates the pod's category tags reach, for a `pod:member` graph, or the `pod:formShape` of the declared tool for a tool's own graph — copying the shape's CURIE directly. From then on each graph's own `pod:shape` is the validation authority for that graph. For example, a `podcat:Passports`-tagged pod's sole tool graph was supplied by `ctpl:PassportsTemplatePod`, whose declared tool carries `pod:formShape idocshapes:PassportShape`, so the graph's own `pod:shape` is stamped `idocshapes:PassportShape`.

Every template in `pod-category-templates.ttl` names `pshapes:ContactInfoShape` as its `pod:memberShape` (see [Persona Templates](README.md#persona-templates) in README.md), so the app stamps every `pod:member` graph of a pod tagged with core categories `pshapes:ContactInfoShape`; a [category extension](README.md#category-extensions)'s template may name a member shape of its own, which the app stamps instead (for a worked case, see example.md's [Boston Hub Society](example.md#boston-hub-society)). Since every category concept has a template, and `ctpl:UserDefinedTemplatePod` covers a pod with no category tag (see [TemplatePod](README.md#templatepod) in README.md), every real `pod:member` graph has a template to take its `pod:shape` from.

### Number of Members

A pod can have just one member (the user) or several. We don't yet know how many members a pod can support, but the number is almost surely well under 100. An invited agent service (`s:AgentService`, such as a [backup service](#inviting-backup-services)) is a real member too, and counts toward this same tally — inviting one raises a single-member pod to a two-member pod, exactly as inviting a human would.

### Permissions

Pod-level capabilities are governed by two independent axes: **ownership** (`pod:owner`, pod.ttl — owner vs. regular member) and **identity type** (human or service). A pod's creator (`pod:creator`) is always its initial, and until any promotion its sole, owner; any current owner may promote any other current regular member of `p:Person` identity — never an `s:Service`, which can never hold the owner role — to owner, at which point that member's capabilities change as shown below. Any current owner may likewise demote another owner back to regular-member status, so ownership is not permanent once granted — the one limit being that a pod always retains at least one owner, so the last remaining owner cannot be demoted. A single-member pod has only its creator, who is trivially its sole owner — the owner/regular-member distinction only becomes observable once a pod gains a second member. There is no separate guest tier — every member, of any identity type, has exactly the same access as any other member of the same ownership status.

Capabilities are grouped by the surface they govern, one table each: the **pod container** itself, its **attachments**, its **files**, its **note**, each member's **meta note**, and its **tools & member forms** (graph claims). A capability appears in exactly one table.

Each table has three permission columns. A pod's members are only ever people or services; the first two columns split the people by ownership:

- **Owner** — a person currently holding the owner role. The pod creator immediately becomes the pod's first, and initially sole, owner.
- **Member** — a person who is not currently an owner.
- **Service** — a service, always a non-owner.

Every cell in every table carries a decided value, except where an Open Issue is noted. A cell reading `n/a` marks a capability that genuinely cannot apply to that role, rather than one left open — an `s:Service` can invite no one, so it can never have a self-invited member to remove.

#### Pod Container Permissions

| Capability | Owner | Member | Service | Open Issue |
|---|---|---|---|---|
| Create pod | yes | yes | no |  |
| Invite member to a pod | yes | yes | no |  |
| Uninvite self-invited member | yes | yes | n/a |  |
| Remove member from pod | yes | no | no |  |
| Remove owner-member from pod | yes | no | no |  |
| Leave pod | yes | yes | yes | #2 |
| Rename pod for all members | yes | yes / no  | no |  #1 |
| Delete pod locally | yes | yes | yes | #2 |
| Delete pod for all members | yes | no | no |  |
| Promote member to owner | yes | no | no |  |
| Demote owner to member | yes | no | no |  |
| Out-of-pod communications | yes | yes | no |  |

**Open Issues**

1. **Rename** — may any member rename a pod for everyone, or only an owner? This document's [Naming, Renaming, and Sharing](#naming-renaming-and-sharing) section argues at length for any member, against the Microsoft Teams/Discord/GitHub precedent; Vladimir and Sergey restrict it to owners.
2. **Leave vs. delete locally** — does *Leave pod* subsume *Delete pod locally*, or are they distinct? Leaving withdraws one's membership, which propagates; deleting locally removes the pod from one's own set of pods only. They are kept as separate rows pending an answer.

**Capabilities**

- **Create pod** — create a new pod among one's own pods, named or not (an unnamed pod is given `Untitled-N` — see [Naming, Renaming, and Sharing](#naming-renaming-and-sharing) below). Only a human can (see `pod:creator` in [SharedPod](README.md#sharedpod) in README.md): no service — provider, website, or backup — can originate a pod, and none can invite anyone into one either. An organization's relationship with a person therefore only ever exists because the person created the pod and invited that organization's `s:ServiceProvider` into it; the organization cannot open the conversation.
- **Invite member to a pod** — invite a person, or a service (a backup service or an organization's own service), to a pod of which one is already a member.
- **Uninvite self-invited member** — remove a pod member whom this member originally invited.
- **Remove member from pod** — remove any regular (non-owner) member.
- **Remove owner-member from pod** — remove a member who currently holds the owner role, as distinct from removing a regular member.
- **Leave pod** — withdraw one's own membership, dropping oneself from `pod:member` (and from `pod:owner`, if held). Its relationship to *Delete pod locally* is unsettled.
- **Rename pod for all members** — change the pod's shared name so the change propagates to every member's copy. See [Naming, Renaming, and Sharing](#naming-renaming-and-sharing) below for the full rule, including the bare two-member-pod exception where the name is independent per member rather than shared.
- **Delete pod locally** — remove the pod from this member's own pods only, not from any other member's copy.
- **Delete pod for all members** — remove the pod from every member's copy. Only an owner can do this.
- **Promote member to owner** — add a current regular member (a `p:Person`, never an `s:Service`) to `pod:owner`.
- **Demote owner to member** — remove a current owner from `pod:owner`, returning them to regular-member status. Restricted to owners, and never applicable to the pod's last remaining owner, since a pod always keeps at least one owner.
- **Out-of-pod communications** — communicate with another pod member outside the pod, by email or SMS, using contact information about that member that they have put in the pod.

#### Attachment Permissions

An attachment is an unclaimed file every member of the pod receives, shown in the app's Attachments area (see [Pod Contents](#pod-contents) above). An attachment is **immutable**: once added, its content is never updated in place by any role, so a correction means deleting it and adding the corrected file. Vladimir and Sergey call this an *immutable document*, a PDF being their example.

| Capability | Owner | Member | Service | 
|---|---|---|---|
| Read own attachment | yes | yes | yes | 
| Read another member's attachment | yes | yes | yes | 
| Add own attachment | yes | yes | yes | 
| Add an attachment as if added by another member | no | no | no | 
| Update own attachment | no | no | no | 
| Update another member's attachment | no | no | no | 
| Delete own attachment | yes | yes | yes | 
| Delete another member's attachment | yes | no | no | 

- **Read own attachment** / **Read another member's attachment** — retrieve an attachment's content, one's own or one added by a different member.
- **Add own attachment** — put a new file into the pod's flat attachment set, added as oneself. No claimant is recorded; the pod's members receive it as pod content.
- **Add an attachment as if added by another member** — attribute a newly-added attachment to a member other than oneself. No role may do this.
- **Update own attachment** / **Update another member's attachment** — modify an existing attachment's content in place. No role may do either: an attachment is immutable, so replacing one means deleting it and adding the corrected file, which re-dates it and records whoever added the replacement as its adder.
- **Delete own attachment** — remove an attachment one added oneself.
- **Delete another member's attachment** — remove an attachment a different member added.

#### File Permissions

A file is a claim in a graph, shown in the app's Files area (see [Pod Contents](#pod-contents) above), and it follows the permissions of the claim it is; an attachment, which no party claims, has its own table above. A file is **immutable**: once added, its content is never updated in place by any role, so a correction means deleting it and adding the corrected file. Vladimir and Sergey call this an *immutable document*, a PDF being their example.

| Capability | Owner | Member | Service | 
|---|---|---|---|
| Read own file | yes | yes | yes | 
| Read another member's file | yes | yes | yes | 
| Add own file | yes | yes | yes | 
| Add a file as if claimed by another member | no | no | no | 
| Update own file | no | no | no | 
| Update another member's file | no | no | no | 
| Delete own file | yes | yes | yes | 
| Delete another member's file | yes | no | no | 

- **Read own file** / **Read another member's file** — retrieve a file's content, one's own or one claimed by a different member.
- **Add own file** — put a new file into a graph one claims: the form graph of a tool the member holds a graph for, or the member's own `pod:MemberGraph` in a pod with no form tool. The file is claimed by oneself.
- **Add a file as if claimed by another member** — put a file into a graph another party claims. No role may do this.
- **Update own file** / **Update another member's file** — modify an existing file's content in place. No role may do either: a file is immutable, so replacing one means deleting it and adding the corrected file, which re-dates it and makes whoever added the replacement its claimant.
- **Delete own file** — remove a file one claimed oneself.
- **Delete another member's file** — remove a file a different member claimed.

#### Note Permissions

A pod has **exactly one note** (see [Pod Contents](#pod-contents) above and [Note Area](#note-area) below) — never more. Vladimir and Sergey call this a *mergeable document*, and their own row labels distinguish a member's "own" document from "another member's"; with one note per pod that split does not arise, so the rows below are stated as capabilities on the pod's single note. Every member may write to it, regardless of ownership — reading and writing the note is the one surface where the owner/regular-member distinction does not apply at all. There is no commenting or suggested-edit mechanism of any kind — no margin comments, no proposed inline changes, and so no accept-or-reject step; a member simply edits the note, and every other member sees the result.

| Capability | Owner | Member | Service | 
|---|---|---|---|
| Read the note | yes | yes | yes | 
| Edit the note | yes | yes | yes | 
| Clear the note | yes | yes | yes | 
| Export the note as Markdown | yes | yes | yes | 
| Remove the note | no | no | no | 

- **Read the note** — retrieve the note's current content.
- **Edit the note** — change the note's content, with no review step. Members may edit at the same time: their concurrent changes merge into the one note rather than one overwriting another, which is what the note's working format is for (see [Pod Contents](#pod-contents) above). Since a pod has one note that every member may write, there is no distinction between editing one's own text and editing another member's; Vladimir and Sergey's own two edit rows collapse into this one for the same reason.
- **Clear the note** — remove the note's content, leaving it empty. Available to every member, since a member who may edit the note may in any case blank it.
- **Export the note as Markdown** — save a Markdown rendering of the note outside the app. Available to every member, since a member who may read the note may in any case copy it. The export is lossy where Markdown has no equivalent: a block link becomes its display text.
- **Remove the note** — delete the note tool itself, not just its content. No role may do this: the app adds the note automatically when the pod is created, and the pod keeps it for as long as the pod exists. Clearing the note is the most any member can do.

#### Meta Note Permissions

Each member has **one meta note per pod**, their own (see [Pod Contents](#pod-contents) above). Its author is the only one who may do anything with it. Ownership grants nothing here: an owner can delete another member's claim, a file included, or any attachment, but cannot read another member's meta note, because it never leaves that member's copy of the pod. A service member has no meta note. A meta note is something a person writes for themselves in the app's UI, and a service works through the Pod Interface instead.

| Capability | Owner | Member | Service | 
|---|---|---|---|
| Read own meta note | yes | yes | no | 
| Edit own meta note | yes | yes | no | 
| Clear own meta note | yes | yes | no | 
| Export own meta note as Markdown | yes | yes | no | 
| Read another member's meta note | no | no | no | 

- **Read own meta note** — retrieve the content of one's own meta note.
- **Edit own meta note** — change it, with no review step. Edits made on the member's several devices merge, exactly as concurrent edits to the note do.
- **Clear own meta note** — remove its content, leaving it empty.
- **Export own meta note as Markdown** — save a Markdown rendering of it outside the app, lossy in the same place the note's export is: a block link becomes its display text.
- **Read another member's meta note** — no role may, owner included. Nothing about another member's meta note reaches anyone else's copy of the pod, not even whether it is empty.

#### Tool & Member Form Permissions

These govern the graph claims backing a pod's `pod:member` and tool content — what Vladimir and Sergey call a *claim*. Every row is scoped by claimant: a member's own claims are the ones they themselves claim. **A claim is editable, as the user experiences it.** A member who wants to correct their email address in a `pod:member` graph just edits the field, and the app presents that as an ordinary update — which is why the `Update own claim` row below reads `yes`.

Underneath, at the **PDN layer**, there is no update operation on a claim at all: a claim is immutable, and the app implements the edit by deleting the claim carrying the old email address and issuing a fresh claim carrying the new one. Nothing about that reaches the user — they see a field they changed, not a retraction and a re-issue. The graph itself is never replaced either way; it stays one evolving graph whose claims come and go beneath it.

This document describes the first of those two layers, so every row below is the user-level rule. Vladimir and Sergey's own tables describe the second, which is why their `Update own claim` row reads `no` where this one reads `yes` — the two are not in conflict, they are the same behavior seen from either side of that boundary.

| Capability | Owner | Member | Service | 
|---|---|---|---|
| Read own claim | yes | yes | yes |  
| Read another member's claim | yes | yes | yes |  
| Issue own claim | yes | yes | yes |  
| Issue a claim as if issued by another member | no | no | no | 
| Update own claim ¹| yes | yes | yes |  
| Update another member's claim | no | no | no | 
| Delete own claim | yes | yes | yes | 
| Delete another member's claim | yes | no | no | 

¹ User-level, this is an ordinary edit of one's own claim. At the PDN layer the claim is immutable and the edit is carried out as a delete plus a fresh claim — which is what Vladimir and Sergey's `no` records. Same behavior, different layer.

- **Read own claim** / **Read another member's claim** — read a graph claim, one's own or one another member claims. Read access is unrestricted across the pod.
- **Issue own claim** — assert a new claim as claimant, in a `pod:member` graph or a tool's own graph one claims oneself.
- **Issue a claim as if issued by another member** — attribute a newly-issued claim to a claimant other than oneself. No role may do this.
- **Update own claim** — change the value a claim one issued oneself carries, e.g. correcting one's own email address. An ordinary edit as far as the user is concerned; a delete-and-re-issue underneath (see above).
- **Update another member's claim** — change a claim a different member issued. No role may do this at either layer: write access is always scoped to one's own claimant identity.
- **Delete own claim** — retract a claim one issued oneself.
- **Delete another member's claim** — retract a claim a different member issued.

### Naming, Renaming, and Sharing

Except in a bare two-member pod, the pod's name is shared, and the rule this document proposes is that any person who is a member of the pod — not just its creator or another owner — can rename it, the new name propagating to every member (this is Open Issue #1 under [Permissions](#permissions) above, and a service can never rename a pod): renaming is not gated by ownership, unlike other-member claim deletion (see [Permissions](#permissions) above). Likewise every member may post in the pod's chat regardless of ownership status, and any member may add or delete their own files and attachments — though no member may update either in place, since both are immutable. This mirrors how **Slack** and **Notion** handle renaming by default: any member/editor can rename a channel or page, and the new name propagates to everyone. It's a deliberate contrast with **Microsoft Teams** (channel owners only, by default), **Discord**, and **GitHub**, which restrict renaming to a privileged admin/Manage-Channels/owner role — a distinction the app's pod model doesn't have to begin with. A bare two-member pod does *not* follow this rule — see the exception below.

A pod's name need not be unique. Two of a member's pods may share a name, whether the member gave it to both, a shared pod arrived carrying a name one of their own pods already has, or a later rename produced the match; the app neither suffixes nor rejects either one. Nothing depends on a name being unique, since every reference to a pod — a note's link, a search result, a persistent view — resolves by the pod's stable id (see [Pod Contents](#pod-contents) above).

**Unnamed pods.** A member creating a pod need not name it. When they leave the name empty, the app assigns one at creation: `Untitled-N`, where N is the smallest positive integer for which none of the member's own pods is currently named exactly `Untitled-N`. Only names of exactly that form count — `Untitled-` followed by digits — and a member who typed `Untitled-2` themselves has taken that number just the same. Numbers freed by deleting or renaming a pod are reused. Renaming a pod to an empty name assigns the next free `Untitled-N` the same way, so a pod is never nameless. Once assigned, the name is an ordinary name: nothing records that the app chose it, any member may rename it under the rules above, and it propagates exactly as any other name does — shared content in general, per-member in a bare two-member pod. The numbering does not contradict the rule that the app neither suffixes nor rejects a name: a name a member chooses is never altered, and numbering applies only when there is no name to start from. Nor is it a uniqueness guarantee — it avoids a clash among the member's own pods at the moment of assignment, and a pod shared with them, or a later rename, may still produce two pods named `Untitled-3`, which is harmless for the same reason any duplicate name is. A pod the app names from something else — a wikilink's text (see [Wikilink-Triggered Pod Creation](#wikilink-triggered-pod-creation) below), a chunk [Tidy](#tidy) moved out, a site in the presenting flow — takes that name instead; `Untitled-N` is the fallback only when no name is supplied or derivable.

**Exception: bare two-member pods.** A two-member pod is *bare* when it carries no form whose `pod:formTopic` is anyone or anything other than its two members: it may carry no tool but its note, only tools with no topic, or only forms about one of the two members themselves. The exception holds only between two people: a two-member pod whose second member is a service — a backup service, an organization's service provider, or a website service — follows the general shared-name rule, since a service has no perspective of its own on the relationship to name the pod from. A bare two-member pod's name is never shared, synced content between its two members, in contradiction to the general rule above — each member is independently responsible for the name on their own side. This is because a bare two-member pod is an asymmetric dyad about the relationship *between* its own two members: each member's name for it naturally reflects their own perspective on the *other* party, and there's no single name that fits both (see the first-receipt example below). A two-member pod carrying a form about a third party, by contrast, is about that third party, on which neither member's own perspective differs — its derived subject (see README.md's [Pod Ontology](README.md#pod-ontology) section) is the form's topic regardless of which member is looking, so there's no asymmetry to preserve, and it follows the general shared-name rule above instead, exactly like a pod with three or more members (a genuine group identity with no single "other side" to name from either). For example, a pod two parents share whose one form tool is about their child has one shared name kept in sync on both sides, renamable by either parent. For worked cases, see example.md's [Taking Care of Sophia](example.md#taking-care-of-sophia).

For a bare two-member pod, the creator's name for their own copy is simply whatever they set it to — chosen and renamed exactly as for any other pod, but never propagated to the recipient's copy.

At **first-time receipt** of a bare two-member pod — the recipient self-evidently did not create it, they're joining one already created — the app does not just adopt the creator's name as shared content. Instead, once, at that first receipt, it analyzes the `pod:member` graph(s) belonging to the pod's creator/sender member and auto-generates a name for the pod from that analysis. (The sender's own choice of name for their copy is naturally centered on their own perspective, so blindly reusing it verbatim on the recipient's side would be a poor fit; analyzing the sender's own member graphs lets the recipient's app derive a name that makes sense from its own side instead.) If that analysis yields no usable name — the sender's member graphs carry no given name, say — the recipient's app falls back to the next free `Untitled-N` among the recipient's own pods (see Unnamed pods above).

For example, a member creates a bare two-member pod about their relationship with a friend, names it after the friend on their own side, and shares it with that friend. On first receipt, the friend's app doesn't just copy that name — it is the creator's name for *the friend*, not a name that makes sense among the friend's own pods. Instead it scans the pod's `pod:member` graph(s) belonging to the creator, finds a graph about the creator, extracts their given name, and names the pod with it on the friend's side. For a worked case, see example.md's [Bob, Fred and Pebbles](example.md#bob-fred-and-pebbles).

From that point on, both the creator's and the recipient's names for their own copies may be freely renamed at any time, exactly like a single-member pod's name — but such a rename stays purely local to the renaming member's own copy and is never propagated to the other member's copy, in either direction. This is what keeps the first-receipt divergence meaningful: if a later rename on either side rippled to the other, it would silently overwrite a name chosen to fit that member's own perspective, defeating the reason the divergence exists in the first place.

### Pod Spaces

Every pod sits in exactly one of the member's own **pod spaces** — the life it belongs to (see [Pod Spaces](README.md#pod-spaces) in README.md). The app shows either one space or **all spaces** at a time, and the user switches between them. A new user starts in **all spaces**, the header reading `Pod space: all`: until they create a second space this shows exactly their default space's pods, and once they have several it shows everything, grouped into a labeled panel per space, without the user first having to know which space to look in.

- **The default space** is the user's own life, rooted at `podcat:Person`, and named with the user's own name. Every user has exactly one, and a new pod goes there unless the user is looking at one other space when they create it, in which case it goes into that one. A pod created while viewing all spaces goes into the default space.
- **Creating a space.** The user chooses "New space", names it, and picks its root — Person, Organization or Pet. They may also say whose life it holds, choosing a person, organization or pet they already have on record (typically the one a pod of theirs is about); the app then records that party as the space's subject, and offers the party's name as the space's. A vehicle, a document or any other thing cannot be a space's subject.
- **Switching** between spaces is a picker listing "All spaces" first, then every space by name, the default first and marked "(default)". The app remembers the user's last choice.
- **Moving a pod** into another space changes only the moving member's copy. A category tag that does not fall under the new space's root is dropped — the user is told which before confirming — so a pod tagged only from another branch arrives as Custom. Moving a pod never removes a tool, just as removing a tag never does.
- **Renaming a space** changes only its name. The default space can be renamed too, though it stays the default.
- **Deleting a space** moves its pods into the default space, dropping any category tag that does not fall under `podcat:Person`, as for any move. The default space cannot be deleted.
- **From a pod to its party's space, and back.** When a party a pod is about (its form topics, or failing those its members other than the user) is the subject of another of the user's spaces, the pod carries a link to that space, and the space a link back to the pod. The links are computed on demand by matching the two IRIs, never stored, so they appear as soon as a space names its subject and disappear when it stops. A space without a subject gets none. See [Space Links](#space-links) below.

**Placement is half enforced.** README's [placement rules](README.md#the-placement-rules) — a pod sits in the space of the party whose life its matter is part of — have two halves, and the app enforces only the first. *Which kind of life* is enforced: every category tag must fall under its space's root, so an Organization- or Pet-branch tag can never sit in a Person-rooted space, and a move or a space deletion drops any tag that would break this. *Whose life*, among spaces sharing a root, is not and cannot be: a child's height tagged Health is as valid in the parent's default space as in the child's, since nothing in the data says whose health it is. That half is a recommendation. What the app can derive for itself is the pod's matter — its form topics, else what its category tags name — and so whether the user is a principal; what it cannot is whose a thing or provider is, the one judgment the rules leave to the user. The app helps with it in two ways:

- **A placement hint.** When a pod's form topic is the subject of one of the user's *other* spaces, and none of its category tags names a party's relation to the space's subject — in the Person branch, a concept under Family, Friends & Others, Work, Groups or Companies — the pod is probably in the wrong space, and the app offers to move it there ("Move to ⟨space name⟩?") as the tag is added or the form created. The hint reads only the pod's own form topics and tags and the user's own spaces, and needs no agent. The user may decline it, and it is not offered again for that pod.
- **The user's Assistant**, for what the hint cannot see: a pod with no form topic, a pod with no category tag, or a form topic that is no space's subject yet. See placement coaching under [Coaching and Auto-Filing](assistant.md#coaching-and-auto-filing) in assistant.md.

Spaces form a flat set, and so do the pods in each. A space, its name, root and subject, and which space a pod sits in are all the member's own, never shared pod content.

### Wikilink-Triggered Pod Creation

A pod's note may contain a wikilink with no target id at all yet — one whose linked-to name has never been instantiated as a pod by anyone (see [Pod Contents](#pod-contents) above for how an already-instantiated link instead resolves by stable id, not display text). Since a note is never a standalone unit in this app — it's always the single note *of* a pod, never anything on its own — clicking such a truly-new link can't create an orphan note the way a flat-file PKM tool would; the only creatable target that actually fits the model is a new pod.

Clicking a no-id wikilink therefore creates a new pod named after the link text (e.g. `[[foo]]` creates a pod named "foo") — the same "click an unresolved link to create its target" behavior familiar from PKM tools, but creating a pod rather than a bare note. The new pod has no category tag; the user may tag it afterward, exactly like any other pod. If the user already holds a pod named "foo", the new one simply shares that name (see [Naming, Renaming, and Sharing](#naming-renaming-and-sharing) above). Creating the pod also derives its stable, globally-unique id — from the creator's PDN ID, a public key of the creator's identity and fresh random bytes (see [Pod Id](pod-databook.md#id)), not the small sequential `pod-<NN>` this repo's own example data uses — and attaches that id to the clicked link, whose display text "foo" is unchanged (the Markdown export now writes it `[[7f3a9c2e5d41b08f…|foo]]` rather than `[[foo]]`), so every later click by anyone who has access to that same pod resolves deterministically to it — never by re-matching on the display text "foo."

The new pod carries no `pod:categoryTag` at all, so this is the same **Custom** case described in [Pod Contents](#pod-contents) above, and its member baseline comes from `ctpl:UserDefinedTemplatePod` (see [Lazy Instantiation](#lazy-instantiation) above). It is a single-member pod, created by and with `:Self` as its sole member, following the same minimal-stub-graph pattern used elsewhere for a pod with nothing substantive to say yet (for instances, see example.md's [Taking Care of Sophia](example.md#taking-care-of-sophia)), its given name filled in as [Filling Your Member Form](#filling-your-member-form) describes. Its own note starts out blank, ready for the user to fill in.

This creation behavior is strictly for the no-id case. A wikilink that already carries a target id — one pointing to a real, already-instantiated pod the sender has, but that the clicking member doesn't hold (e.g. it was never shared with them) — must never fall back to creating a same-named stub pod either: doing so would produce an empty, disconnected pod that visually masquerades as the real target, reintroducing a milder version of the same misdirection risk id-based resolution exists to prevent. That case instead renders as unresolved/inaccessible, exactly as described in [Pod Contents](#pod-contents) above — creation is reserved for links whose target has literally never existed anywhere.

### Joining a Pod

When a pod is shared with someone, joining it — e.g. clicking an invite link, which first installs the app if the recipient doesn't have it yet — adds the pod to the recipient's own pods. What the recipient decides is which of their pod spaces it sits in and how to tag it. Their own entry in their member form starts with the fields its shape requires, such as their given name, filled in as [Filling Your Member Form](#filling-your-member-form) describes, and they may add more from their other pods.

No tag of any kind is shared pod content, so the incoming pod arrives carrying none of the sender's tags. What accompanies the invitation is the sender's **category tags, as suggestions**. Nothing about the sender's pod space is sent — not its name, root or subject — since which space a pod sits in, and what that space is called, is each member's own business. The joining member chooses which of their own spaces the pod goes in, the default space preselected (see [Pod Spaces](#pod-spaces) above). Each suggested category tag is offered only if it falls under the root of the space the member chose: the joining member sees each one and accepts it or not, and may add different category tags of their own. A suggested concept from a [category extension](README.md#category-extensions) the recipient's app does not have installed is offered as the core concept it maps to by `skos:broadMatch` instead, so the suggestion is still one the recipient's app understands. The sender's **user tags are never sent**, not even as suggestions — they are secret — and neither are their module tags (see [Tags](README.md#tags) in README.md). Accepting a suggested category tag behaves exactly like adding that tag by hand, [Lazy Instantiation](#lazy-instantiation) included, so it may give the pod a tool that every member then receives.

Because a suggestion is offered only when it falls under the chosen space's root, a member who puts a pet's pod in their default space, rooted at `podcat:Person`, is not offered a suggested `podcat:PetMedications`; one who first creates a Pet-rooted space for the pet and chooses it is. A joining member may equally decline every suggestion and tag with words of their own only, leaving the pod Custom on their side. For a worked join, see example.md's [Pet Health](example.md#pet-health); its [Three Ways to Tag](example.md#three-ways-to-tag) has one member of each kind.

#### When a Form's Topic Joins

A pod about a person who is not one of its members holds the members' claims about that person in a form whose `pod:formTopic` is the person, since only a member can be the topic of a member form (see [Terminology](README.md#terminology) in README.md). When that person joins the pod, the claims would have two possible places: the form, and the new member's member form. The app therefore moves them, so that each claimant's claims about a member are only ever in that member's member form:

- **Which forms move.** A form moves when its topic is the joining member and every one of its graphs has the shape the pod's templates name for member graphs (`pod:memberShape`). A form about the same person with any other shape — a physician's specialty record, say — stays a form, since a member form cannot hold its fields.
- **Every graph moves.** Each graph in the form becomes a `pod:MemberGraph` in the joining member's member form, keeping its `pod:claimant` and taking the joining member as its `pod:subject`. No claim is changed: at the PDN layer each one is deleted from the form graph and reissued, under the same claimant, in the member graph, exactly as an edit is (see [Tool & Member Form Permissions](#tool--member-form-permissions)).
- **The form is removed.** It has no graphs left, so the tool and its id are removed with it. A block link in the note that pointed at the tool now points at the joining member's member form.
- **The topic becomes the member.** The IRI each member's copy minted for the form's topic is matched to the identity the person joins with.

With the form gone, the pod's matter is re-derived without it, so a pod about one person often becomes a relationship pod of its members (see [The Placement Rules](README.md#the-placement-rules) in README.md). A relationship tag places it in the same space either way.

### Organize

The app organizes a pod in three ways. Auto File and Divide and Conquer run when the user selects a pod and taps "Organize"; Tidy runs on a passage the user selects in the pod's note or chat, and when they accept a form suggestion:

* **Auto File**: It examines the selected pod and suggests one or more category tags for it, from the branch its pod space uses, applying each one the user accepts.
* **Divide and Conquer**: It looks inside the pod (especially the pod's note) and moves chunks of content out into pods or tools of their own.
* **Tidy**: It turns a selected passage that carries structured information into a form, in this pod or in the pod it belongs in.

A form is the only place the app shows structured content, so every fact the ontologies can hold has a field in some kind of form (integrity.md's TTL-10), and organizing a pod means getting each such fact out of prose and into its field.

#### Auto File

The app might look at the chat and/or Note and say "Hmmm...this looks like it's about taking care of your cat. Would you like me to tag it Pets?" Accepting adds `podcat:Pets` as a category tag, with [Lazy Instantiation](#lazy-instantiation) following as for any added tag. Auto File may suggest more than one tag, and suggests them whether or not the pod already carries some.

#### Divide and Conquer

The app looks at the Note, and moves chunks of content out of it, leaving behind a link where the chunk was. It then creates a new pod from this chunk of content, with category tags that come from an examination of the contents. The link left behind is a pod link to the new pod. Where a chunk is structured enough to stay in the same pod instead — parsed into a new form tool alongside the note — the link left behind is a block link to that tool.

Here's an example. Imagine a pod whose note is a long run of jottings about the user's mother. Among them is her credit card info (name, number, expiration date, CVV, etc.). The app removes this chunk of content leaving behind a link called "Mom's Credit Card". If the user taps this link it brings them to a new pod called "Mom's Credit Card", tagged `podcat:BankingPayments`, with a Form tool that contains the credit card info, but parsed into fields and values.

It could then ask follow-up questions: "Do you know the name of the bank that issued this card?" (the user answers "GiantBank"), then "Would you like me to rename this new pod 'GiantBank - Mastercard'?", taking the card network from the card number.

#### Tidy

The user selects a passage in the pod's note, or a message in its chat, and taps **Tidy**. The app recognizes the facts in the selection, works out which kind of form holds them (see [Form Types](#form-types)) and what they are about, and then applies the [placement rules](README.md#the-placement-rules):

- **About this pod's own topic.** The facts go into a form in this pod: one it already carries, if one fits, or else a new one of the kind that fits, about that topic, added as if by [Adding a Tool](#adding-a-tool). In the note, the passage is replaced by a block link to the form.
- **About something else.** The selection belongs in another pod, and Tidy is [Divide and Conquer](#divide-and-conquer) for that one passage: the facts go into a form in the pod the placement rules pick, an existing one or a new one, and the passage is replaced by a pod link to it. A Social Security number jotted in the note of a pod about a friend goes into the user's own SSN pod, not into a form in the friend's pod.

Suppose a neighbor in a neighborhood pod asks whether anyone knows a good plumber, and the user replies with the name and contact information of one they like to use. Tidy on that reply makes a Contact Info form holding the plumber's name, phone number and email, parsed into fields and values. The plumber is not the neighborhood pod's topic, so the form lands in a pod about the plumber, which Tidy offers to create. For how the user's Assistant could one day go further, see [Future Experiences](assistant.md#future-experiences) in assistant.md.

Tidy shows the user what it recognized, each value beside the field it would fill and the pod it would go to, and changes nothing until they accept.

#### Form Suggestions

As the user types in a pod's note or chat, the app watches for a fact a kind of form can hold, such as a passport number, a birthday or an allergy. When it finds one that no form in the pod already holds, it underlines the passage and offers a suggestion beside it: "Make this a Passport form?" Accepting runs [Tidy](#tidy) on the passage, so the fact still goes where the placement rules say. Dismissing it leaves the text as it is, and the app does not offer the same suggestion for that passage again. The app never adds a form unasked.

The Assistant applies the same rule to what the user tells it in the Assistant chat; see [What the User Types](assistant.md#what-the-user-types) in assistant.md.

### Finding Pods by Name

The user can also search their pods by **name**. Typing part of a name returns every one of their pods whose name contains it, as the same flat list of id-linked results a tag search returns (see [Finding Pods by Tag](#finding-pods-by-tag) below). A search matches the searching member's own name for each pod: in most pods that is the shared name every member sees, but in a bare two-member pod it is the name on their own side, which the other member may not share (see [Naming, Renaming, and Sharing](#naming-renaming-and-sharing) above). Names are not unique, so a search can return several pods of the same name; each result still opens the one pod it links to.

### Finding Pods by Tag

The three kinds of tag a pod can carry, and what each is for, are described in [Tags](README.md#tags) in README.md. Tags are how a user gathers and finds their pods. The user can search their pods for a tag: the result is a flat list of links to pods — not the pods' contents — from which tapping an entry opens that pod. Searching a user tag the member has put on several pods — a pet's name, say — returns links to all of them at once.

**How a tag is written.** The app writes every tag the user sees as a single token: a `#` followed by the tag's text with every space removed — a category tag's `skos:prefLabel`, or a user tag's own string. Nothing else in the text changes, case and punctuation included, so `Immediate Family` is written `#ImmediateFamily` and `Home & Belongings` `#Home&Belongings`. This is display only: what is stored is the concept or the string itself, spaces and all.

There is no rename-a-tag-everywhere or merge-two-tags operation for user tags: renaming one means removing a label and adding another, pod by pod.

A search covers **category tags and user tags**. A category-tag search follows the SKOS hierarchy downward: it matches every pod tagged with the searched concept or with any concept narrower than it, transitively by `skos:broader`, and with any extension concept that reaches it by `skos:broadMatch`. Searching **Family** therefore finds pods tagged Immediate Family, Extended Family, In-Laws / Step-Family or Pets, as well as any tagged Family itself. The same hierarchy shows up when the user adds a category tag: the app displays the tag's broader ancestors greyed out beside it, as **implied tags** — tagging a pod Immediate Family shows Family and Person greyed out. Implied tags are derived whenever they are needed and never stored; only the tags the member chose are. On the pod's side, one tag is enough: a pod carrying several category tags matches a searched concept if any one of its own tags reaches that concept. On the query's side, every tag is required: a search naming several tags is a logical AND of them, exactly as a view is (see [Persistent Views](#persistent-views) below), so a pod is returned only if it matches each tag searched for.

A pod can carry several category tags per member, from different branches beneath its space's root if need be. A pod about a relative's dog-walking business, say, can be tagged with both Pets and Work, and a search for either branch then finds it. Tagging a pod with a concept and also with one of that concept's broader concepts is allowed but adds nothing, since the broader one is already implied.

A [qualifier](README.md#qualifier-categories) such as **Former** is added like any other category tag, beside the pod's other category tags rather than in place of them. The app shows it as a sub-category of each of those tags, created on demand, so a former home appears as *Home > Former* though no such concept is stored. Searching **Home** still finds it, searching **Former** finds every former pod, and a persistent view of `#Homes` and `#Former` finds former homes only. When a form in the pod records an end date that has passed — a residence's, say — the app may suggest adding Former, but never adds it unasked: Former is the member's own marking, and most kinds of pod record no end date at all.

**Deceased**, the other qualifier, is added the same way to the pod about a person or pet who has died — *Family > Deceased* — and found the same way. The app never adds it and never suggests it: nothing in a pod records a death to infer it from, and a wrong suggestion would hurt. Adding it changes nothing else about how the app treats the pod; it is not hidden, archived or silenced.

Each result links by the target pod's own stable id, exactly as a resolved wikilink in a note does (see [Pod Contents](#pod-contents) above). This matters for the same reason it matters there: pod names are not unique, so resolving a result by name could land on an unrelated pod that happens to share a display name with the intended one. Id-based resolution rules that out.

A search never matches **module tags**. A hidden module tag is hidden from the user's retrieval exactly as completely as it is hidden from their display: the user cannot find a pod by one, cannot see one in a result, and has no query — free text or otherwise — that turns one up. Searching *Christmas List* finds nothing on the strength of the Apple Contacts tag alone. What a service can do with its own tags is a separate, non-user-facing matter; see [Module Tag Access](#module-tag-access) below.

Results are scoped to the searching member's own pods, and match the searching member's own tags: another member's tags on a shared pod are never consulted. They are scoped to the **current pod space** too, which is all spaces unless the user has picked one. All spaces is the starting scope, and in it the results are grouped by space, each space shown as a labeled panel holding the pods that sit in it, every pod in exactly one panel. Narrowing to one space matters because the same concept means a different person's things in each: searching Things in the user's default space finds their own things, and searching it in their mother's space finds hers.

### Persistent Views

A **persistent view** is a stored tag query: the member saves a search they want to come back to, and the app keeps it as a named view that re-runs whenever it is opened, showing the same kind of flat, id-linked list of pods a one-off search returns. A view may combine tags — category tags, user tags, or both — and combines them by logical AND: a pod is in the view only if it matches every tag in the query. Each category tag in the query still matches by broader-concept search on its own (see [Finding Pods by Tag](#finding-pods-by-tag) above), so a view for Friends & Others and "Soccer" returns the pods that reach `podcat:FriendsOthers` through some category tag *and* carry the user tag "Soccer". A member who wants the union of two tags keeps two views — say, one for their Friends & Others pods and another for everything tagged "Soccer". Like a search, a view is scoped either to all spaces or to one, and that scope is part of what is stored. A view saved without narrowing is an all-spaces view, as is every view a new user starts with.

A short list of views, each one tap away, is how a member moves around their pods. Views are offered on the desktop versions of the app at least.

On the desktop, the app groups the pods a view (or a category-tag search) returns under **group headers**, each naming a broader concept that the grouped pods' own category tags fall under — a Family view, say, shows its Immediate Family pods under one header and its Pets pods under another. A pod with several category tags is listed under the headers of each, so it may appear more than once in one view. The view's own header and these group headers are display-only: the app derives them from the category tags and the SKOS hierarchy each time it draws the view, and nothing about them is stored in any data.

A view is the member's own: it lives in their own store, is never shared with another member, and never travels with any pod. It is purely app-level, with no counterpart in any ontology. Because each result links by the pod's stable id, renaming a pod never drops it from a view; only changing the member's tags on it can.


### Space Links

A pod in a list may be about a party the user also keeps a space for: a relationship pod about a family member, a pet or an employer, or an organization's pod about one of its customers, say, shown in a tag search or a persistent view. Beside such a pod the app shows a **space link**, a button that opens that party's whole space.

- **Label.** "Open space: ⟨space name⟩", e.g. "Open space: Mom". It names the space it opens, since every pod already sits in a space and a generic "View Pod Space" would read as the pod's own. Where room is tight, as in a dense view, it shrinks to a chip, "↗ ⟨space name⟩", with the full label as its tooltip and accessibility label.
- **When a pod gets one.** A pod gets a space link for each of the user's spaces, other than the one it sits in, whose subject is one of the parties the pod is about. That is the pod's derived subject: its form topics if it has a form tool, and otherwise the subjects of its member graphs (see integrity.md's YAML-4). The user themselves is ignored: they are a member of every pod and the subject of the default space, so matching on them would link every pod to the default space. A co-member who has a space of their own does not count either, when the pod has a form tool about something else. A space with no subject never matches. In practice, relationship pods in the default space link to their parties' spaces, as does an outside firm's pod in an organization's space once the user keeps a space for that firm (README.md's placement rules), and the other pods inside a party's space get none.
- **Where it appears.** Beside the pod's entry in every list of pods, whether the results of a search by tag, name or property or a persistent view, and in the pod's own header when it is open. A pod matching several spaces gets one link each, sorted by space name; more than two collapse into a "Spaces ▾" menu.
- **What pressing it does.** Exactly what choosing that space in the space picker with an empty search does: the current pod space becomes that space, and the list shows all of its pods, under the same display-only group headers as any view. It counts as a switch, so the picker remembers it as the last choice. **Back** returns to the list the user came from, with its tags and scope as they were. Following a space link never changes a persistent view's stored query or scope.
- **The reverse.** A space's header carries a link to each pod in the user's other spaces whose derived subject includes the space's subject, typically the party's relationship pod, labeled "Open pod: ⟨pod name⟩".

Space links are computed each time a list is drawn, from each pod's derived subject and the user's own spaces. Nothing about them is stored, and nothing is shared: a space link reaches only the user's own spaces.

### Party Links

Pods are a flat set, so a pod about a friend's child sits beside the friend's pod, not beneath it, and both carry the same kind of category tag. What connects them is a relationship recorded in the content of one of them: a kinship property such as *is daughter of*, or a social network naming the other party (see [What categories don't do](README.md#pod-categories) in README.md). Beside such a pod the app shows a **party link**, a button that opens the other pod. For a worked case, see example.md's [Bob, Fred and Pebbles](example.md#bob-fred-and-pebbles).

- **Label.** "Open pod: ⟨pod name⟩", naming the pod it opens. Where room is tight it shrinks to a chip, "↗ ⟨pod name⟩", exactly as a [space link](#space-links) does.
- **When a pod gets one.** Pod A gets a party link to pod B, both the user's own, when a graph in A relates one of A's derived subjects to one of B's, or the reverse (a derived subject being, as for space links, the pod's form topics if it has a form tool, and otherwise the subjects of its member graphs). The user themselves is ignored, for the same reason as there: they are related to everyone they keep a pod about. A relationship recorded in a graph about neither pod's subject does not count.
- **In both directions.** The link appears on both pods, whichever of the two holds the claim.
- **The same party in two pods.** Two of the user's pods that share a derived subject other than the user also get a party link, with no relationship claim needed: a colleague's pod tagged `podcat:Colleagues` in the default space and a pod about their place in an organization's life, in that organization's space, are linked this way. When the user creates a pod whose derived subject already has a pod in another organizational setting's space, the app offers to tag the new pod, or a new pod in the default space, `podcat:Colleagues`, since the working relationship now spans two settings (see [Placing Pods in Spaces](README.md#placing-pods-in-spaces) in README.md).
- **Where it appears, and what pressing it does.** Beside the pod's entry in every list of pods and in the pod's own header, as for space links. Pressing it opens pod B; **Back** returns to the list the user came from.

Party links are computed each time a list is drawn, from the claims the user's own pods hold. Nothing about them is stored, and nothing is shared: a party link reaches only the user's own pods, and another member of either pod sees links of their own, or none.

### Finding Pods by Property

Tags are not the only way to gather pods. The user — or their [Assistant](assistant.md), working on their behalf — can also search for every pod whose tool graph carries a given **property**, and get back the same flat list of pod links a tag search returns.

The worked example is the one a tag would otherwise have handled: "show me every pod where I hold a loyalty program." That is a search for `sa:loyaltyProgramID` (see [Service Accounts Ontology](other-ontologies.md#service-accounts-ontology) in other-ontologies.md), and it returns every pod whose tool graph records a loyalty program membership number, without anyone having had to label those pods. For a worked case, see example.md's [Travel Providers](example.md#travel-providers).

The two searches complement each other rather than competing. A property search needs no one to have remembered to tag anything and cannot drift out of date, since it reads the same fact the pod already stores for its own sake — but it only reaches what the data actually models. A tag reaches anything at all, including a grouping that exists only in the user's head (a pet's name, say), at the cost of someone having to apply it. So a fact with a property of its own is found by that property, and a tag is for what the data does not already model — which is why the app ships no built-in tag vocabulary.

### Copying Content Between Pods

A member may copy a value, a field or a whole entry from one pod into another, or from another party's graph into their own within a pod, by hand or through a plan of their [Assistant](assistant.md#plans-propose-confirm-execute). The copy becomes the member's own claim, written into their own graph in the destination pod, whoever claimed it in the pod it came from. A value that came from another party's claim carries `prov:wasDerivedFrom` naming the graph in which that party claimed it, and a copy of that copy names the same graph (README's [Graphs](README.md#graphs)).

Private content goes only to people who received it (README's opening Secret and private statement), so before writing such a copy the app compares audiences. The value's **original audience** is the members of the pod holding the graph it was derived from. If every member of the destination pod is among them, as in a pod only the member holds, the copy is written without remark. If the destination has a member outside the original audience, the app warns first, naming who shared it and who will see it for the first time ("Bob shared this in ⟨pod⟩. Carol will see it."), and writes the copy only once the member confirms. If the original graph is no longer held, the app cannot know its audience and treats every other member of the destination as new to it.

The app warns rather than blocks. A member who knows a value can always type it in again, and a block would only push them to do so, skipping the warning and leaving no record of where the value came from. A value the member claimed themselves carries no record and gets no warning: it is theirs to share. For worked cases, see example.md's [Working for Acme](example.md#working-for-acme), and its [Checking Account and Debit Card](example.md#checking-account-and-debit-card) for a copy within a pod, recorded on a reified statement.

### Filling Your Member Form

When a member gains an entry in their own member form, the app fills it in only as far as the form requires. This happens whenever they create a pod, by hand, from a wikilink, or through Divide and Conquer or Tidy, and whenever they join one. Every core template's `pod:memberShape` requires a given name, and a [category extension](README.md#category-extensions)'s member shape may require more, such as a family name. The app fills each required field from the member's own claims about themselves in other pods' member forms, using the value they claim most often, and the most recent one when two tie. If they have made no such claim, the field is left empty for them to type. The value is their own claim, so the copy records no `prov:wasDerivedFrom` and gets no warning (see [Copying Content Between Pods](#copying-content-between-pods) above). The app fills in nothing else on its own.

Their member form offers a **Fill from my other pods** action for the rest. It lists each field of the graph's `pod:shape` that the member has claimed about themselves in another pod's member form, and only those: a field the destination's shape lacks is never offered, even if another pod's member shape has it. Where the member's values differ, as with an old and a new email address, it lists each value with the pods it appears in. The member ticks what to copy, and only what they tick is written, each value as their own claim in their own graph. Claims other parties have made about the member, such as another member's entry in their member form, are never offered, so this action never copies anything that would need the audience warning.

Filling in only what is required is the default because a member form is shared content: every field reaches every member of the pod, and every member invited later. The dialog says so before writing ("Everyone in ⟨pod⟩ will see this, and anyone invited later."), so anything beyond the required fields is shared only by the member's deliberate choice. The copies are ordinary copies of the member's own claims, so [Editing a Claim Made in Several Pods](#editing-a-claim-made-in-several-pods) below finds them when one of the values later changes. The [Assistant](assistant.md#plans-propose-confirm-execute) can fill the form the same way when the user asks it to.

### Editing a Claim Made in Several Pods

The same claim by the user often appears in more than one pod: their email address in the member entry of every pod they belong to, or a doctor's name in the doctor's own pod and in an appointment pod. The model keeps no link between the copies, since each is made separately, in its own graph (see README's [Placing Pods in Spaces](README.md#placing-pods-in-spaces)). The app finds them when needed instead, the same way a property search does: other graphs the user claims that state the same property of the same subject with the same old value.

When the user edits such a claim, the app shows where else it appears and asks where the change should apply:

- **Everywhere** — every other copy is updated too.
- **Only some** — the user picks which pods, from the list of pods holding a copy.
- **Only here** — the other copies are left as they are.

Keeping a copy stale is a legitimate choice, not an error. Life is messy, and the user may have reasons to leave an old email address in a pod shared with someone, or to let one pod record a value the others don't. The app never updates a copy the user did not choose, never asks again about a copy the user left behind, and never treats differing copies as a conflict to resolve.

Two limits follow from the [permission rules](#tool--member-form-permissions). Only the user's own claims are offered: a copy claimed by another member or an organization is theirs to change, not the user's. And in a shared pod, updating the user's copy is an ordinary edit of their own claim, which reaches every member of that pod like any other.

### Adding a Tool

Every pod offers an **Add Tool** action, whether or not it already carries one — a pod none of whose category tags' templates declares a tool starts with its note alone (see [Lazy Instantiation](#lazy-instantiation) above). The user selects the pod, taps **Add Tool**, and a modal dialog asks them which tool to add, from the set of tool types the app supports — **Chat**, **Form**, **Calendar**, **Canvas** and **Map** (the `pod:Tool` kinds other than `pod:Note`). It never offers a **Note**, which every pod already has, and offers a **Chat** only while the pod has none. It also asks, for a **Form**, which template the new form's information should follow. The default selection is **Contact Info** (`pshapes:ContactInfoShape`) — the same contact-info shape every core category's `pod:member` graphs already use — since a form about a person who is not themselves a member of the pod is the commonest case by far. The dialog offers many other choices alongside it, one per SHACL shape a tool's graph can be validated against — **Passport**, **Debit Card**, **Vehicle**, **Trip Itinerary**, and the rest; README.md's [Form Shapes](README.md#form-shapes) lists all of them, and [Form Types](#form-types) below says what the dialog does with the pick.

Whichever template the user picks is stamped directly onto the new graph as its `pod:shape` value — the same value Lazy Instantiation would have stamped automatically had the template of one of the pod's category tags declared the tool — and the form the app renders for filling it in is derived from that same shape (see [Form Fields from SHACL Shapes](#form-fields-from-shacl-shapes) below). The user also names what the tool is about, which becomes its single `pod:formTopic`, and the app mints the new tool's id (see [Tool Ids](pod-databook.md#tool-ids) in pod-databook.md).

**Any pod can gain a tool this way, as many as the user likes.** The action is not restricted to pods with a category tag whose template declares one, and the picked template does not have to be one any such template declares: the dialog offers the full list of shapes regardless, and whatever the user picks is stamped onto the new graph as-is. No `pod:TemplatePod` therefore has authority over a hand-added tool, and a category that declares no tool offers no shape hint either — integrity.md's TTL-4 deliberately does not check such a tool's graphs against the pod's category tags at all.

Nothing caps how many tools a pod may hold. What the pod's own member count does cap is the number of graphs beneath any one tool — one per claiming member (YAML-8) — which applies equally to a tool the template declared and one the user added. The manual path is the one to take for a pod about someone who has no instance of the app and so cannot be one of its members, when none of its category tags' templates declares a tool: a member adds a Form tool about that person by hand, typically picking Contact Info. For a worked case, see example.md's [Taking Care of Sophia](example.md#taking-care-of-sophia).

#### Form Types

A form type *is* a SHACL node shape. Picking one in the **Add Tool** dialog stamps that shape's IRI onto the new graph as its `pod:shape` value, and the fields the app renders are derived from it (see [Form Fields from SHACL Shapes](#form-fields-from-shacl-shapes) below). The dialog offers one entry per shape the app ships — the same shapes a `pod:TemplatePod` draws on for its `pod:formShape`, offered to the user directly — and it offers the full list regardless of the pod's category tags.

What each form type records, which shape backs it, and which categories declare one up front are properties of the ontologies rather than of the app, so the list itself lives in README.md's [Form Shapes](README.md#form-shapes) section. *Form shape* is that section's name for what this dialog calls a *form type*; they are one thing named from two sides.

The other optional tool kinds — `pod:Chat`, `pod:Calendar`, `pod:Canvas` and `pod:Map` — have no type list of their own: the dialog asks which template to follow only for a **Form**. It never offers a connector (`pod:Contacts`, `pod:Browser`), which is the member's own rather than shared content and has an action of its own; see [Adding a Connector](#adding-a-connector).

### Note Area

The Note area is what the pod's note tool (`pod:Note`) contributes to the UI: a rich-text editor for the pod's one note. Its formatting is Markdown-like, and Markdown typed into it (`#`, `**`, `-`, `[[`) is accepted as a shortcut, but what it edits is the note's own working format rather than Markdown source, and what it displays is rendered from the note's projection into the pod graph (see [Pod Contents](#pod-contents) above). It provides:

- Headings, bold/italic/strikethrough, inline code and code blocks, blockquotes
- Bulleted, numbered, and nested lists, plus checklist items, whose boxes any member can tick or untick in place; a tick is an edit to the note like any other, reaching every member and merging with their own changes
- Tables
- Links — ordinary URLs; pod links to other pods, with autocomplete over the user's own pods as they type `[[`; and block links to the pod's own tools, graphs, files and attachments, with autocomplete over those (see [Pod Contents](#pod-contents) above for how each kind resolves)
- Inline image/embed preview
- Simultaneous editing by several members, whose changes merge into the one note
- Find and replace
- Undo/redo
- Continuous autosave — there is no explicit save step
- Export as Markdown — a Markdown file any member can save outside the app. Pod links are written in the `[[id|text]]` alias form PKM tools read; a block link, having no Markdown equivalent, is written as its display text
- Editable by every member regardless of ownership (see [Permissions](#permissions) above). There is no commenting or suggested-edit mechanism, so nothing is stored in the note beyond its own content and links

The same area shows the member's own **meta note** beside the note, badged (🔒) as secret. It is edited with the same editor and everything above, except that it is never shared. Its edits come from one person, so the only merging it needs is between that person's own devices, and every member sees their own meta note and no one else's (see [Meta Note Permissions](#meta-note-permissions) above). Clicking a link in a meta note to a pod that doesn't exist yet creates that pod, exactly as from the note.

### Chat Area

A pod that carries a chat tool (`pod:Chat`) shows a Chat area, the tool's contribution to the UI; a pod without one has no Chat area until a member adds the tool (see [Adding a Tool](#adding-a-tool)). The chat is a single **group stream**: every message posts to it, and every member sees every message. A message can be *directed* at a specific named member by @-mentioning them, and it stays in the shared stream: every member sees both the message and the reply.

The chat projects its messages into the pod graph, like every tool, and the Chat area renders from that graph (see [The Pod Graph](README.md#the-pod-graph) in README.md). Every message's triples reach every member, like the rest of the pod's shared content.

The user does not talk with their own Assistant in a pod's chat area; how it can appear in a pod's group stream is described in [assistant.md](assistant.md#posting-in-a-pods-chat).

### Map Area

A pod that carries a map tool (`pod:Map`) shows a Map area, the tool's contribution to the UI; a pod without one has no Map area until a member adds the tool (see [Adding a Tool](#adding-a-tool)). A map shows where the pod's members are right now: their **live positions** (see [Live Positions](README.md#live-positions) in README.md).

- **Each member shares only their own position, by adding a connector.** A member turns sharing on in a pod by adding a **Location** connector to their own copy of it (see [Location](#location) below), and turns it off by removing the connector, which stops it at once. Sharing is off until they do. The connector is theirs alone, like every connector: no other member sees whether they have one, and no member can add one for anyone else, an owner included. A parent who wants a child's position on the map needs the child to have an instance of their own and to add the connector there.
- **Positions are shared only inside sharing windows.** A map's sharing window is part of the map, shared and the same for every member, and any member may change it: a calendar tool (`pod:Calendar`) of the same pod, and a lead and a lag around each of its entries, for example from one hour before each entry starts until one hour after it ends (`pod:windowCalendar`, `pod:windowLead`, `pod:windowLag`). A recurring entry gives a recurring window. A map that names no calendar opens no window. Outside every window a member's connector sends nothing, and the map shows no one. Inside one, the map shows each member whose connector is on, with the time of their last fix, and those without one are simply absent.
- **Each member's position is their own claim, in their own graph.** The connector writes the member's latest position into the map graph (`pod:MapGraph`) that member claims on the map, creating it the first time, so a map holds one graph per member who shares. Like every tool, the map projects its content into the pod graph (see [The Pod Graph](README.md#the-pod-graph) in README.md), and a live position reaches every member, private like the rest of the pod's shared content.
- **Positions are not kept.** The connector replaces the position at each fix rather than adding to it, and deletes it when the window closes. Deleting one's own claim is something every member may do (see [Tool & Member Form Permissions](#tool--member-form-permissions) above), so no member ever deletes another's, and no member accumulates a history of where another has been.

A place a member puts on the map, and a window over a fixed span of time rather than calendar entries, are not yet settled (see [Where a non-form tool's content goes](pod-databook.md#where-a-non-form-tools-content-goes) in pod-databook.md).

### Inviting Services

A member may invite a service — a backup service or an organization's own service provider — into a pod, where it becomes a real member alongside the human ones. What the user is doing in each case, and what access the invitation grants, is below; what an invited service can then actually do inside the pod, and how it is run, belongs to the module rather than the UI and is covered under [Services](#services).

#### Inviting Backup Services

A member backs a pod up by inviting a backup service into it as a member. The invitation is the whole of the setup: once the service has joined, it receives everything in the pod that the inviting member can reach — the note, the attachments, the files, the claims behind every `pod:member` entry and every tool. A backup service is an agent service acting for the member who invited it (its `s:actsFor` value), and an agent service's access is its principal's access.

Coverage is per pod and opt-in, not account-wide. A pod is backed up exactly when a backup service is one of its members, and a member who wants several pods backed up invites the service into each. Whether a pod is backed up is therefore a fact the pod carries in its own member list rather than a setting held somewhere outside the pods, and it travels with the pod. For why a backup service is modeled as a member at all, see [Service Ontology](README.md#service-ontology) in README.md.

#### Inviting Service Providers

{to be written. Inviting a bank's service provider, etc.}

## UI Implementation
### Form Fields from SHACL Shapes

When the app renders an editable form for a pod's `pod:member` content or for a `pod:Form`'s own content, it derives each input field directly from the applicable SHACL shape — the graph's own `pod:shape` value, stamped when the graph was created from the `pod:memberShape` (for a `pod:member`-content form) or the declared tool's `pod:formShape` (for a tool's own form) of the template that supplied it (see [Lazy Instantiation](#lazy-instantiation)), rather than hand-coding one form per template class. A tool the user added by hand takes its shape from the user's own pick instead (see [Adding a Tool](#adding-a-tool) above). Each `sh:property` constraint on that shape becomes one form field: `sh:datatype`/`sh:class`/`sh:nodeKind` determines the field's input type, and `sh:minCount`/`sh:maxCount` determine whether it's required and whether it repeats.

The one exception is a shape's `pod:topicProperty`, the property by which its record points at the form's topic, such as the patient on a medication list. It becomes no field. The app writes its value from the tool's `pod:formTopic` when it creates the graph and keeps it equal to that topic, so a form about one patient can never name another.

#### How a Field's Value Comes to Exist

A field whose value is an individual rather than a literal says how that individual comes to exist, with an editor from the [DASH](https://datashapes.org/forms.html) form vocabulary on its `sh:property` constraint (`dash:editor`). The shape's class and cardinality constraints cannot say it themselves: a passport number and a bank account are both reached through an `sh:class` constraint, but the number is created with the passport, while the account exists in its own right. There are four kinds of individual-valued field, each with its own editor:

| Kind | Editor | The value is | Examples |
|---|---|---|---|
| Vocabulary | `dash:EnumSelectEditor`, `dash:AutoCompleteEditor` | picked from a list the shape or the ontology supplies, and never created | `v:hasVehicleType`, `v:hasMake`, `pets:hasSpecies`, a measurement's unit |
| Part | `dash:DetailsEditor` | created with the record as a nested sub-form, and belongs to it alone | a name or identifier (*designated by*), a date, `med:hasMedication`, `v:hasEngineSpecification`, a mention (a witness, a spouse, a relative, a primary care physician, a person someone knows, a person a policy covers) |
| Party | `dash:InstancesSelectEditor` | a person or organization, picked or created | a mention's confirmed link (`mention:person`, `mention:organization`), the pet an insurance policy covers |
| Shared thing | `dash:InstancesSelectEditor` | a thing in its own right that several records may point at, picked or created | a place a card is kept in, `banking:accessesBankAccount`, the record a physical card carries |

An `InstancesSelectEditor` field is **pick-or-create**. Its picker lists the individuals of its class (`sh:class`, or each class of an `sh:or`) that the user's graphs already name, each by the name it is *designated by* (never by its `rdfs:label`, which holds no content), and ends with **New ⟨class⟩…**. Choosing that opens, as a sub-form, the shape whose `sh:targetClass` is the class, and the app mints a fresh IRI for the new individual. Where the field allows several classes, or a class no shape targets whose subclasses some shapes do, the user first picks which kind of thing to create: a Container, a Site or a Residential Facility for a place, a person or an organization for a mention. The app always asks for a name, since a picker shows an individual by its name.

A field that names a person the user may not yet keep track of, such as a spouse on a marriage record, a care summary's primary care physician, a person an insurance policy covers, a relative or a person someone knows on Contact Info, is a Part holding a mention (see [Mentions Ontology](other-ontologies.md#mentions-ontology) in other-ontologies.md): the name is recorded as given, and only its confirmed link to the person is pick-or-create. A name is never turned into a person until the user confirms who it is. A relative's confirmed link also makes the app write the CCO kinship link between the two people, and a known person's the social network's member part, neither of which any form shows (README's [Social Classes and Properties](README.md#social-classes-and-properties)).

A place is the case that makes this necessary. A user who says they moved a card from their wallet to a filing cabinet in their bedroom has named two places nothing records yet. The card's Kept in field creates the cabinet with `pshapes:PlaceShape` (a name, and the place it is located in), and the cabinet's own Located in field creates the bedroom the same way, chaining as far up as the user names places. Nothing has to be defined ahead of time.

**A created individual's own facts live in the graph that created it.** The type, name and enclosing place of a new place are asserted in the graph whose field created it. Any other graph that later names the place, by picking it, re-asserts only its bare type ([Self-Containment](pod-databook.md#self-containment)), so the place has one statement of its facts and nothing to keep in step. The same holds for every Shared thing a field creates.

integrity.md's TTL-10c checks that every individual-valued field of a form names its editor, and TTL-10d that every pick-or-create field has a shape to create its value with. For a worked case, see example.md's [Possessions (Things)](example.md#possessions-things).

#### Vocabulary Fields

A property whose `sh:property` constraint carries an `sh:in` list renders as a closed dropdown populated directly from that list, with no further query needed — the shape itself is authoritative for what's selectable. This covers both a literal-value enumeration (e.g. `v:fuelType`, `v:driveWheelConfiguration`) and a class-value-punned one (e.g. `v:hasVehicleType`, whose `sh:in` list is the four concrete classes `v:Car`/`v:BusOrCoach`/`v:Motorcycle`/`v:MotorizedBicycle` rather than a set of literals).

A Vocabulary property constrained only by `sh:nodeKind sh:IRI`, with no `sh:in` list (e.g. `v:hasMake`, `v:hasModel`), tells the app the field's *shape* but not its *legal values*. For a field like this, the app instead queries the ontology graph for every individual typed the property's expected range class, and uses each one's `rdfs:label` as the dropdown's display text and its IRI as the stored value: every `v:Make` individual for `v:hasMake`, every `v:Model` individual for `v:hasModel`. This is a general pattern, not special-cased to vehicles — it applies to any `sh:nodeKind sh:IRI`-only property with an open, ontology-defined vocabulary rather than a small fixed one.

Where one such field's legal values depend on another field already filled in, the app narrows the query accordingly rather than presenting two independent pickers. `v:hasModel`'s dropdown is filtered to only the `v:Model` individuals whose `v:modelMake` points back at the already-selected `v:hasMake` value — a cascading, make-then-model picker. Choosing a make such as "Toyota" narrows the model dropdown to that make's own vendored models. For a worked case, see example.md's [Vehicles](example.md#vehicles).


## Services

Every service the app offers *is* one of the classes in README.md's [Service Ontology](README.md#service-ontology). What the app ships per service is the code that runs it on the member's own device, translating between the external system's own API and the pod, which it reaches through the [Pod Interface](#pod-interface) like any other member, with that member's own access and no more.

Each principal runs their own services independently — their own credentials, their own connection to the underlying external system — the same way each peer manages their own tags on a shared pod independently (see [Pod Contents](#pod-contents) above). A backup service runs on its own schedule. Because an `s:AgentService` acts for exactly one member, everything it records in secret stays on that member's side — one reason a hidden [module tag](README.md#tags) never propagates on a share (a connector's tags stay local for the same reason).

One is documented here:

| Service | Class | What it does |
|---|---|---|
| Arca Backup | `s:ArcaBackup` (an `s:AgentService`) | Backs up the member's own copy of a pod, acting for that one member |

A user's own [Assistant](assistant.md) is not one of these services and never joins a pod.

An `s:ServiceProvider` — an organization's own service, such as a bank's — is equally a service by this definition; it simply acts for the organization that provides it rather than for a member, and the app does not ship its code. So is an `s:WebsiteService`, the website a credential is issued by or presented to, known by its `s:siteDomain`. The app runs no code for one: either the site takes no part in the pod and the app simply mints its member, or the site supports the Pod Interface natively and takes part as an `s:ServiceProvider` would — see [Browser Extension](#browser-extension) below.

### Pod Interface

A **module** — here and in [Module Tag Access](#module-tag-access) below — is any service or connector: every `s:Service`, and every connector, such as `pod:Contacts` (see [Connectors](#connectors) below). Every module reaches a pod through one and the same surface, the **Pod Interface**: the read and write operations over a pod's [note](#note-area), [attachments and files](#pod-contents), [chat](#chat-area), and `pod:member`/tool claims. There is no side door — no service reaches a pod's content by any other route, or writes to another member's claims directly, and none gets an API of its own.

This is why an invited service needs no special-case permission logic anywhere in this document. The Pod Interface is the same surface a human member's own UI uses, and it enforces the same rules for both, already set out in [Permissions](#permissions) above:

- **Read access is unrestricted across the pod** — every member, human or service, can read the note, the group chat stream, every member's and every tool's claims, and attachment and file metadata.
- **Write access is scoped to the caller's own claimant identity** — a service creates, updates and deletes only the claims it claims itself. It can edit the shared note and add attachments like any member, and add files to graphs it claims, but it can never write to another party's `pod:member` graph or tool graph.
- **A service is never an owner.** It cannot be promoted, so it permanently sits at the non-owner baseline: it cannot delete another member's claims, files included, or another member's attachments, and it cannot delete the pod for everyone.
- **Its access is its principal's access.** An `s:AgentService` operates with the access of the one member it `s:actsFor`, never more — inviting an agent service grants it nothing its principal did not already have. A user's Assistant is not a member and reaches a pod as its user (see [Overview](assistant.md#overview) in assistant.md).
- **Hidden [module tags](README.md#tags) are namespace-scoped.** A module searches, reads, adds and deletes only the `pod:moduleTag` nodes carrying its own developer's `pod:tagNamespace`; another module's are neither readable nor writable, and none of them is exposed to the user's own UI at all.

What a service does *beyond* the pod — call an LLM, read an address book, write a backup — is its own business and is not the Pod Interface's concern. The interface's job is that everything arriving back *in* the pod arrives through the same door, under the same rules, as a person's own edits.

### Module Tag Access

A **module** is software running in one member's own instance on their behalf: the platform module behind a [connector](#connectors), or an `s:AgentService` acting for that member. A module reaches the [hidden module tags](README.md#tags) it has written through the [Pod Interface](#pod-interface), like everything else it touches in a pod. This is not the user's tag search under another name: the user's search never matches these tags at all (see [Finding Pods by Tag](#finding-pods-by-tag) above), and a module does not search them by free text but by `pod:tagNamespace` and `pod:tagKey` — which is what those two parts are for.

The interface scopes **every** module-tag operation — search, read, add, delete alike — to the namespace the calling module's developer controls. The Apple Contacts connector (`pod:Contacts`, a connector — see [Apple Contacts](#apple-contacts) below) therefore searches, reads, adds and removes `foundation.mee.applecontacts` tags and nothing else: another module's tags are not merely absent from its results, they are unreadable and unwritable. That isolation between modules is the namespace's whole job.

Two practical consequences for a module. First, results are scoped to its own member's pods, so a tag is only ever reachable in the instance that wrote it — consistent with its never being shared. Second, two identical tags are two separate tags, not one: nothing deduplicates them, so a module adding a tag checks whether the pod already carries that exact namespace/key/value combination before writing another.

## Connectors

Where a service acts inside the pod as a member in its own right, a connector is never a member: it links one member's own copy of a pod to a capability on that member's own device. It reaches the pod through the same [Pod Interface](#pod-interface), under the same rules. Unlike a tool, which is shared content every member holds alike (see [Adding a Tool](#adding-a-tool) above), a connector belongs to one member alone and is never sent when the pod is shared, since it means nothing on any other device: a member on an Android phone gains nothing from another member's Apple Contacts link, and a member without the browser extension gains nothing from another's browser connection. Each member connects what their own device offers, through whichever module serves their platform, so two members of one pod may hold different connectors, or none. A member adds one with the pod's **Add Connector** action (see [Adding a Connector](#adding-a-connector) below), or gains one by [Lazy Instantiation](#lazy-instantiation) when a category tag they add declares one. A block link to a connector in the member's own note resolves only in their copy. Three connectors are documented here.

### Adding a Connector

Every pod offers an **Add Connector** action beside **Add Tool**. The two are kept apart because what they add is held differently: a tool reaches every member of the pod, while a connector stays in the adding member's own copy and no other member ever sees it. A single dialog offering both would invite a member to believe that a connector they add, an address-book sync say, is shared with the pod's other members.

What the action offers depends on the device, not on the pod. A connector kind is offered only once the member has turned on the matching capability on this device: **Contacts** once the platform's address-book module is enabled and has the platform's permission to read the address book, **Browser** once the Elepod browser extension is installed and paired with the app, **Location** once the platform's location module is enabled and has the platform's permission to read the device's location while the app runs in the background. With none turned on, the action says so and points to where each is turned on, rather than offering a connector that could not work.

Turning a capability on attaches it to no pod by itself; the member picks the pod. That matters most for **Browser**, whose connection belongs to the pod of one particular site, and is why a per-device switch alone could not replace the per-pod action. Adding a connector changes nothing any other member holds and sends nothing when the pod is shared.

### Apple Contacts

This connector (`pod:Contacts`) lets a member sync their Apple Contacts address book into and out of a pod. It is not a service: it never joins the pod as a member, because no claim in the pod is the address book's and there is no party for a `pod:member` entry to name. What it adds is a capability on that member's own copy of the pod — a sync action in their view of it and the correspondence behind it — which is what a connector is. Another member of the same pod syncs with their own address book, or not at all; a member on Android uses the Android connector, its module writing under its own namespace.

On **import**, each contact record becomes the member's own claim about the person, its vCard fields mapping onto Contact Info's names, phone numbers, addresses, organization, job title, birthday, anniversary, photo, notes and relatives. A card matched to a pod member, once the member confirms the match, fills their entry in that person's member form; a card matched to the topic of an existing Contact Info form fills their graph in that form. Any other card gets a pod of its own in the member's default space, named for the contact, with a Contact Info form about them, since only a member can be the topic of a member form. If the contact later joins, [When a Form's Topic Joins](#when-a-forms-topic-joins) moves the form into their member form. On **export**, the direction reverses: all of a person's graphs merge into a single vCard, since vCard's own model is one card per person with repeatable labeled fields. Those graphs are every member graph whose subject is the person and every form graph whose tool's topic is the person, whoever claimed them. Each value keeps its own label: Contact Info's context (`work`, `home`, …) and phone feature (`mobile`, …) map onto vCard's types and back, and a custom label it carries (`p:contactLabel`, such as "Mom's house") onto Apple's custom label. When the card is re-imported, a value already held in any graph writes nothing, and only new or edited values become the member's own claim, so another party's claim is never copied into the member's graph.

The piece the pod model has nowhere else to put is an Apple Contacts **Group**. A group is not a category, not a topic, and not a member, so the connector records it as a [hidden module tag](README.md#tags) on the member's own copy of the pod — namespace `foundation.mee.applecontacts`, key `group`, value `Christmas List` for a contact that sat in a group of that name. Holding it on the pod is what makes the round trip **lossless** and the sync **bidirectional**: a later edit on either side can be carried back to the other, because the connector can still tell which group the contact came from. For a worked case, see example.md's [Bob, Fred and Pebbles](example.md#bob-fred-and-pebbles).

That tag stays in the syncing member's own copy and is never shared: it is that member's own bookkeeping, and a member whose instance runs a different connector, or none, could neither interpret nor clear the value.

### Browser Extension

This connector (`pod:Browser`) connects the app to a standalone web browser on the member's own device, letting the app act as the person's **digital wallet** for credentials of any format (e.g. a W3C verifiable credential or a KERI ACDC). It is not a service, and it needs an Elepod browser extension installed in that browser: the extension is what sees a site offer or ask for a credential, and what carries the credential between the site and the app. It never joins a pod as a member. The party in a credential's pod is the site itself, recorded as an `s:WebsiteService` member known by its `s:siteDomain`, and the extension is only the channel between the two.

A credential is kept as a file ([Pod Contents](#pod-contents)), a `sources:Document` asserted in a graph claimed by the credential's issuer or, for a copy the member holds, by that member. The file is stored exactly as the issuer sent it and is never altered or re-serialized: its signature has to verify for whoever it is later presented to, and re-serializing it would break that. Its claims may also be read into a structured record in a graph, by a `parser` extraction; the file then remains that record's authoritative source (see [Records, Paper Originals, Scans and Credentials](other-ontologies.md#records-paper-originals-scans-and-credentials) in other-ontologies.md). As a file, it travels with the graph that holds it if the pod is ever shared with a person. The `pod:Browser` connector itself holds nothing; it is the member's connection to the extension and their view of the credentials the pod holds, and the app puts one on the person's own copy of every pod the two flows below find or create.

**Holding a credential is not the same as being able to present it.** A credential is normally *holder-bound*: the issuer binds it to an identifier that the person it was issued to controls — the credential subject's DID in a W3C verifiable credential, the issuee's AID in a KERI ACDC — and a verifier accepts it only when it arrives wrapped in a presentation signed with the private key behind that identifier, proving the presenter is the holder rather than merely someone with a copy. So a file's reaching every member who holds its graph does not let every member present it: another member can read the credential, and copy it, but cannot produce the holder's signature, so a verifier checking the binding rejects their presentation. Only the member it was issued to can present it. The private key that makes this work is never part of the pod, and never travels with it: it is generated and kept in the protected key store of the holder's own device (the operating system's keychain or secure hardware, where available), separate from the store that holds pods, and signing happens there. A copy of the credential is therefore safe to keep in any pod, or to copy into another pod as the presenting flow below does, because the credential alone proves nothing without the key. Two caveats. A credential with no holder binding at all — a bearer credential — can be presented by anyone who has it, so this protection holds only for holder-bound ones. And although other members cannot present a credential, they can read what it says about the holder, so sharing a pod that holds one shares its contents.

Both flows find a site's pod the same way: by looking for a pod with an `s:WebsiteService` member whose `s:siteDomain` equals the site's own domain. If more than one pod has one, the app asks which to use. If none does, it creates a pod holding the person and an `s:WebsiteService` member for that domain. Most sites take no part in the pod, so the app mints that member itself and the person claims its `pod:member` entry. A site that supports the [Pod Interface](#pod-interface) natively joins the pod instead, its website service also typed `s:ServiceProvider`, and the organization behind it claims its member entry. The new pod's category tag comes from classifying the site by the kind of company behind it — `podcat:IdVerification`, `podcat:BankingPayments`, `podcat:Health` and so on — and falls back to `podcat:Companies` whenever the classification is not confident. Like any category tag, the person may remove it or add others afterwards.

**Issuing.** The person visits a site that issues a credential by that credential format's own issuance protocol. The extension asks whether to store it in the app. If a pod already exists for the issuing site, the app asks whether to add the new credential to it; otherwise it creates one as above. The credential becomes a file in a graph of that pod claimed by its issuer.

**Presenting.** Later, the person visits a site that asks for a credential of some kind from any of a set of issuers it trusts — an age-verification credential, say, from any of several age-verification providers. The app finds or creates the pod for the requesting site. If that pod does not already hold a suitable credential, the app searches every pod for one from a trusted issuer, finds it in the pod for the site that issued it, and copies it, bit for bit, into the requesting site's pod. The extension then passes it from that pod to the requesting site. Each site's pod therefore ends up holding every credential that has passed between the person and that site, whichever direction it went.

### Location

The Location connector (`pod:Location`) links a member's own copy of a pod to the location service of their own device, its GPS, so that their live position appears on the pod's map (see [Map Area](#map-area) above). Each platform is served by its own module: Core Location on an iPhone, the fused location provider on Android. Adding the connector is the whole of how a member turns sharing on in that pod; there is no separate switch, so a member's sharing in one pod says nothing about any other.

Inside each of the map's sharing windows the connector writes the member's latest position, with the time of the fix and its accuracy, into the map graph the member claims on the map, as the member's own claim. It replaces that position at each fix, and deletes it when the window closes. Outside every window it reads nothing from the device and sends nothing. A pod with no map gives it nothing to do, and a pod with two maps gets the member's position on each, inside each map's own windows. Removing the connector deletes the member's current position at once, if a window is open, and sends nothing more.

It is a connector rather than a service for the same reason the other two are: the device's location service never joins the pod as a member. The party whose position appears is the member, and the claim is theirs.
