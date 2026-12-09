# Review of the Pet Categories

*Elepod pod categories — concept summary, 2026-12-08*

## The question

Do the `podcat:Pet` categories pass CLAUDE.md's three rules for category concepts, as the Personal and Organization branches were made to ([2026-12-08-personal-categories-review.md](2026-12-08-personal-categories-review.md), [2026-12-08-organization-categories-review.md](2026-12-08-organization-categories-review.md))? Every Pet concept names a kind of pod, so rule 1 holds throughout. The faults were a template on the wrong concept (rule 2) and overlaps that pointed only one way, or not at all (rule 3).

## What was decided

- **The medication record form belongs to Medications, not Medical.** Medical covers a pet's whole medical care — veterinarians, visits, vaccinations, devices — yet its template declared the medication record form, while a pod tagged Medications got none. The form now comes with `podcat:PetMedications`, and `podcat:PetsMedical` declares no tool. The two templates had each other's names; they are now `ctpl:PetsMedicalTemplatePod` and `ctpl:PetMedicationsTemplatePod`.
- **The example follows.** Ginger's *Medical* pod, whose form records his medications, is tagged `podcat:PetMedications`, the tag Paula is offered and accepts when she joins it. A search for Medical or Health still finds it. Its name stays *Medical*.
- **Every Pet overlap now points both ways**: Veterinarians and Vet Visits; Veterinarians and Care Providers; Devices and Things; Travel and Boarding; Travel and Vaccinations, for the certificates travel requires. Care & Feeding, Grooming and Groomers were settled in the section review earlier the same day.
- **Pet insurance has one home.** The Person branch's Insurance Firms now sends a pet's coverage to `podcat:PetInsurance`, in that pet's own space, as it sends a person's health coverage to Health & Wellness.
- **Nothing added or removed.** End-of-life care was considered and left out: it is rare enough that a pod about it can carry Health or no tag at all.

## Changes

| File | Change |
|---|---|
| `pod-category-templates.ttl` (5.13.0 → 5.14.0) | Medication form moved from the Medical template to the Medications template; both templates renamed |
| `pod-categories.ttl` (3.12.0 → 3.13.0) | Comments of Veterinarians, Vet Visits, Medications, Devices, Things, Boarding, Travel, and the Person branch's Insurance Firms |
| `other/pets.ttl` (1.15.0 → 1.16.0) | `pets:PetMedicationRecord`'s comment names `podcat:PetMedications`' template |
| `example/pod-spaces/Ginger/Medical/Medical.databook.md` | Category tag `podcat:PetMedications` |
| `example.md`, `app-behavior.md`, `integrity.md` | References to the Medical pod's tag; Form Shapes table row in `README.md` |
| `example/images/pets.png` | Needs redrawing by hand: the *Medical* box's green tag becomes `#Medications`, under the headers `#Health > #Medical` |
