# The Assistant and User Tags

*Elepod pod ontology — concept summary, 2026-12-13*

## The question

The Assistant can search by the user's own user tags and sees them on each pod it reads. No action or plan step let it add or remove one, though the user can do both by hand, and "whatever the user could do by hand" is the bound the Assistant works within. This was open item Assistant #5.

## What was decided

**A user-tag change is direct, not a plan.** A user tag is secret. It is never sent to another member, not even as a suggestion when a pod is shared, and it adds no tool. The Assistant therefore changes one the way it edits the meta note: through a new direct action, `edit_user_tags`, which posts a saved notice and an activity-log entry the user can undo. The app refuses the action for a category tag or a module tag.

**A category tag still takes a plan.** A category tag is secret too, but adding one can give the pod a tool that every member receives (Lazy Instantiation). assistant.md now states that reason beside the rule.

**Only when the user asks.** User tags are the user's own vocabulary, not the app's. The Assistant adds or removes one only when the user asks and names the tag, and never suggests one of its own. This extends the existing rule that a user tag is only for a grouping no form holds.

**Plans carry user tags too.** Add-user-tag and remove-user-tag steps join the plan steps, so a plan that, say, merges two pods can carry the user's tags across. The card shows no "will see this" line for either.

## Files changed

- `assistant.md`: Overview, Claims and Requests, How a Turn Is Applied, Actions and Results, the instructions text (What you are given, Recording what the user tells you, Doing what the user asks), Principles, Direct Actions (`edit_user_tags`, `undo`), Plan Steps
- `notes/open-items.md`: Assistant #5 removed, and the remaining Assistant items renumbered
