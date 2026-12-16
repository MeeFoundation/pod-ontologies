# Emergency Plans Belong to Households

*Elepod pod categories — concept summary, 2026-12-15*

## The question

The first Emergency design gave each person one pod in their own space, its plan naming the one person it was for. But a household's emergency plan is shared: one person usually writes it and everyone in the household needs it. In the example, Dave would create the pod and share it with Alice and Sophia.

## What was decided

- **One `podcat:Emergency` pod per household**, shared with the people in it, or one per person living alone, in that person's space.
- **The plan is its form's own topic**, as a trip is its itinerary's: `emergency:forPerson`, the plan's topic property, is gone, and the plan covers its people with `emergency:covers`, each an `emergency:CoveredPerson` naming the `p:Person` (`emergency:person`) with their allergies and medical history (`med:allergy`, `med:medicalHistoryNote`, which carry no domain).
- **Each member contributes their own graph** to the one form tool, so each person claims the facts about their own health; whoever writes the household's part claims that.
- **The template drops `medshapes:MedicalHistoryShape`.** A medical history's patient must be its form's topic (TTL-11), which a household plan's cannot be.
- **The example's one copy made with a warning**: Alice copies her mother's phone number into a pod whose other members, Dave and Sophia, never received it.
- **Sophia joins a pod for the first time**, from her own instance; the Sophia Walker pod now says Alice has not shared it with her, rather than that she has no instance.

## Changes

- `other/emergency.ttl` 2.0.0 and `other/shacl/emergency-shacl.ttl`: `emergency:covers`, `emergency:CoveredPerson`, `emergency:person`, `:CoveredPersonShape`; `EmergencyPlanShape` requires nothing.
- `pod-category-templates.ttl`, `pod-categories.ttl`, `README.md`: the template, the Emergency and Legal descriptions, the Form Shapes row and index bullet.
- `other-ontologies.md`, `core-files.md`, `CLAUDE.md`, `example.md`: the ontology and the example.
- The Emergency pod: Dave's creation, three members, graphs 128–133; `example/images/emergency.png` is the fourteenth diagram (PNG-10's `DIAGRAM` and `KEYED`).
