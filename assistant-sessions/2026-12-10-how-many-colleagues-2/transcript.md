## Prompt

how many colleagues do I have?

## Response

`search_pods(category tag: Colleagues)` → no pods
`search_pods(category tag: Work)` → Acme (Alice Walker)
`read_pod(Acme)`
`search_pods(name: "Acme")` → Acme (Alice Walker), Paula Arnold (Alice Walker), Alice Walker (Acme)
`read_pod(Paula Arnold)`
`read_pod(Alice Walker, in Acme)`

One that I know of: Paula Arnold, your mother, who is in your Acme connections. None of your pods is tagged Colleagues, so anyone else you work with isn't in Elepod yet.

## Prompt

I just started working with Bugs Bunny at Acme. Seems like a good guy.

## Response

`search_pods(name: "Bugs Bunny")` → no pods

Here's a pod for Bugs alongside your other people:

> **Plan P1 — Start a pod for Bugs Bunny, your new Acme colleague**
>
> 1. **Create pod** "Bugs Bunny" in Alice Walker (your default space), tagged Colleagues
>    *Why:* a pod between you and a colleague is about your relationship, so it goes in your own space, tagged Colleagues.
>    · Only you will see this
> 2. **Add to note** in Bugs Bunny: "Started working with Bugs at Acme in December 2026. Seems like a good guy."
>    *Why:* the Colleagues category has no form, so what you told me goes in the pod's note.
>    · Only you will see this
>
> [ Confirm ]  [ Change ]  [ Reject ]

## Prompt

Confirm

## Response

`execute_plan(P1)` → step 1 done, step 2 done · log L1

Done: the Bugs Bunny pod is in your default space, tagged Colleagues, and its note says when you started working together and that he seems like a good guy.

## Prompt

how many colleagues do I have now?

## Response

`search_pods(category tag: Colleagues)` → Bugs Bunny (Alice Walker)
`read_pod(Bugs Bunny)`

Two that I know of: Bugs Bunny, and Paula Arnold, your mother, who is also in your Acme connections.

## Prompt

Bugs has been at Acme for 12 years.

## Response

How long Bugs has worked at Acme is part of his own life, so it belongs in a space for him, which only you can create:

> **Plan P2 — Make a space for Bugs Bunny**
>
> 1. **User step:** create a space named "Bugs Bunny", rooted at Person, for Bugs Bunny's life
>    *Why:* a fact about Bugs's own career goes in a pod in his space, not in your pod about the two of you, and you don't have a space for him yet. Once it exists, I'll propose a pod there for his work at Acme.
>    · Only you will see this
>
> [ Confirm ]  [ Change ]  [ Reject ]

## Prompt

Just put it in the note on his pod

## Response

`add_to_note(Bugs Bunny, "Bugs has been at Acme for 12 years (as of December 2026).")` → done · log L2

Saved to Bugs Bunny › Note.
