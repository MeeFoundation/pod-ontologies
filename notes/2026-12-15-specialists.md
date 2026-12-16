# Specialists

*Elepod pod categories — concept summary, 2026-12-15*

## The question

A specialist — a cardiologist, dermatologist or allergist — could be tagged only Medical Providers, which brings no form, while a primary care physician's tag brings one holding the physician's specialty with their contact information. Do specialists earn a concept of their own?

## What was decided

- **`podcat:Specialists`, beneath Medical Providers beside Primary Care Physicians**, one pod per specialist. It passes rule 2 both ways: people often see several specialists, which a search on Medical Providers would lump together with clinics and hospitals, and its template supplies a form Medical Providers does not.
- **A form of its own, `pshapes:SpecialistShape`**, declared with Contact Info as the Primary Care Physician form is. It records `p:specialty` like `pshapes:PrimaryCarePhysicianShape` does, but requires it, since a specialist is defined by their specialty, where for a primary care physician it is optional.
- **Medical Providers now holds practices and institutions** — a clinic, a hospital, an urgent care center — and points to Primary Care Physicians and Specialists for individual physicians; both physician concepts point back.
- **The emergency-information open item now records** that duplicating information into one Emergency pod is not the objection it seemed, since the app offers to update every copy when the user edits one.

## Changes

- `pod-categories.ttl`, `pod-category-templates.ttl`: the concept and its template; the Medical Providers and Primary Care Physicians descriptions.
- `shacl/persona-shacl.ttl`: `:SpecialistShape`.
- `README.md`: the descriptions, the shape's entry, the Form Shapes table, and the template count, now 135.
- `core-files.md`: the shape and the template count.
- `open-items.md`: the specialists item is settled and removed.
- No diagram changes: no example pod is tagged Specialists.
