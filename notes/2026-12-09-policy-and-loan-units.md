# What One Policy or Loan Pod Holds

*Elepod pod categories — concept summary, 2026-12-09*

## The question

`podcat:AutoInsurance` described "a car insurance policy" and pointed to "the vehicle it insures", as though a policy covered one vehicle. Many cover several, and the same assumption ran through Home Insurance, Auto Loans, Mortgages, Pet Insurance, the four health insurance concepts and Home Provider.

## What was decided

- **A description names the unit one pod holds and never assumes how many things it covers.** A policy pod is the policy, a loan pod the loan, a provider pod the firm — however many vehicles, homes, people or pets it covers or serves. Each affected description now says "one pod per ⟨unit⟩ however many ⟨things⟩ it covers", and points to *each* covered thing's own pod. The rule joins rule 1 in CLAUDE.md's Rules for Category Concepts and README's What makes a category.
- **A policy spanning two kinds of thing carries both tags.** A bundled home-and-auto policy is tagged Home Insurance and Auto Insurance; a pod may carry any number of category tags.
- **Placement needs no change.** The Placement Rules already handle a matter with several principals: a family health plan sits in the user's default space, and a policy covering several pets, none of them the user, sits in the one of their spaces the user picks. Pet Insurance now says so.
- **The health insurance concepts name the insurer, not a "provider"**, so they no longer collide with the Provider concepts beside them. Mortgages now covers refinances and home equity loans as well as purchase loans.
- **Units already right were left alone**: a vehicle, a tax year, an employee, a trip, a firm.

## Changes

| File | Change |
|---|---|
| `pod-categories.ttl` (3.14.0 → 3.15.0) | Comments of Auto Insurance, Home Insurance, Auto Loans, Mortgages, Medical/Dental/Vision/Mental Health Insurance, Pet Insurance and Home Provider |
| `README.md` | The same eleven descriptions; the rule added to What makes a category |
| `CLAUDE.md` | The rule added to rule 1 of Rules for Category Concepts |
