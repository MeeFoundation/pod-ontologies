# Outside Firms Get Their Own Pod Space

- **The problem.** Pods don't nest, so a tag in the organization's space could not gather a customer's people under that customer. `podcat:Counterparts`, a People (org) concept for the people at outside firms, said only that someone worked elsewhere, not where.
- **The rule.** An outside firm the user's organization works with (a customer or client, supplier, partner or law firm, or a firm one of those brings in) has one pod in the organization's space, tagged with what it is to the organization: Customers, Suppliers, Partners or Law Firms. Its people are named in that pod. Once the user has met one of them and had an exchange with them, and so keeps a pod about them, the firm gets a pod space of its own, rooted at `podcat:Organization`. The person's pod goes there, tagged with what they are to the firm, usually Employees. Under the possessive test that reads as the firm's employees, not the organization's.
- **The link.** The firm's pod stays in the organization's space. Its form topic is the firm's space subject, so the app's existing space link ("Open space: ⟨firm⟩") connects the two. Nothing new is stored.
- **When a space.** A firm with no pods about its own people needs no space, matching the rule that a space is for a life whose own affairs the user keeps pods about.
- **Removed:** `podcat:Counterparts` and its template.
- **Example.** Alice's Acme space gains a *Scooters* pod tagged Customers. Her new Scooters space holds *Sam Rivera*, now tagged Employees, moved from the Acme space. work.png gains a Scooters panel.
