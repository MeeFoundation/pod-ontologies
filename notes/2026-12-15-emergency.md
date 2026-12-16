# Emergency

*Elepod pod categories — concept summary, 2026-12-15*

## The question

Emergency information had no home: whom to call, what the household does, and what responders need to know. Most of it is already held by other pods — a contact's number in their own pod, a doctor under Primary Care Physicians, a health care proxy under Legal, allergies and conditions in medical records. Should it be a category, a form, or an app feature that gathers what the other pods hold?

## What was decided

- **One category, `podcat:Emergency`, a fourteenth Person area**, placed after Health. In a crisis it is the first place anyone looks, so it sits on the short list a person scans first rather than a level down. One pod per person, in that person's pod space, so a child's or an aging parent's emergency information sits in their space.
- **It holds its own copies.** Duplicating what other pods hold is acceptable: when the user edits a value they copied, the app shows every other copy and offers to update them all. Keeping everything in one place matters more in an emergency than avoiding the copies.
- **A new form, `emergency:EmergencyPlan`**, in a new `other/emergency.ttl` (a record a person has, so rule 1 of Where a New Term Goes): the person it is for (`emergency:forPerson`, the form's topic property), contacts, meeting places, an evacuation plan, and the utility shutoffs. Each contact is an `emergency:EmergencyContact`, a `mention:PersonMention` with a free-text relationship, phone numbers and a priority, so a contact need not have a pod of their own.
- **What responders need to know reuses `med:MedicalHistory`**: the template's one form tool carries `emergencyshapes:EmergencyPlanShape` and `medshapes:MedicalHistoryShape`. The Care Summary was rejected because it requires an insurer and a policy number.
- **Medical and Legal point to Emergency**, and Emergency to them: the records themselves and the proxy agreement stay where they are.

## Changes

- New: `other/emergency.ttl`, `other/shacl/emergency-shacl.ttl`.
- `pod-categories.ttl`, `pod-category-templates.ttl`: the concept, its template, and the Medical and Legal pointers.
- `README.md`: the area, the index sub-bullet and shorthand, the Form Shapes row, the area count (fourteen) and the template count (133).
- `other-ontologies.md`: the Emergency Ontology section.
- `CLAUDE.md`: rule 5's list, the `other/` file lists and the `emergency:` prefix rule.
- `core-files.md`, both catalogs, `helpers/validate.py`, `helpers/databook_graphs.py`, `helpers/terms-used.py`, `integrity.md`'s prefix table.
- `open-items.md`: the emergency item, the last Pod categories item, is settled and removed.
- The example carries no emergency plan, and no diagram changes.
