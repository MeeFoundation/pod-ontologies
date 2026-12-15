# Person Areas

*Elepod pod categories — concept summary, 2026-12-15*

## The question

The `podcat:Person` branch had 20 concepts directly beneath the top concept and 86 in all, 33 of them under Health & Wellness. An outside review ([2026-12-15-personal-categories-labels.md](2026-12-15-personal-categories-labels.md)) found it too long to scan when choosing a tag by hand, and proposed about ten plain-language areas. Should the areas be part of the taxonomy or only a menu over it, how many should there be, and how far should Health & Wellness shrink?

## What was decided

- **The areas are real concepts.** Every concept directly beneath `podcat:Person` is an area, so a search on an area finds every pod beneath it, and the diagrams' group headers follow the areas. A menu kept apart from the scheme would have been a second structure to keep in step.
- **Thirteen areas**: Family, Friends & Community, Health & Wellness, Money, Home & Belongings, Vehicles, Work, Education, IDs & Legal, Occasions, Travel, Interests and Companies. The review's pairings of Occasions with Travel and of Work with Education were the weakest, and were split; past fourteen or so, the list would no longer fit in one look.
- **Four new concepts**: Friends & Community (Friends & Others, Groups), Home & Belongings (Homes, Things), IDs & Legal (Government, Legal) and Interests (Food, Sports & Entertainment, Information, Personality). Projects moves beneath Work.
- **Finances is renamed Money**, IRI and label, matching the plain-language areas. Organization's Finances (org) is unchanged.
- **Companies is an area of its own**, keeping ID Verification, since an identity verifier is a firm.
- **A strict tree.** No concept has two broader concepts, so every kind of pod keeps one home; where areas meet, as Mortgages and Homes do, the descriptions point to each other.
- **A fifth category rule**: the Person branch has a small, fixed set of areas, and a new concept goes beneath one of them. Organization and Pet have no such set.
- **Health & Wellness drops from 33 concepts to 13.** Medical keeps History, Insurance, Providers (with Primary Care Physicians) and Appointments, which carry its forms; Appointments moves from beneath Providers to beneath Medical, since an appointment is not a provider. Dental, Vision, Mental Health, Physical Therapy, Nutrition and Fitness become leaves whose descriptions name what one pod holds. Mental health coverage within a medical plan goes under Medical Insurance. Twenty concepts and their templates are removed; no example pod used them.

The Person branch now has 70 concepts.

## Changes

- `pod-categories.ttl`, `pod-category-templates.ttl`: the four areas and their templates, the moves, the twenty removals, Money, and the rewritten health descriptions. The scheme's illustration of `skos:broader` as topical now uses Vehicles, which stays directly beneath Person.
- `README.md`: Personal Categories rebuilt as thirteen areas; the fourth rule in "What makes a category".
- `CLAUDE.md`: rule 5 of the Rules for Category Concepts.
- `integrity.md`: PNG-1i's header examples.
- `open-items.md`: the Health & Wellness and tag-menu items are settled and removed.
- **Diagrams to redraw**: `pod-categories.png`, `finances.png`, `home.png`, `friends-others.png`, `groups.png`, `gov-federal.png`, `gov-state.png` and `sophia.png`.
