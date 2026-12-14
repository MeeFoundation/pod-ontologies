# The Assistant and Member Forms

*Elepod pod ontology — concept summary, 2026-12-13*

## The question

README's Terminology already defined the **member form**: a built-in form about one of the pod's members, one per member, holding one entry per claimant. The Assistant's instructions never mentioned one. `read_pod` presented "each form", `record_value` wrote to "the user's own entry in a form", and the recording rule looked only at forms the pod carries. A member form has no tool id and no name. In a role-play session, the Assistant had no way to cite Alice's Relatives value in the Sophia Walker pod, so it invented a "Family form". Two open items followed from that: how to name a value in a member entry (Assistant #3), and whether the Assistant may write into one (Assistant #5).

Part of #3 had already been resolved: it also asked how to label a value that the entry's shape does not name. TTL-10 now requires every value in a graph to be a field of that graph's form, and Contact Info has gained Relatives and People they know, so the case no longer arises.

## What was decided

**A member form is named for its member.** The user's own is **Your member form**, and another member's is **⟨member⟩'s member form**. The app uses these names in its Member Forms area, and the Assistant uses them wherever it says where a value is: in a saved notice, a plan card, or an answer whose source the user asked for. Examples: "Saved to Sophia Walker › Your member form › Relatives" and "Kyoto Trip 2027 › Dave's member form › Phone". An ordinary form is named by its form type.

**A fact about a member goes in that member's member form.** A fact about the user goes in their own entry in Your member form. A fact about another member goes in the user's entry in that member's member form. Only a party outside the pod, or a thing, is the topic of a form. This matches the Terminology rule that only a member can be the topic of a member form, and the app's behavior when a form's topic later joins the pod.

**Member forms follow the same recording rules as any form.** The Assistant records directly when no other member will see the change, which in practice means a one-member pod. Otherwise it proposes a plan whose card says who will see it. A draft works in a member form exactly as in a form.

**Actions address member forms.** `read_pod` returns each member form with an id the app gives it for the turn, since a member form has no tool id. `record_value`, `edit_draft`, and the set-value, add-value, remove-value and publish-draft plan steps all take a member form or a form. The add-form step never takes a member of the pod as the form's topic.

## Files changed

- `assistant.md`: Claims (the recording condition, routing, and naming), How a Turn Is Applied, Each Turn's Context, Drafts, Direct Actions, Plan Steps, and the instructions text (What you are given, Recording what the user tells you)
- `README.md`: Terminology, where the app names a member form for its member
- `notes/open-items.md`: Assistant #3 and #5 removed and the remaining Assistant items renumbered; #3 (relationship facts) now refers to the user's own member form
