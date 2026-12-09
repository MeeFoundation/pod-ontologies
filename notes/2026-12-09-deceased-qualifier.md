# Deceased: a second qualifier

**Date:** 2026-12-09

## The problem

`podcat:Former` does not fit a relative or pet who has died: death is not a relationship ending, and "former mother" reads wrongly. The Family description had said such a pod simply stays as it is, which left no way to find these pods. Nothing in the ontologies models a date of death (`persona.ttl` excludes JSContact's `death` anniversary kind; `other/pets.ttl` has none), so a property search cannot do it either, and a tag is the right tool.

## The decision

`podcat:Deceased` (prefLabel "Deceased") is the second member of `podcat:Qualifiers`: a `skos:Concept` with no `skos:broader`, its template `ctpl:DeceasedTemplatePod` declaring no tool. Every rule already written for qualifiers applies unchanged, so no check, script or shape changed.

- **Which pod:** only the pod about the one who died — a relative's, a friend's, a pet's own pod (Pets in the user's space, or the pet's profile pod in its own space) — never every pod about their life. Pods in a deceased parent's space keep their tags; as each relationship ends, Former applies under its own test.
- **Never on `:Self`:** what becomes of a user's own pods after death is an estate question for the app, not a tag.
- **Not for organizations:** a closed company is Former.
- **Exclusive with Former:** a pod carries one or the other, Deceased taking precedence (a rehomed pet that later dies).
- **App behavior:** added only by the member, never inferred or suggested; it changes nothing else about how the app treats the pod.

Family's description now says a deceased relative's or pet's pod carries Deceased; Former's says it is never used for a death. Templates now number 146. Open item 3 in `open-items.md` is closed.
