# Elepod and the Assistant

*Elepod pod ontology: concept summary, 2026-11-28*

## The concept

- **The app is Elepod.** Every mention of the app's name uses it.
- **The user's AI agent is the Assistant.** One name, always capitalized, covers both what it is (an AI agent acting for one user) and what the user calls it. The class is `s:Assistant`; its rules are the **Assistant Control Rules** (ACRs).
- **Its documentation is `assistant.md`.** Everything about the Assistant lives there, as before.

## What changed in the repo

- `personal-agent.md` → `assistant.md`; `notes/2026-11-28-telli-actions.md` → `notes/2026-11-28-assistant-actions.md`.
- `service.ttl`: `service:PersonalAgent` → `service:Assistant` (label "Assistant"); `shacl/service-shacl.ttl`: `:PersonalAgentShape` → `:AssistantShape`; `helpers/draw.py` label and style table.
- Instruction-template markers: `{{PACRS}}` → `{{ACRS}}`, `{{TELLI_MEMORY}}` → `{{ASSISTANT_MEMORY}}`; anchors `#telli-*`/`#personal-agent-*` → `#assistant-*`, `#tellipod-ontologies` → `#elepod-ontologies`.
- Every `.md`, `.ttl`, dated note, and the two PRIVO credential attachments; versions bumped on the changed ontologies and shapes.

## Verification

- No remaining `Tellipod`, `Telli`, `personal agent`, `PersonalAgent` or `PACR` outside `project_files/`.
- All changed `.ttl` files parse; `helpers/validate.py`: 0 violations; FS-7 passes; every link into `assistant.md` resolves.
