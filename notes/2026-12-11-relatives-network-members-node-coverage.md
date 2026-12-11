# Relatives of every kind, network members and covered people as mentions, and node-level form coverage

*2026-12-11*

Three changes that finish what [2026-12-11-party-fields-take-mentions.md](2026-12-11-party-fields-take-mentions.md) started.

## Every immediate family relationship

A relative's `p:kinship` now offers 21 CCO kinship properties, not four: mother, father, parent, daughter, son, child, sibling, brother, sister, spouse, husband and wife, each in both directions where CCO has both (*has father* and *is father of*; *is sibling of* and *is spouse of* are their own inverses; *is child of* pairs with *is parent of*). Each is read from the holder, the person whose Contact Info carries the relative, so the form offers both directions and the user picks the one that reads true of the holder: on Paula's card, Alice is a relative whose kinship is *is mother of*.

Each is profiled in `persona.ttl` (`p:usesCCOProperty`), listed in `:RelativeMentionShape`'s `p:kinship` `sh:in`, covered by `:PersonShape` (each value a `p:Person`; *has mother* and *has father* at most once), listed in `:KinshipFromRelativeShape`'s `VALUES`, exempted in TTL-10 as a link the app writes, and labeled in `helpers/draw.py`. Grandparents, in-laws, step-relations and the like are left out: CCO defines some, but none has been asked for.

## A social network's people are mentions

`p:namedMember` (domain Social Network, range `mention:PersonMention`) is the Knows field. *has member part* (`BFO_0000115`) must point at a continuant, so it cannot hold a name, the same reason CCO kinship cannot. Once the user confirms who a named member is, the app writes *has member part* from the network to that person. `:SocialNetworkShape` carries two SHACL-SPARQL constraints that keep the two in agreement: a confirmed named member requires the member part, and a person who is a member part requires a confirmed named member. A sub-group Social Network is still a member part directly, with no mention.

All nine example networks (graphs 02, 09, 12, 20, 21, 29, 31, 66 and 116), 11 member links in all, gained a confirmed mention beside each member part.

## A person a policy covers is a mention

`med:covers` takes a `mention:PersonMention` or a `pets:Pet`. A pet stays a direct link: a pet on the user's policy is one of the user's own animals, recorded in its own pod, so there is nothing to confirm.

## TTL-10e: node-level coverage

TTL-10b asked only whether each predicate in a graph is a field somewhere in its form, so a place's *located in* passed on a card's Kept in field alone. TTL-10e asks node by node: each individual a graph creates — one whose class a shape targets, or that a field reaches through its `sh:node`, directly or in a qualified value shape — may carry only top-level fields of those creating shapes. Parties are passed over (checked as member entries), and so are files, whose metadata the app writes. 266 individuals pass; a planted predicate on a place is caught.
