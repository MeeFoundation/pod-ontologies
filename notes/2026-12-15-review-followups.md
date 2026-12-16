# Review follow-ups: Health, Hobbies & Topics, and the household gaps

*Elepod pod categories — concept summary, 2026-12-15*

## The question

A second pass over the outside review of the Personal categories found five things still open beyond emergency information: the Health & Wellness area's name, the vague "Information" label, children's school and activities, a baby on the way, and appliances and home renovations.

## What was decided

- **Health & Wellness is now Health** (`podcat:Health`), and its form is `pshapes:HealthShape`. In everyday speech "health" already covers fitness, nutrition and mental health, and the description now says so.
- **Information is now Hobbies & Topics** (`podcat:HobbiesTopics`): one pod per hobby or topic that interests or inspires you, with the articles, links, documents and images collected about it.
- **Children's school and activities.** Education now says that a child's school, tutoring and lessons are tagged there, in the child's pod space. Sports & Entertainment says that a team, league or club you or your child play in is tagged there, in the player's space. Each points to the other.
- **A baby on the way** is tagged Immediate Family before birth, in a pod space of their own like any child; prenatal care is tagged Medical in the expecting parent's space.
- **Appliances and renovations.** Things now names appliances and their receipts, manuals and warranties, and points to Home Providers for a home warranty company. Homes now holds the renovations and improvements made to a home, and Projects, now said to be work projects, points to it.

## A validator fix

The Specialist form's required specialty made `helpers/validate.py`'s pod pass report 40 violations: that pass loads all of `shacl/persona-shacl.ttl`, so every form shape in it fired on every `p:Person` in every pod. The pod pass now deactivates every shape a template names as a `pod:formShape` or `pod:memberShape`, leaving those to the template pass, which checks each graph against its own form. The template pass's shape table now lists `SpecialistShape`.

## Changes

- `pod-categories.ttl`, `pod-category-templates.ttl`: the renames and the descriptions.
- `shacl/persona-shacl.ttl`: `:HealthShape`.
- `README.md`, `CLAUDE.md`, `example.md`, `app-behavior.md`, `integrity.md`, `core-files.md`, `other-ontologies.md`, `pod-databook.md`, `other/sources.ttl`, `persona-ext/shacl/directory-profile-shacl.ttl`: the new names.
- The *Sophia's Health* pod: its tag and its graph 17's shape.
- `helpers/validate.py`: the pod-pass fix.
- `sophia.png` needs its `#Health&Wellness` header redrawn as `#Health`.
