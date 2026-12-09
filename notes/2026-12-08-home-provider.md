# Home Providers

*Elepod pod categories — concept summary, 2026-12-08*

## The question

A rental company, a water and sewer authority, an electricity or heating supplier and a trash hauler all serve the user's home, and a user filing them reaches for `podcat:Home` before `podcat:Companies`. The taxonomy already pointed that way — Companies' description excluded Home, and Home's mentioned utility accounts — but Home had no place for a provider as a pod of its own. Tagging one `#Home` applied `ctpl:HomeTemplatePod`, which declares a Residence form: the wrong tool for an account with a utility.

## What was decided

- **`podcat:HomeProvider` ("Provider") sits beneath `podcat:Home`**, as `podcat:VehiclesProvider` sits beneath `podcat:Vehicles` and `podcat:TravelProvider` beneath `podcat:Travel`. It holds the firms that serve a home, one pod per firm: landlords, property managers and rental companies; real estate brokers; electricity, gas, heating oil and propane; water and sewer; trash, recycling and sanitation; homeowners associations. Homeowners or renters insurance stays in `podcat:Insurance`, a mortgage in `podcat:LendingCredit`.
- **Its template declares a Service Account form**, `sashapes:ServiceAccountShape`, exactly as `ctpl:TravelProviderTemplatePod` does: what a user keeps about a home provider is chiefly the account held with it.
- **No concept per provider kind.** Electricity, heat, water and sewer, sanitation and rental would each carry the identical template, and a household has roughly one of each, so a tag per kind adds nothing a `#Provider` search does not already find. The kinds are named in the description, as Finances names firm types in prose. A user who wants them apart adds a user tag.
- **`podcat:Home` is the dwelling itself** — the residence, its address and dates, its leases and deeds — and its description now points to `podcat:HomeProvider` for the firms that serve it. A lease stays with the residence.
- **`podcat:Companies` names the three Provider concepts** as where home, travel and vehicle firms go, so "catch-all" means what is left after them.
- **The example is unchanged.** The Paradise pod keeps Alice's PG&E account as a second form beside the residence; a separate pod tagged `podcat:HomeProvider` would have received the same form from its template.

## Changes

| File | Change |
|---|---|
| `pod-categories.ttl` (3.8.0 → 3.9.0) | Adds `podcat:HomeProvider`; rewords `podcat:Home` and `podcat:Companies` |
| `pod-category-templates.ttl` (5.9.0 → 5.10.0) | Adds `ctpl:HomeProviderTemplatePod` |
| `README.md` | Personal Categories (Home, Provider, Companies); template counts corrected to the file's actual 155 templates, 22 declaring a tool; Form Shapes table's Service Account row |
| `example.md` | One sentence on the Paradise pod's PG&E form |
