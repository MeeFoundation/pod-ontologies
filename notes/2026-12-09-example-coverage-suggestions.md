# Suggestions: Raising example.md's Coverage of README Concepts

README.md describes a number of concepts that the Alice Walker example (example.md and the DataBooks under `example/pod-spaces/`) never shows. Each suggestion below names a gap and proposes a concrete pod, graph or walk-through that would cover it. They are in rough priority order. A gap counts as unillustrated when its term has no hit in example.md or in any example DataBook, or only appears in prose pointing back to README.

## High priority: the Friends & Others, Colleagues and Contacts rules

1. **A Colleagues pod.** Every coworker pod in the example is about Paula, who is family, so Family wins and no pod is tagged `podcat:Colleagues`. Colleagues holds only the work people whom none of Alice's organization spaces holds, and Alice keeps a space for Acme, so a coworker at Acme would belong there, tagged Employees, rather than in Colleagues. Instead, add a relationship pod in the default space for someone Alice met and had an exchange with through work at another organization, such as a peer met at a conference, tagged `podcat:Colleagues`.
2. **One pod with category tags from two branches.** Every pod carries exactly one category tag. Boston carries two, but its second, `podcat:Former`, is a qualifier. Make the new colleague also a friend, so the pod carries both `podcat:Colleagues` and `podcat:Others`. A follow-up could show the work ending: the Colleagues tag is removed rather than `podcat:Former` being added, and the pod keeps Friends & Others.
3. **One pod per work person in an organization's space.** Nothing illustrates `podcat:Contacts`, the bare People (org) tag, or the rule that a firm's people are named in that firm's pod. In Alice's space for Acme, add:
   - a coworker's pod tagged `podcat:Employees`. Alice works with them but they get no Colleagues pod, because the Acme space already holds them. If they are also a friend, a pod in the default space tagged `podcat:Others` alone holds the friendship;
   - a Contacts pod, under Sales & Marketing, for a lead Acme met at a trade show. It stays the lead's one pod after Alice meets them;
   - a pod tagged with People (org) itself, for someone associated with Acme who fits none of its narrower concepts;
   - a supplier, customer or law-firm pod that names a contact there in its content.
4. **More of the Organization branch.** Only `podcat:Employees` is used. The pods from suggestion 3 would add People (org), Sales & Marketing (Contacts), and Customers, Suppliers, Partners or Law Firms.

## Pod mechanics

5. **The pod chat (`pod:Chat`).** No pod carries one, and the only chat in example.md is the Assistant chat. Give one shared pod a chat, for example *Kyoto Trip 2027* or *Appointment*. That shows a tool added by a member, the Chat area, and the at-most-one cap.
6. **More than one owner.** All 35 pods are created and owned by `:Self` alone. Have Alice promote Dave to owner of *Kyoto Trip 2027* or *Appointment*. The example could also mention that the last remaining owner can't be demoted.
7. **A pod Alice joined but didn't create.** The opening says she has been "invited into others", yet every pod's `creator` is `:Self`. Add a pod Dave created and shared with Alice, such as a household pod. That shows joining from Alice's side: choosing a space, adopting or declining suggested tags, and a `pod:creator` that isn't `:Self`.
8. **Links in the note.** The only link in the example is in Bob's meta note. Give one shared note:
   - a link to another pod;
   - a block link to one of its own tools, graphs or files, resolved by the tool's IRI;
   - a link to a pod that doesn't exist yet, which creates it with no category tag ([Wikilink-Triggered Pod Creation](../app-behavior.md#wikilink-triggered-pod-creation)).
9. **An untagged (Custom) pod.** example.md says that no pod is untagged. Add one with no category tag, whose member baseline comes from `ctpl:UserDefinedTemplatePod`. Placing it would also exercise the placement rule for an untagged pod.
10. **Removing a tag leaves its tools.** Only adding a tag is shown. Have Alice remove a category tag that declared a form, and show that the form stays.

## Tags and sharing

11. **A non-symmetric category on share.** The example has no case of Direct Reports ↔ Manager(s), where the joining member adopts the counterpart tag instead of the suggestion. An Acme pod shared with Alice's manager would show it.
12. **The `podcat:Deceased` qualifier.** Former is shown; Deceased isn't. A pod for a grandparent or an earlier pet, still tagged Family or Pets and qualified Deceased, would show it.
13. **A module tag written by an agent service.** Only the Contacts connector writes one. An agent service acting for Alice could keep its own bookkeeping under its own `pod:tagNamespace`.
14. **A walked-through extension fallback.** The BHS section only states the fallback hypothetically: when the pod is shared with someone whose app lacks the extension, the invitation suggests `podcat:Groups`. Walk it through with a named recipient.

## Spaces and placement

15. **A misplaced pod (placement step 4).** Show a pod whose principal has no space. The app offers to create one, and Alice either accepts or decides the life isn't one she helps run.
16. **Several principals, each with a space.** A pet insurance policy covering Ginger and a second pet would make Alice choose one of their spaces (see `podcat:PetInsurance`).
17. **A space with no `pod:spaceSubject`.** All five spaces name a subject. One created without a subject would show that it's optional and that the space then has no space links.

## Graphs

18. **A member graph a non-Self person claims about another non-Self member.** The only such pairs in the example are organizations claiming for their own service (PRIVO, Citibank, BHS). In the three-member Chestnut Hill Village Association pod, Marcy could claim something about Henry. That covers the fourth self-vs-other combination and moves toward README's N² ceiling.
19. **The Self/DMV quadrant made concrete.** README's quadrant diagram is hypothetical. A line in the Drivers License section could map graph 79 and the DMV's credential onto it.

## Persona and service vocabulary

20. **`p:PersonalityAssessment`.** Add a Personality pod, tagged `podcat:Personality`, recording Alice's MBTI result.
21. **`p:Anniversary`.** Add a wedding anniversary to a contact-info graph, or link it from the *Marriage License* pod.
22. **Unused JSContact name parts.** `p:Credential` (for example, "MD" on Dr. Marcus Bell), a Nickname, a Title/HonorificPrefix, Surname2 and the Legal Name designator.
23. **The Assistant's language model.** example.md states that no `s:Assistant` individual appears anywhere, so `s:LLMService`, `s:ChatGPT`, `s:usesLLM` and `s:hostedBy` are never shown. The Kyoto walk-through could at least name the model Alice's Assistant uses, without making the Assistant a pod member.
24. **A plain `s:AgentService`.** The only agent service is `s:ArcaBackup`. A second agent service invited into one pod, acting for Alice, would show the bare class.

## Sources

25. **`sources:TextBlob` and `sources:Video`.** Images and documents are used. A pasted text snippet in one pod, and a short video attachment such as a walkthrough of the Paradise home, would cover the other two kinds.

## Thinly covered, lower priority

- **The Pet branch:** only Medications and Care & Feeding are used. A Vet Visits or Vaccinations pod in Ginger's space would add more.
- **Most Personal categories are unused**, including Insurance, Mortgages, Taxes, Legal, Education, Occasions and Food.
- **Editing a claim made in several pods** is only mentioned in passing (Jane Starostina's name copied into *Appointment*). A short walk-through of [Editing a Claim Made in Several Pods](../app-behavior.md#editing-a-claim-made-in-several-pods) would cover it.
- **`pod:Calendar`, `pod:Canvas`, `pod:Map` and `pod:toolData`** are extension points or placeholders, so they're rightly left out until they have formats.
