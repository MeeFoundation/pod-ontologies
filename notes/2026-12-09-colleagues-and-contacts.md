# Colleagues and Contacts

A Colleagues pod holds the user's relationship with someone they know through work, which is why it sits in the default space. A relationship needs an exchange, so Colleagues now has a threshold, and the people below it have a home of their own.

- **A colleague is someone met and engaged with.** The user has met them at least once, online or in person, and had some exchange with them. Short of that, the person is a contact.
- **A contact belongs to the organization's life, not the user's.** The user holds them only because of an organization, so by the placement test their pod goes in that organization's space, tagged `podcat:Contacts` under People (org). `podcat:Others(org)` was renamed to `podcat:Contacts` for this, and it keeps the catch-all role for anyone associated with the organization who fits no other People (org) category. Its template is `ctpl:ContactsTemplatePod`. The `podcat:` prefix keeps it apart from the `pod:Contacts` connector.
- **A firm's people still belong to the firm's pod.** A contact who works for a supplier, customer or partner the organization keeps a pod for is named in that pod and gets no Contacts pod. Contacts is for people with no firm pod of their own.
- **With no organization space, Friends & Others.** A never-met contact who reached the user personally, or through an organization the user keeps no space for, stays in the default space tagged Friends & Others.
- **Meeting a contact adds a pod.** Once the user meets a contact and they have an exchange, a Colleagues pod in the default space holds the relationship. The organization's Contacts pod remains its record of the person, since placement is of pods, not claims.

## Changes

- `pod-categories.ttl` and README.md: `podcat:Others(org)` becomes `podcat:Contacts`, with a new description. Colleagues and Friends & Others state the threshold and the fallback.
- `pod-category-templates.ttl`: `ctpl:OthersOrgTemplatePod` becomes `ctpl:ContactsTemplatePod`.
- README.md's "a company's people belong to its pod" bullet says where a never-met person with no firm pod goes.

No example pod used `podcat:Others(org)`, so no example data changes.
