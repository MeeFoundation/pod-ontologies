## Prompt

Ginger has started sneezing a lot

## Response

`search_pods(name: "Ginger")` → Ginger (Alice Walker · Pets), Medical (Ginger · Pet Medications), Untitled-1 (Ginger · Care & Feeding)
`read_pod(pod-40)` → Medical: members you, Paula Arnold; one form, Medication List about Ginger

Sorry to hear Ginger's under the weather. His Medical pod has no form for symptoms yet, so here's a plan:

> **Plan — Note Ginger's sneezing in his medical history**
>
> 1. **Add form** — Medical › Medical History, about Ginger
>    *Reason: Ginger's Medical pod holds only his medication list; a medical history form is where a new symptom belongs.*
>    Paula Arnold will see this
> 2. **Add value** — Medical › Medical History › History note: "Ginger has started sneezing a lot (as of December 10, 2026)"
>    *Reason: "has started" is relative to today, so it is kept in your words with today's date.*
>    Paula Arnold will see this
>
> [ Confirm ]  [ Change ]  [ Reject ]

## Prompt

Confirm

## Response

`execute_plan(P1)` → step 1 done, step 2 done; log L1

Done. Ginger's Medical pod now has a Medical History form, and its history note says "Ginger has started sneezing a lot (as of December 10, 2026)".

## Prompt

Ginger's vet said Ginger is allergic to chicken

## Response

`read_pod(pod-40)` → Medical: members you, Paula Arnold; forms Medication List and Medical History about Ginger; Allergies empty

> **Plan: Record Ginger's chicken allergy**
>
> 1. **Add value:** Medical › Medical History › Allergies: "Chicken"
>    *Reason: an allergy belongs in Ginger's medical history, and this pod is shared, so it needs your OK.*
>    Paula Arnold will see this
>
> [ Confirm ]  [ Change ]  [ Reject ]

## Prompt

Confirm

## Response

`execute_plan(P2)` → step 1 done; log L2

Done. Chicken is now listed under Allergies in Ginger's medical history.
