# Person Mentions

*Elepod pod ontology: concept summary, 2026-11-29*

## The concept

A record or document often names people besides its subject, such as the witnesses and officiant on a marriage license, or an applicant's parents. Such a name is a **person mention** (`mention:PersonMention`, `other/mentions.ttl`). It always carries the name exactly as the document writes it (`mention:nameAsWritten`). It may also carry a link to the `p:Person` the name refers to (`mention:person`), but only once the user has confirmed that the name is that person.

A record ontology uses it by declaring an object property per role, with range `mention:PersonMention`. Its shape reaches `mentionshapes:PersonMentionShape` through `sh:node`. The marriage record is the first user: `marriages:officiant` (0..1), `marriages:witness` (0..N) and `marriages:parent` (on a party, 0..2) replace the earlier string properties.

## Why it is built this way

- **The document's wording is kept.** The name as written is what the paper says, titles and spelling included, whether or not anyone is linked.
- **A link is a claim, so the user makes it.** Two people can share a name, so a link is never inferred from matching strings. The Assistant proposes matches in a plan, or asks when the user types the fact, and an unconfirmed name stays a name alone. See assistant.md's [How to Organize Information](../assistant.md#how-to-organize-information).
- **One node per mention.** A string property beside a person property cannot say which of two witness names goes with which person. A node keeps each name with its own link.
- **Shared, not per-domain.** The same need arises in any record ontology, so the class lives in its own `other/` file rather than inside the Marriages ontology. It sits in `other/` because its properties describe a part of a record, never the person.
- **Spouses stay as they are.** A marriage record says nothing without saying who married, so each `marriages:MarriageParty` keeps its required `marriages:spouse` link.

## In the example

On Alice's marriage record (graph 115), the witnesses "Paula Walker" and "Bob Johnson" are linked to `:Paula_Walker` and `:Bob_Johnson`. The officiant "Rev. Thomas Okafor" is a name only, since he is not someone Alice keeps track of.

## Directory profiles

The directory profile (`persona-ext/directory-profile.ttl`, 2.0.0) uses it too: `dp:sponsoredBy`, `dp:assistant` and `dp:spousePartner` take a mention as their value. Their subject is still the member, which keeps them in `persona-ext/`; only the value is a mention. `dp:assistantEmail` and `dp:spousePartnerBirthDate` stay on the member beside it. In graph 14, Alice's spouse links to `:Dave`, while her sponsor, Marcy Chen, is a name only, since nothing confirms she is the `:Marcy` of the neighborhood association.

## Organizations

A document names organizations the same way it names people: a school, an insurer, a pharmacy. `mention:Mention` is now the abstract class carrying `mention:nameAsWritten`, with two disjoint kinds: `mention:PersonMention`, linked by `mention:person`, and `mention:OrganizationMention`, linked by `mention:organization` to an `o:Organization`, again only once the user confirms the match.

- **Converted:** `education:school`, which was the name string `schoolName`; `ma:insurer`, which was `insuranceProvider`; and `ma:preferredPharmacy`, which keeps its name because its value was already the pharmacy itself.
- **Left as strings:**
  - `pets:medicationManufacturer`: a fact on a product label, not a party in the user's life.
  - `marriages:issuingCounty`: a jurisdiction.
  - `marriages:ceremonyLocation`, `education:schoolCity` and `education:schoolState`: places.
  - The free-text directory answers, which can name several organizations at once.
- **Validation:** the Boston Hub Society member shape now checks each schooling row against `educationshapes:EducationRecordShape`, so a school mention is validated together with the member entry.
- **In the example:** the schools in graphs 03 and 14, and the insurer and pharmacy in graph 26, are name-only mentions. None of them is an organization Alice keeps track of.
