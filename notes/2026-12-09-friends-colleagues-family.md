# Friends, Colleagues and Family

A relationship pod is tagged with what the party is to the user, and a party can be more than one thing. Three rules settle which relationship tags a person's pod carries.

- **Friends & Others and Colleagues overlap.** A colleague who has become a friend is one relationship pod carrying both `podcat:Others` and `podcat:Colleagues`, for as long as the two work together. Neither tag replaces the other, and the pod is never split in two.
- **Once a friend, always a friend.** When the work relationship ends, the Colleagues tag is removed and Friends & Others stays. `podcat:Former` is not used for this, since a qualifier marks the whole pod, and the friendship has not ended. A colleague who never became a friend keeps Colleagues as long as the professional relationship lasts, and carries Former when it ends.
- **Family takes precedence over friendship and work.** A relative's pod carries only Family tags (Immediate Family, Extended Family, In-Laws / Step-Family), even when the relative is also a friend or a colleague. The work connection is recorded in the pod's content and, if the user wants to gather it, by a user tag.

Category Rule 3 in CLAUDE.md ("every kind of pod has exactly one home") is about two concepts competing to name one fact. It now says so: where a party really is two things at once, the pod carries both tags and both descriptions say so; where one kind overrides another, both descriptions say which one wins.

## Changes

- `podcat:Others`, `podcat:Colleagues` and `podcat:Family`: descriptions in README.md and `pod-categories.ttl` state the three rules.
- README.md's relationship-pod bullet in the space-placement section allows more than one relationship tag.
- CLAUDE.md's Rule 3 distinguishes overlap from precedence.

## Example

No example data changes. The *Paula Arnold* pod, about Alice's mother who is also her Acme colleague, was already tagged `podcat:ImmediateFamily` alone, with the Acme connection carried by the #Acme user tag and graph 06. example.md now gives the reason as family taking precedence over work.
