# Review of the Personal Categories

*Elepod pod categories — concept summary, 2026-12-08*

## The question

Are the `podcat:Person` categories complete and consistent with one another? Three tests were applied to every concept: a category names a kind of pod, not one individual; a concept earns its place by telling pods apart or by supplying a template; and where two branches overlap, each points to the other and they agree about which one holds a given pod. The same tests earlier added `podcat:HomeProvider` and removed the per-holiday concepts (see [2026-12-08-home-provider.md](2026-12-08-home-provider.md) and [2026-12-08-holidays.md](2026-12-08-holidays.md)).

## What was decided

- **Nothing merged or deleted.** The branch is sound; the changes fill gaps and settle overlaps.
- **Taxes** (`podcat:Taxes`, beneath Finances) is the one place for tax returns and records, one pod per tax year, property tax included. Government no longer claims tax records, and Advisory points to Taxes for the returns its accountants prepare.
- **Mortgages** (beneath Lending & Credit) and **Home Insurance** (beneath Insurance Firms) give the home the same loan and policy concepts the car already had in Auto Loans and Auto Insurance. Home Provider now points to them.
- **Local** (beneath Government) covers city, county and town matters beside Federal and State.
- **Health insurance belongs to Health & Wellness.** Insurance Firms now covers life and property-and-casualty insurers and points to the four health insurance concepts, so a health policy has one home.
- **Health & Wellness describes what its own form holds** — physical characteristics — and no longer lists identity attributes (ethnicity, gender, age) or the content of its narrower categories. Medical now names pharmacies, and each Provider concept says it holds the appointments made with that provider.
- **Overlaps resolved in prose**: Things is personal possessions, not the home or vehicles; Advisory holds the advisor, Legal the will or trust; Legal names lawyers; Food takes grocery and meal-delivery services, which Companies already sent it; Work says an employer is a pod tagged Work in the default space.
- **Left open** in [open-items.md](open-items.md): IdVerification's label and a concept for medical specialists.

## Changes

| File | Change |
|---|---|
| `pod-categories.ttl` (3.10.0 → 3.11.0) | Adds `podcat:Taxes`, `podcat:Mortgages`, `podcat:HomeInsurance`, `podcat:Local`; rewords sixteen Personal concepts' comments |
| `pod-category-templates.ttl` (5.11.0 → 5.12.0) | Adds their four templates, none declaring a tool |
| `README.md` | Personal Categories to match; template counts now 143 in total, 121 declaring no tool |
| `notes/open-items.md` | New Pod categories section |
