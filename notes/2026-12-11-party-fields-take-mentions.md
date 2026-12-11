# Spouses, Physicians and Relatives Are Mentions

*Elepod pod ontology — concept summary, 2026-12-11*

## The question

Giving every form field a DASH editor showed that some fields naming a person pointed straight at a `p:Person`: a marriage record's spouses (`marriages:spouse`), a care summary's primary care physician (`med:hasPrimaryCarePhysician`), and Contact Info's four kinship fields (CCO *has mother*, *is mother of*, *has daughter*, *is daughter of*). They were pick-or-create, so a name the user typed, or one read off a document, became a person record, or was linked to an existing one, with no confirmation. A document's witnesses, school, insurer and pharmacy already avoided this by taking a `mention:Mention`: the name exactly as given, and a link to the party (`mention:person`) stated only once the user confirms the match.

## What was decided

**All three take mentions, each in the way its field allows.**

- **Primary care physician.** `med:hasPrimaryCarePhysician` now ranges over `mention:PersonMention`, validated through `mentionshapes:PersonMentionShape`, like `med:insurer`.
- **Spouses.** A `marriages:MarriageParty` already held each applicant's names as the license wrote them, so it was a mention in all but name. It is now a subclass of `mention:PersonMention`. Its `mention:nameAsWritten` is the applicant's name as entered on the application (the name before the marriage), and its `mention:person` is the confirmed person. `marriages:spouse` and `marriages:nameBeforeMarriage` are gone, and the link is no longer required.
- **Relatives.** CCO's kinship properties range over CCO Person, so one cannot point at a mention without a reasoner concluding the mention is a person. Contact Info's field is now `p:hasRelative`, whose value is a `p:RelativeMention`: a `mention:PersonMention` that also carries `p:kinship`, the relationship given as the CCO kinship property it stands for. Once the user confirms who the relative is, the app also writes that CCO kinship link from the holder to the person, so a query over CCO kinship sees every confirmed relative. The CCO links are no longer form fields: TTL-10 exempts them as written by the app.

**The mention and the CCO link always agree.** Two SHACL-SPARQL constraints enforce it. `:RelativeMentionShape` (Contact Info) requires the CCO link for every confirmed relative, and `:KinshipFromRelativeShape` (persona shapes) requires a confirmed relative mention for every CCO kinship link.

**A party field is a Part.** In the field kinds of app-behavior.md, a field naming a person the user may not yet track is a Part holding a mention. Only the mention's confirmed link is pick-or-create, so no name becomes a person until the user says who it is.

## Example data

- Graph 26's physician is a mention of "Dr. Jane Starostina", confirmed as `:Jane_Starostina`.
- Graph 115's two parties are mentions confirmed as `:Self` and `:Dave`.
- Graphs 21, 06 and 117 each carry a confirmed `p:RelativeMention` beside the CCO link the app wrote from it: Alice's daughter Sophia, Paula as Alice's mother, and Pebbles as Fred's daughter.

## Still open

Further relationships (father, son, sibling, spouse) remain open item 1 under Form coverage. Each now needs a value in `p:kinship`'s list as well as a profiled CCO property. `med:covers` and a social network's members still point straight at a person.
