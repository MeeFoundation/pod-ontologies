# No Current Pod

*Elepod pod ontology: concept summary, 2026-11-28*

## The problem

The Assistant worked on a **current pod**: the pod the user was interacting with. But the Assistant chat is a UI widget of its own, apart from the UI in which the user sees and edits their spaces and pods, so nothing singles out one pod for the Assistant.

## The concept

- **No current pod.** The Assistant works across all of the user's pods. Each turn starts with no pod content.
- **Find, then read.** `search_pods` (by name, category tag, space or property) and `read_pod` are first-release actions. Every action and plan step names its pod by id, and every answer and saved notice names the pod.
- **Spaces on every turn.** The Assistant instructions list the user's spaces (`{{SPACES}}`), replacing `{{CURRENT_POD}}`.
- **Cross-pod rule.** Anything the Assistant read in one pod is written into another only by a step of a plan the user confirms. Direct recording takes only a claim the user stated, into an existing pod, where no other member sees it and nothing is overwritten.
- **Still withheld in the first release:** creating pods and spaces, moving a pod to another space, pod chats.

## Decisions

- Isolation between pods moved from reading (one pod per turn, chat turns stamped by pod) to writing (plan-gated copying). The per-message pod stamp and chat dividers are gone.
- The space picker's "current pod space" in the pod UI is a different concept and stays.

## What changed in the repo

- `assistant.md`: Overview, Assistant Experience, What the User Types, Plans, Each Turn's Context, Coaching and Auto-Filing, Lifelong Conversation, Memory, the instructions text, Actions (new `search_pods`/`read_pod` rows; `record_value`, `edit_meta_note`, `read_attachment` take a pod), Plan Steps, Characteristics, ACRs.
- `notes/open-items.md`: the Assistant's access to spaces is settled; the remaining proactive-mode question is reworded.
