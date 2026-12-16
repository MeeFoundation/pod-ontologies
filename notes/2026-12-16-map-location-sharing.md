# Map Location Sharing

*Elepod app behavior — concept summary, 2026-12-16*

## The question

Two families carpool their daughters to a weekly soccer match and want a map in their shared pod showing where each driver and each girl is, from an hour before the match until an hour after it. `pod:Map` has no data format yet, so what can be said about live positions without settling one?

## What was decided

- **Behavior only, no new terms.** `pod:Map` and `pod:Calendar` stay bare classes. app-behavior.md's new Map Area section states how live positions behave, and the format questions go in open-items.md.
- **Each member shares only their own position**, from their own device through their own instance, opted into pod by pod and off by default. No member can turn it on for another, an owner or a parent included, so a child on the map needs an instance of their own.
- **Positions are sent only inside sharing windows.** A window is part of the map, shared and editable by any member: either a fixed span or a lead and lag around each entry of a calendar tool in the same pod. Outside every window nothing is sent, whatever a member's own setting.
- **Positions are not kept.** Only each member's latest position is held, and it is deleted from every copy when the window closes, so no member accumulates another's location history. Places members put on the map are ordinary shared content and stay.
- **A carpool to a child's games or practices is tagged `podcat:SportsEntertainment`**, in the child's pod space. Its matter is an arrangement, its principals the riders, and the parents who drive are stewards.

## Changes

- `app-behavior.md`: the Map Area section.
- `pod-categories.ttl`, `README.md`: the `podcat:SportsEntertainment` description.
- `pod-databook.md`: calendar and map `pod.tool` entries appear in the example pods.
- `notes/open-items.md`: the map's and calendar's open format questions.
- The example: the Soccer Carpool pod in Alice's space for Sophia (graphs 138–142, tools 49 and 50). Pebbles now has an instance of her own, and is a member of that pod alone.
