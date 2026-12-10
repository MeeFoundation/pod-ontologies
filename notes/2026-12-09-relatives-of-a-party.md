# Relationships Live in Content, Not in Categories

*Elepod pod categories — concept summary, 2026-12-09*

## The question

A user has a friend, tagged Friends & Others, and a relationship of their own with the friend's son that really runs *through* the friend. A tree would put the son's pod under "friend > Immediate Family". Pods are a flat set, so the son's pod sits beside the friend's, and nothing in either pod's tag or placement says how the two are connected.

## What was decided

- **Categories are a blunt instrument by design.** The taxonomy is a small, consistent vocabulary for finding pods and supplying templates. A category tag says, in broad strokes, what a pod's party is *to the member who holds it*, and nothing more. It never models how people are related to one another.
- **Relationships live in the pod's content.** Friendship, kinship, working relationships, and every link among the other parties (a friend's son, a colleague's manager, a neighbor's spouse) are recorded in graphs: social network links (`p:hasSocialNetwork` with `BFO_0000115` members) and CCO's kinship properties. No category is ever added to express one. README's new "What categories don't do" paragraph (Pod Categories) says so, and CLAUDE.md's rule 2 echoes it.
- **A party's relatives belong to that party's pod.** If the user knows them only through the party, they are named in the party's pod. Once the user has a relationship of their own (having met and had an exchange), it is a separate pod in the default space, beside the party's. It is tagged with what that person is to the user (usually Friends & Others), never from Family, which names only the user's own relatives. It is no reason for a space for the party. This is a new bullet in README's Placing Pods in Spaces, plus a sentence in `podcat:Others`.
- **Party links.** The app derives a pod-to-pod link from those claims, the counterpart of space links. When a graph in pod A relates one of A's derived subjects to one of pod B's, both pods show "Open pod: ⟨name⟩". The link is computed on demand and never stored or shared (app-behavior.md's Party Links).
- **Diagrams may draw a relationship arrow.** It is a grey labeled arrow from the graph asserting the triple to the graph whose subject or form topic is its object (integrity.md's PNG-1).

## Worked example

The *Pebbles Flintstone* pod (pod-59) is in Alice's default space beside *Fred Flintstone*, tagged `podcat:Others`. Its member graph 116 is Alice's stub, and its hand-added Contact Info form (graph 117, topic `:Pebbles_Flintstone`) carries `:Pebbles_Flintstone cco:ont00001858 :Fred_Flintstone` (*is daughter of*). `friends-others.png` draws the new box with a "daughter of" arrow from [117] to [31].

## Changes

| File | Change |
|---|---|
| `README.md` | What categories don't do (Pod Categories); relatives bullet (Placing Pods in Spaces); `podcat:Others` sentence; pointer from Social Classes and Properties |
| `pod-categories.ttl` | `podcat:Others` comment, matching README |
| `app-behavior.md` | New Party Links section |
| `example.md` | "Bob and Fred" renamed "Bob, Fred and Pebbles"; new paragraph, table rows, counts thirty-four → thirty-five |
| `example/pod-spaces/Alice Walker (default)/Pebbles Flintstone/` | New pod-59, graphs 116 and 117 |
| `integrity.md` | PNG-1 relationship arrow; PNG-10 `DIAGRAM` row |
| `CLAUDE.md` | Rule 2 clause; Example Files rows for graphs 116 and 117 |
| `example/images/friends-others.png` | Pebbles box and arrow (drawn by the user) |
