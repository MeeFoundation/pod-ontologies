# Apple Contacts Connector Notes

## Overview

Apple Contacts is reached through a **connector** (`pod:Contacts`), not a service and not a tool. It never joins a pod as a member, and it is not shared content either: it links one member's own copy of a pod to the address book on that member's own device. See app-behavior.md's Connectors section.

Elepod can hold nearly everything an Apple Contacts card holds, and a great deal more: many graphs about one person, claims made by different people, and links to other people as real individuals rather than free-text names. Importing from Apple Contacts into the app is therefore mostly straightforward, but exporting from the app back to Apple Contacts means flattening, and that requires explicit design decisions. Round-tripping losslessly is achievable but requires an anchor strategy (see below).

There are two levels to address:

---

## Level 1: Contacts ↔ Graphs

Apple Contacts' core design assumption is **one card per person**, with everything known about the person flattened into it. vCard accommodates the different parts of a person's life — work, home, and so on — by allowing optional labels on repeatable fields — a person can have two email addresses, one labeled `work` and one labeled `home`. This is vCard's mechanism for saying which part of a person's life a value belongs to.

The app follows the same design assumption. When exporting a person to Apple Contacts, **all of that person's graphs are merged into a single vCard**. A value's label does not come from the graph or the pod it sits in: Contact Info labels each value itself, with `p:contactContext` and `p:contactLabel` on an email, phone or address and `p:phoneFeature` on a phone. These are JSContact (RFC 9553) fields, and JSContact was designed to map onto vCard, so each label passes straight across in both directions (see Labels below). If two graphs each contribute a `work` phone number, the vCard has two `work` phone numbers, which is how vCard works.

**Import (Apple Contacts → the app):** each contact record becomes the user's own claim about the person, in the Contact Info form (`pshapes:ContactInfoShape`) about them. Where it goes depends on whom the card is matched to, and a card is matched to a person the user already keeps only once the user confirms it, never by name alone, as with any [mention](../other-ontologies.md#mentions-ontology):

- **A member of one of the user's pods.** The card fills the user's entry in that member's member form, in the pod the user picks when the person is a member of several.
- **The topic of an existing form.** The card fills the user's graph in that Contact Info form.
- **No one the user already keeps** (the usual case). The app creates a pod for the contact in the user's default space, named for them, as for any new relationship pod. The pod carries the user's own member form, with the usual given-name stub, and a Contact Info form whose `pod:formTopic` is the contact. The user's graph in that form (`pod:FormGraph`, claimant `:Self`) holds the card's fields. The contact is a form topic rather than member content because only a member can be the topic of a member form. If the contact later joins the pod, app-behavior.md's When a Form's Topic Joins moves the form's graphs into their member form. The pod's category tags are suggested the same way as for any new pod, and the user's copy gains the `pod:Contacts` connector and the group module tags.

Most standard vCard fields have direct counterparts in the persona ontology: names, phone numbers, email addresses, postal addresses, organization, job title, birthday, anniversary, photo and notes (Contact Info's Remarks field). A few map less cleanly and need checking against `persona.ttl` before an implementation relies on them, such as social profiles and URLs. Related names are free-text names in vCard, so each becomes a relative (`p:RelativeMention`), with its kinship where the vCard `RELATED` type gives one, linked to a person only once the user confirms it.

**Export (the app → Apple Contacts):** merge all of the person's graphs into a single vCard. A person's graphs are the `pod:MemberGraph`s whose `pod:subject` is the person, plus the `pod:FormGraph`s under any tool whose `pod:formTopic` is the person, across every pod the user holds. Graphs claimed by someone other than the user are included: what a person says about themselves in their own member entry is often the most current thing the user knows about them. Only values with a vCard counterpart are exported, those listed under Import above. A value held in several graphs appears on the card once, carrying every label the graphs give it.

**Re-import of an exported card:** the card now holds values from other people's claims, and those are never copied into the user's own graph.

- A value already held in any of the person's graphs writes nothing.
- A new or edited value is written to the user's own claim about the person, as on any import.
- A value the user deleted on the card is removed from the user's own claim if it was theirs. If it was another party's, their claim is not the user's to change: it stays, and returns to the card on the next export. Editing another party's value therefore leaves the card with both the old value and the new one.

### Labels

| Contact Info | vCard label |
|---|---|
| `p:contactContext` `work` | `work` |
| `p:contactContext` `home` | `home` |
| `p:contactContext` `other`, or none | no `TYPE` |
| `p:contactLabel` | custom label of the same text |
| `p:contactContext` `billing`, `delivery` (addresses), with no `p:contactLabel` | custom label of the same name |
| `p:phoneFeature` `mobile` | `cell` |
| `p:phoneFeature` `voice`, `fax`, `pager` | `voice`, `fax`, `pager` |
| `p:phoneFeature` `text`, `video`, `textphone` | `text`, `video`, `textphone` (vCard 4.0 only) |

On import the table is read right to left. Apple Contacts writes a custom label as a vCard 3.0 `itemN.X-ABLabel` line beside the value. Apple's own predefined labels (`_$!<Work>!$_`, `_$!<Home>!$_`, `_$!<Other>!$_`, `_$!<Mobile>!$_`, …) map to the context or feature they name. Any other label, such as a user's own "Mom's house", becomes `p:contactLabel` with its text intact and no `p:contactContext`, and is written back unchanged on export. Apple Contacts writes vCard 3.0, which has no `text`, `video` or `textphone` type, so those three features are left off an exported card. Nothing is lost by it: when the card comes back, the value is already held in a graph, and the graph keeps its feature.

### vCard limits

**Number of values:** the vCard spec (RFC 6350) imposes no maximum on repeatable properties — `TEL`, `EMAIL`, `ADR` etc. can appear as many times as needed. Apple Contacts also imposes no hard cap in its data model. A person with phone numbers across many graphs will export cleanly regardless of count.

**Custom label length:** the vCard spec sets no maximum length for a `TYPE` value. Apple Contacts truncates long custom labels in its display, an undocumented limit that likely varies by OS version. This affects display at most, never the data: a custom label round-trips in full however much of it is shown.

---

## Level 2: Groups ↔ Hidden Service Tags

An Apple Contacts **group** is not one of the user's own category tags or user tags, not a topic, and not a member, so it does not map onto anything the user sees in the app at all. The module records it instead as a [hidden module tag](../README.md#tags) on the contact's own pod — `pod:moduleTag`, namespace `foundation.mee.applecontacts`, key `group`, value the group's name verbatim.

**Import (Apple Contacts → the app):** for each group a contact belongs to, write one tag. A contact in three groups gets three tags sharing one namespace and one key, differing only in value — which is exactly what a namespace/key pair is allowed to repeat for. Which category tag the contact's pod carries is decided independently, by the ordinary category suggestion; no pod is created, tagged, or retagged on account of a group.

**Export (the app → Apple Contacts):** read back every tag in this module's namespace with key `group` and re-create the contact's group membership from the values.

There is no flattening to do in either direction. Because a group never corresponds to a category concept, no hierarchy has to be encoded on the way out or reconstructed on the way back in — the group name round-trips verbatim, and a group name that happens to contain a `/` is just a group name, since the tag's structure lives in its sibling properties rather than inside the value.

**Rename safety:** matching is by name, so a group renamed on the Apple side reads as a new group, leaving the old tag stale. A module that wants to survive renames stores the group's own identifier alongside the name under a second key — `groupID` — which is precisely what having a key rather than one opaque string buys.

These tags are per-member state. A pod's module tags sit on `pod:SecretPod`, the part of a pod that one member holds and no other member ever sees, alongside the pod space and the user's own tags. So they never travel when a pod is shared, and the module's own bookkeeping cannot leak into another member's copy, where a different connector, or none, could neither interpret nor clear it.

The connector is per-member for the same reason. `pod:connector` sits on `pod:SecretPod`, so the `pod:Contacts` connector, its sync action and the group tags it writes all stay in the copy of the member who added it, and none of them is sent when the pod is shared. Each member connects their own address book, or none: a member on an iPhone uses this Apple Contacts connector, a member on an Android phone uses an Android one whose module writes under its own namespace, and a member with no address book to sync adds nothing. Two members of the same pod may therefore hold the contact in different groups, in different address books, or not at all, with nothing to reconcile between them.

---

## Anchor Strategy (Key to Losslessness)

vCard allows custom extension fields with an `X-` prefix, which Apple Contacts and other vCard consumers ignore but keep through export and import. The connector writes two of them on every contact card it exports, except the user's own:

- `X-ELEPOD-PERSON-IRI`: the IRI of the `p:Person` individual the card was exported from.
- `X-ELEPOD-INSTANCE`: a random identifier for the user's copy of the app, generated once and the same on all of the user's devices and after a restore from backup.

On import, a card whose `X-ELEPOD-INSTANCE` matches the user's own copy is matched to the person its IRI names, updating that person rather than creating a duplicate, with no confirmation needed. This is what makes round-tripping lossless.

The anchor is honored only in the copy of the app that wrote it. Other people's IRIs are minted locally, so `:Bob_Johnson` in one copy has nothing to do with a `:Bob_Johnson` in another. A card that reaches another copy of the app (shared by AirDrop, say, or imported into another user's address book) carries an instance id that copy doesn't recognize, and is imported as an unanchored card, matched only when the user confirms it, as described under Import above.

**The user's own card carries no anchor.** `:Self` is never exposed outside the app, and it is the same IRI in every copy, so a card stamped with it would match the receiving user themselves. The connector writes neither field on the card it exports for `:Self`. On import, the app recognizes the user's own card as the one the address book marks as the user's own (Apple Contacts' My Card), and otherwise handles it like any unmatched card.

Groups need no anchor field of their own: the hidden module tag already holds the group's name verbatim on the pod, and re-identification is by that value (see the rename-safety note above for when a `groupID` tag is worth writing alongside it).

---

## Summary

| Dimension | Import | Export | Lossless? |
|-----------|--------|--------|-----------|
| Contact fields | Direct field mapping | Merge all graphs into one vCard | Yes, in the user's own copy of the app, with the `X-ELEPOD-PERSON-IRI` anchor |
| Multiple graphs per person | Each card → the user's graph about the person: their member form, or a Contact Info form about them | Flatten to single vCard, others' claims included; labels from each value's `p:contactContext`, `p:contactLabel` and `p:phoneFeature` | Yes; a value another party claims returns on the next export even if deleted on the card |
| Group membership | Each group → one hidden module tag on the pod | Tags in this module's namespace with key `group` → group membership | Yes — the group name round-trips verbatim |
| App-specific metadata | Stored in a graph | Store IRI and instance id in `X-ELEPOD-*` vCard fields | Yes, with anchor fields |
