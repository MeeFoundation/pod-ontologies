# Caregivers

*Elepod pod categories — concept summary, 2026-12-15*

## The question

A babysitter, nanny or daycare had no clear tag: Friends & Others is for people known socially, Companies for firms, and Education for schooling. The same gap held for a home aide who helps an aging parent. Where do the people who care for someone in the user's family go?

## What was decided

- **`podcat:Caregivers`, beneath Family**, one pod per caregiver or provider: a babysitter, nanny or au pair; a daycare center or after-school program; or a home aide or companion who helps an aging parent with daily living. It covers care at any age rather than childcare alone, since the same need arises at both ends of life.
- **Family**, because that is where a parent looks for "my kids' nanny". Family's description now says it holds the people who care for your family as well as relatives and pets, and a search for Family finds every caregiver's pod.
- **The pod sits in the pod space of the person being cared for** — a child's space for their nanny, a parent's space for their home aide — following the space-placement rule. A caregiver who no longer works for the user carries `podcat:Former`.
- **A relative who looks after a child is tagged as family alone**, as relatives always are.
- **Boundaries, pointed both ways**: clinical care at home, such as home nursing, stays under Medical Providers; a child's school stays under Education; a pet's sitter stays under the Pet branch's Sitters & Walkers. Friends & Others names Caregivers among the more specific categories that take precedence over it.
- **No form of its own.** Like Friends & Others, its template supplies only the member baseline; a user who wants structured details adds a form tool by hand.

## Changes

- `pod-categories.ttl`, `pod-category-templates.ttl`: the concept and its template; the Family, Friends & Others, Medical Providers, Education and Sitters & Walkers descriptions.
- `README.md`: the same descriptions.
- `open-items.md`: the childcare item is settled and removed.
- No diagram changes: no example pod is tagged Caregivers, and `pod-categories.png` does not draw Family's narrower concepts.
