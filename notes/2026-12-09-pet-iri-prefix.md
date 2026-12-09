# One Prefix for the Pet Concepts' IRIs

*Elepod pod categories — concept summary, 2026-12-09*

## The question

Four of the Pet branch's concepts had IRIs beginning `Pets…` — `podcat:PetsMedical`, `podcat:PetsVeterinarians`, `podcat:PetsDevices`, `podcat:PetsCareAndFeeding` — while the other nineteen begin `Pet…`. Users never see an IRI, since the UI shows each concept's `skos:prefLabel`, but developers do: no one could predict which prefix a Pet concept used, and the near-identical `PetsMedical` and `PetMedications` had already led to two templates carrying each other's names.

## What was decided

- **Every Pet concept's IRI begins `Pet…`**: `podcat:PetMedical`, `podcat:PetVeterinarians`, `podcat:PetDevices` and `podcat:PetCareAndFeeding`. Their templates follow (`ctpl:PetMedicalTemplatePod` and the rest), as does the care-instructions shape, now `petshapes:PetCareAndFeedingShape`.
- **`podcat:Pets` keeps its plural.** It is a Person-branch concept, the pets in the user's family beside Immediate Family, and its name is right as it stands; a `Pets…` prefix on a Pet-branch concept wrongly suggested it sat beneath it.
- **No labels change**, so no tag in any diagram changes.
- **Renamed now because it is cheapest now.** An IRI is an identifier: once real pods carry one, renaming it takes a migration. Today only the example pods use these.

## Changes

| File | Change |
|---|---|
| `pod-categories.ttl` (3.13.0 → 3.14.0) | Four concepts renamed, and their narrower concepts' `skos:broader` |
| `pod-category-templates.ttl` (5.14.0 → 5.15.0) | Four templates renamed |
| `other/shacl/pets-shacl.ttl` (1.10.0 → 1.11.0) | `PetsCareAndFeedingShape` → `PetCareAndFeedingShape` |
| `example/pod-spaces/Ginger/Untitled-1/Untitled-1.databook.md` | Its category tag and graph 60's shape; graph 60's diagram redrawn |
| `README.md`, `example.md`, `other-ontologies.md`, `integrity.md`, `core-files.md`, `pod.ttl`, `helpers/validate.py`, `.claude/commands/sync-form-types.md` | References updated; `core-files.md`'s stale template counts corrected to 144 |
| `notes/open-items.md` | The Pet prefix item removed |
