# Personal Category Labels

*Elepod pod categories — concept summary, 2026-12-15*

## The question

An outside review of the Personal categories, made from README.md alone, found labels that repeat or read as identifiers, Finances concepts named for firms whose children are loans and policies, and household needs with no clear home. Which of its findings change the taxonomy now?

## What was decided

- **Every label is unique.** The ten Providers concepts are now Medical, Dental, Vision, Fitness, Nutrition, Mental Health, Physical Therapy, Home, Travel and Vehicle Providers; the six History concepts and the four health Insurance concepts carry their kind of care in the same way; and the pet's is Pet Insurance. A tag is drawn as `#<prefLabel>`, so a bare `#Providers` said nothing about which one it was. The Pet branch's Health, Medical, Things and Travel became Pet Health, Pet Medical, Pet Things and Pet Travel in the same way, matching their IRIs, so no two concepts in the scheme share a label.
- **Finances drops "Firms".** Banking & Payments, Investing, Lending & Credit, Insurance and Advisory now match their IRIs. Insurance holds one pod per policy (life, disability, umbrella), like Auto and Home Insurance beneath it and the health insurance concepts; the others still hold one pod per firm, lender or advisor. Their descriptions are written in household terms, without industry terms or brand names.
- **Label fixes.** ID Verification, Driver's Licenses, and Social Security Numbers. The `podcat:SSNs` IRI is kept, as an abbreviation of a plural label.
- **IRIs match labels.** `podcat:Others` is now `podcat:FriendsOthers`, matching "Friends & Others" as `podcat:InLawsStepFamily` matches "In-Laws / Step-Family". `podcat:VehiclesProviders` is now `podcat:VehicleProviders`, matching `podcat:HomeProviders`. Their template pods were renamed with them.
- **Home Providers names the people who maintain a home**: contractors, plumbers and electricians, cleaners, lawn care and snow removal, pest control, and home warranty companies.
- **Companies names online accounts and subscriptions**: an email or cloud storage account, a mobile phone plan, a software subscription, one pod per company with the account held there, its Service Account form being what the template already declares. It points streaming services to Sports & Entertainment and grocery and meal-delivery services to Food.

## Not adopted

- **Recording the kind of care inside a health pod instead of tagging it.** It would lose a search for every dental pod. Flattening Health & Wellness is a separate open item.
- **New concepts for a child's schools and activities, and for caring for a parent.** Pod spaces already answer these: a child's schooling is tagged Education in the child's space, and a parent's care goes in a space for that parent.

## Left open

In [open-items.md](open-items.md), under Pod categories: flattening Health & Wellness, a first-level tag menu, emergency information, and childcare and babysitters.

## Changes

- `pod-categories.ttl`: the labels and descriptions above; `podcat:FriendsOthers` and `podcat:VehicleProviders`.
- `pod-category-templates.ttl`: template labels follow the concepts; `ctpl:FriendsOthersTemplatePod` and `ctpl:VehicleProvidersTemplatePod`.
- `README.md`: Personal and Pet category labels and descriptions to match.
- `example.md`, `app-behavior.md`, `integrity.md`, `core-files.md`, `pod-databook.md`, `CLAUDE.md` and the Bob Johnson, Fred Flintstone and Pebbles Flintstone DataBooks: the renamed IRIs and labels.
- **Diagrams to redraw**: `finances.png` (`#Banking&Payments`); `gov-federal.png` (`#SocialSecurityNumbers`); `gov-state.png` (`#Driver'sLicenses`); `companies.png` (`#IDVerification`); `travel.png` (`#TravelProviders`); `medical.png` and `sophia.png` (the `#MedicalProviders` group header).
