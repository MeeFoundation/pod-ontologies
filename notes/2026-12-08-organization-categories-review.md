# Review of the Organization Categories

*Elepod pod categories — concept summary, 2026-12-08*

## The question

Do the `podcat:Organization` categories pass CLAUDE.md's three rules for category concepts — a category names a kind of pod; a concept earns its place by telling pods apart or by supplying a template; overlapping branches point to each other and agree on which one holds a pod? The Personal branch passed the same review with gaps filled ([2026-12-08-personal-categories-review.md](2026-12-08-personal-categories-review.md)). The Organization branch had more real faults.

## What was decided

- **The branch is one organization's life.** Its concepts tag pods in a pod space rooted at `podcat:Organization`, one space per organization, and a pod tagged with the bare top concept holds the organization's own profile. That life includes the user's own role: the user appears in the organization's space as one of its people, tagged Employees like anyone else who works there. A pod about the organization itself, in the user's own space, takes a Person-branch tag (Work, Groups, Companies).
- **All three branch introductions share one shape**: whose life the branch organizes and which pod spaces hold it; what the branch's own structure holds; and, for Organization and Pet, where a pod about that party goes in the user's own space. The Person introduction no longer defines the branch as "mostly non-employment-related", and each top concept's comment carries the same text.
- **Colleagues is removed.** It was defined by how formal a record is, not by what kind of person it is about, and every colleague is an employee. Employees takes them.
- **Direct Reports and Manager(s) sit beneath Employees**, since both are employees seen from the user's own position; a search for Employees now finds them.
- **Partners and Suppliers no longer mean the same thing.** Suppliers sell to the organization, landlords and utilities included; Partners work with it as peers — resellers, technology partners, joint ventures. Each points to the other.
- **Candidates** (beneath People (org)) holds job applicants and recruits, which had no home but the Others (org) catch-all.
- **Taxes (org)** (beneath Finances (org)) is the one home for the organization's tax filings, as Taxes is for a person's. Government (org) and Advisory (org) point to it.
- **KB is labeled Knowledge Base.** The IRI `podcat:KB` is unchanged.
- **Boundaries stated in prose**: Customers and Prospects (a prospect is retagged on conversion); Consultants and Advisors against Advisory (org); Projects (org) against Research and Development; Investing (org) holding both the firms that invest in the organization and those that invest its cash; Legal (org) and Government (org) given their actual scope.

## Changes

| File | Change |
|---|---|
| `pod-categories.ttl` (3.11.0 → 3.12.0) | Removes `podcat:Colleagues`; re-parents `podcat:DirectReports` and `podcat:Managers` to `podcat:Employees`; adds `podcat:Candidates` and `podcat:Taxes(org)`; relabels `podcat:KB`; rewords fourteen comments and all three top concepts' |
| `pod-category-templates.ttl` (5.12.0 → 5.13.0) | Removes the Colleagues template; adds Candidates and Taxes (org); relabels KB's |
| `README.md` | Organizational Categories to match; template counts now 144 in total, 122 declaring no tool |

## The rest of the Pod Categories section

A review of README's whole Pod Categories section followed, in the same change. Its introduction now states the three rules for category concepts as "What makes a category", says why symmetric categories matter (a shared pod's tags reach the joining member only as suggestions), and no longer claims every concept has starter content: most templates supply only the member baseline. Each branch introduction says what a pod tagged with its bare top concept holds. In the Pet branch, Care & Feeding is the instruction sheet a sitter is handed and points to Diet, Grooming and Exercise for the detail; Groomers and Veterinarians point back to Grooming and Vet Visits. README's TemplatePod section named `podcat:PetProfile`, a concept that does not exist; it now names `podcat:Pets`, whose template is `ctpl:PetProfileTemplatePod`.
