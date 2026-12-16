# Map Location Sharing

*Elepod pod ontology and app behavior — concept summary, 2026-12-16*

## The question

Two families carpool their daughters to a weekly soccer match and want a map in their shared pod showing where each driver and each girl is, from an hour before the match until an hour after it. Where does a member's choice to share live, where does the position go in the triples, and how is it kept from becoming a location history?

## What was decided

- **Sharing is a connector, `pod:Location`.** A connector is already the per-member, secret link from a member's own copy of a pod to a capability on their own device. Adding it is how a member turns sharing on in a pod, and removing it turns sharing off. No member can add one for another, an owner or a parent included, so a child on the map needs an instance of their own.
- **Each position goes in the member's own map graph.** `pod:MapGraph` is a third `pod:CGraph` leaf, beside `pod:MemberGraph` and `pod:FormGraph`, linked by `pod:mapGraph` from a `pod:Map`: one per member who shares, claimed by that member. It is not the member graph, which is the member's lasting entry, shaped by Contact Info and exported to address books; and it is not a form graph, which hangs off a form and has a topic.
- **A position is a GeoSPARQL point.** `pod:livePosition` links the member to a `pod:Position` (`rdfs:subClassOf geo:Geometry`) carrying `geo:asWKT`, `pod:observedAt` and an optional `pod:positionAccuracy`. GeoSPARQL is referenced by name. integrity.md's TTL-13 checks that a map graph holds only its own claimant's position.
- **Positions are sent only inside sharing windows**, set on the map and shared by every member: `pod:windowCalendar` names a calendar tool of the same pod, and `pod:windowLead`/`pod:windowLag` say how long before and after each entry the window opens and closes. Outside every window the connector sends nothing.
- **Positions are not kept.** The connector replaces a position at each fix and deletes it when the window closes. Since each position is the member's own claim, that is the ordinary "delete own claim" permission, and no member deletes another's.
- **A carpool to a child's games or practices is tagged `podcat:SportsEntertainment`**, in the child's pod space. Its matter is an arrangement, its principals the riders, and the parents who drive are stewards.
- **Still open**: a place a member puts on the map, a window over a fixed span of time, and a window following only some of a calendar's entries (`notes/open-items.md`).

## Changes

- `pod.ttl`: `pod:Location`, `pod:MapGraph`, `pod:mapGraph`, the three window properties, `pod:Position`, `pod:livePosition`, `pod:observedAt`, `pod:positionAccuracy`.
- `shacl/pod-shacl.ttl`: map and connector constraints on `:LiveToolShape`, `:LiveConnectorShape` and `:DeclaredToolShape`; `:MapGraphShape`, `:PositionShape`, `:LivePositionHolderShape`.
- `helpers/databook_graphs.py`: map graphs, the `window:` mapping and the `location` connector type.
- `integrity.md`: YAML-2, YAML-8, the new TTL-13, and the diagram specs PNG-3, PNG-4, PNG-7 and PNG-10.
- `README.md`: Tools (Live Positions), Connectors, Graphs, and the `podcat:SportsEntertainment` description, matching `pod-categories.ttl`.
- `app-behavior.md`: Map Area and Location. `pod-databook.md`: the `pod.tool` `graph`/`window` keys and the `location` connector type.
- The example: the Soccer Carpool pod in Alice's space for Sophia, with member graphs 138–142, map graphs 143–147, tools 49 and 50, and Alice's Location connector. Pebbles has an instance of her own, and is a member of that pod alone.
- Diagrams to redraw: `images/pod-ontology/tool.png`, `images/pod-ontology/graph.png` and `example/images/sophia.png`, now split into `sophia-1.png` and `sophia-2.png`.
