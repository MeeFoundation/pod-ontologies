# Former: a qualifier category

**Date:** 2026-12-09

## The problem

Being *former* applies to almost anything a user keeps a pod about: a home they have left, an employee who has gone, a consultant no longer engaged, a provider no longer used. The taxonomy had started answering this one category at a time — `podcat:Previous` beneath Home, `podcat:FormerEmployees` and `podcat:FormerConsultants` beneath Employees and Consultants — and would have needed a Former child, with an identical empty template, beneath every category where it mattered. That is the multiplication rule 2 of CLAUDE.md's Rules for Category Concepts forbids.

## The decision

Being no longer current is an orthogonal dimension, not a branch. It is modeled as one **qualifier** category:

- `podcat:Former` is a `skos:Concept` in `podcat:PodCategoryScheme` with **no `skos:broader`**, the one member of a new `skos:Collection`, `podcat:Qualifiers`. Membership in that collection is what marks a concept as a qualifier; no new property or class is minted.
- A member adds Former as one more `pod:categoryTag`, beside the pod's other category tags, which it never replaces. A former home is tagged `podcat:Home` and `podcat:Former`.
- The app shows Former as a sub-category of each of the pod's other tags, on demand — *Home > Former* — with nothing stored per category.
- Search needs nothing new: Home finds former homes too, Former finds every former pod, and a persistent view (already an AND query) of Home and Former finds former homes only.
- Former describes the whole pod; a pod cannot be former in one respect and current in another.

`podcat:Previous`, `podcat:FormerEmployees` and `podcat:FormerConsultants` are removed along with their templates. `ctpl:FormerTemplatePod` declares no tool, so TTL-6/TTL-7 need no exception. Templates now number 145.

## What a qualifier is exempt from

The rules that read a pod's category tags as saying what kind of thing it is pass over a qualifier:

- **TTL-9** — a qualifier need not reach the pod space's root; it is valid in a space of any root.
- **PNG-9 / PNG-1h** — it never sets the fill, and a pod tagged only with qualifiers is Custom.
- **PNG-1i** — it is never a group header and adds none; it appears only on the box's green line.

## Relation to recorded dates

A residence form records an end date, a fact the data models. Former is still the member's own marking, since most pods record no end date; where a form does record one that has passed, the app may suggest Former but never adds it unasked.

## Example

Alice's Boston pod changed from `podcat:Previous` to `podcat:Home` + `podcat:Former`. `example/images/home.png` is redrawn: the Boston box shows `#Home #Former` on its green line, with no group header.

## When Former applies

Former is for a pod about a **relationship or a standing thing that has ended** — a lost customer or prospect, an ended partnership, a supplier, advisor, director or financial firm no longer engaged, a candidate not hired. It is not for a pod whose own dates already make it past: a finished project, a meeting, an event, a tax year. The test lives in Former's own description; category descriptions mention Former only where it could be confused with retagging — Prospects (lost → Former, won → Customers), Candidates (not hired → Former, hired → Employees), Customers — or where its whole-pod scope could mislead: Direct Reports and Manager(s), whose tag is removed when a reporting line changes, Former being added only when the person leaves.

Among the Person categories, two descriptions say more. **Family**: a relative's or pet's pod never carries Former — a former spouse's pod is retagged (Immediate Family removed, Others or In-Laws / Step-Family added), and the pod of a relative or pet who has died stays as it is (a possible separate qualifier is in [open-items.md](open-items.md)); a pet given away or rehomed is the exception, its pod carrying Former. **Government**: a document surrendered or replaced before it expires carries Former; one that has simply expired needs nothing, its own expiry date saying so.

Among the Pet categories, **Medications** says a medicine the pet has stopped taking carries Former while a course that ran to its planned end needs nothing, and **Registration** follows Government: a license surrendered or transferred before it expires carries Former, an expired one needs nothing. Veterinarians, Insurance and the Care Providers need no wording, Former's own description covering them.
