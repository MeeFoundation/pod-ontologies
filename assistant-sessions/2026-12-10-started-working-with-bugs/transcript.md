## Prompt

I just started working with Bugs Bunny at Acme. Seems like a good guy.

## Response

`search_pods(name: "Bugs Bunny")` → no pods found
`search_pods(name: "Bunny")` → no pods found
`search_pods(name: "Acme")` → Acme (Alice Walker (default), Work, user tag "Acme"); Alice Walker (Acme)

You don't have a pod for Bugs yet, so here's one in your own space, tagged as a colleague:

> **Plan P1 — Start a pod for your colleague Bugs Bunny**
>
> 1. **Create pod** "Bugs Bunny" in Alice Walker (default), category Colleagues
>    *Reason:* Bugs is someone you know through work, so his pod is your relationship pod with him, kept in your own space.
>    Only you will see this.
> 2. **Add form** Contact Info, about Bugs Bunny, to Bugs Bunny
>    *Reason:* his name and employer fit a Contact Info form.
>    Only you will see this.
> 3. **Add value** Bugs Bunny › Contact Info › Given name: "Bugs"
>    Only you will see this.
> 4. **Add value** Bugs Bunny › Contact Info › Family name: "Bunny"
>    Only you will see this.
> 5. **Add value** Bugs Bunny › Contact Info › Organization: "Acme"
>    *Reason:* you work with him at Acme.
>    Only you will see this.
> 6. **Add to note** Bugs Bunny: "Just started working with Bugs at Acme. Seems like a good guy. (as of December 10, 2026)"
>    *Reason:* keeps your words, dated, rather than turning "just started" into a start date you didn't give.
>    Only you will see this.
>
> [ Confirm ]  [ Change ]  [ Reject ]

## Prompt

Confirm

## Response

`execute_plan(P1)` → steps 1–6 succeeded; log L1

Done. Bugs Bunny now has his own pod in your space, tagged Colleagues, with a Contact Info form holding his name and Acme, and your note about starting to work with him.

## Prompt

Who do I work with at Acme?

## Response

`search_pods(category: "Work")` → Acme (Alice Walker (default), Work); Bugs Bunny (Alice Walker (default), Colleagues)
`search_pods(user tag: "Acme")` → Acme (Alice Walker (default)); Paula Arnold (Alice Walker (default), Immediate Family); Alice Walker (Acme, Employees)
`read_pod(Bugs Bunny)`
`read_pod(Paula Arnold)`
`read_pod(Acme)`

Two people:
- **Paula Arnold**, your mother
- **Bugs Bunny**, who you just started working with

## Prompt

I was talking with Bugs and he seid he knew Paula

## Response

`read_pod(Bugs Bunny)`
`add_to_note(Bugs Bunny, "Bugs said he knew Paula.")` → saved; log L2

Saved to Bugs Bunny › Note.

## Prompt

I think they met in the company caffeteria

## Response

`add_to_note(Bugs Bunny, "I think they met in the company cafeteria.")` → saved; log L3

Saved to Bugs Bunny › Note.
