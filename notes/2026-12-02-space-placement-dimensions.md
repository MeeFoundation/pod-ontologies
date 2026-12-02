# Space Placement Rules

*Elepod pod ontology — concept summary, 2026-12-02*

## The question

[Space placement](2026-11-25-space-placement.md) gave one rule, the possessive reading of a pod's category tag. It left three things unsaid: which facts about a pod feed it, what it does when a pod has several parties, and how to tell a pod about the parties' relationship from one about a project they share.

## What was decided

- **Seven factors**, all derived and none stored: the parties among the members, the pod's matter, the kind of its category tags (relationship or life-aspect), the matter's principals, the placing member's standing (party or steward), the tag root, and the member's own spaces. Member count is not a deciding factor: it is only evidence for the matter.
- **Services are never parties; an organization behind a provider is.** A backup or website service adds nothing to the count, and the bank in a bank pod counts as a counterparty.
- **Matter**, derived first match wins: a form topic that is not one of the parties; else the relationship of the parties (tags all of the relationship kind, or none); else the thing the tag names, shared by the parties.
- **Principals** are the parties whose lives the matter is part of. They are not the space, not `pod:owner` and not necessarily members. The one input the data cannot always supply is whose a thing or provider is, which the user states.
- **The rule**: a pod sits in the space of the party whose life its matter is part of, and in the default space whenever the placing member is among the principals and the default can hold the tag. A matter shared with the user, such as a joint account, a trip with a child or a marriage, is therefore the user's own.

The full statement is README.md's [The Placement Rules](../README.md#the-placement-rules).

## Check against the example

| Pods | Matter | Principals | Space |
|---|---|---|---|
| *Bob Johnson*, *Fred Flintstone* | the relationship | Alice and the other party | default |
| *Sophia Walker*, *Paula Arnold*, *Ginger*, *Acme* | the party, under a relationship tag | Alice | default |
| *Google*, *ATT*, *Hilton*, *Facenook*, *Arca*, *PRIVO* | Alice's account | Alice | default |
| *Citibank* | the account, with a party as form topic | Alice, Citibank | default |
| *Birth Certificate*, *Drivers License*, *Passport*, *SSN*, *Things*, *RAV4*, *Boston*, *Paradise* | Alice's own record or possession | Alice | default |
| *Boston Hub Society*, *Chestnut Hill Village Association* | Alice's membership | Alice | default |
| *Marriage License* | the marriage | Alice, Dave | default |
| *Kyoto Trip 2027* | the trip | Alice, Dave | default |
| *Marcus Bell* | Marcus as a provider | Alice | default |
| *Sophia's Health*, *Jane Starostina*, *Appointment* | Sophia's health, provider, appointment | Sophia | Sophia's |
| *Honda*, *Ruth Alvarez* | Paula's car, Paula's provider | Paula | Paula's |
| *Medical*, *Untitled-1* | Ginger's health, care and feeding | Ginger | Ginger's |
| *Alice Walker* (Employees) | Alice's employment record | Acme, whose life an Organization-branch tag names | Acme's, the only candidate whose subject is Acme |

All thirty-four pods agree with the space they sit in.

## Where it is documented

- README.md, [The Placement Rules](../README.md#the-placement-rules): the factors, the definitions of matter and principal, the derivations and the procedure.
- example.md, [Placing Pods in Spaces](../example.md#placing-pods-in-spaces): the rules run on the multi-party pods.
- app-behavior.md [Pod Spaces](../app-behavior.md#pod-spaces) and assistant.md: pointers into the rules.
