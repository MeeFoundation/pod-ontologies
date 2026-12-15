# No People Concept; Knowledge Bases Becomes KB

- **`podcat:People` removed.** Its children are top-level Organization concepts: Employees, Consultants, Advisors and Board of Directors. Candidates sits under Employees, beside Direct Reports and Managers.
- **No catch-all.** People no longer tags someone who fits none of its narrower concepts. Where a description listed "another People concept", it now names the tags an organization space holds a person under: Employees, Consultants, Candidates, Advisors, Board of Directors, Contacts and Analysts. A person held under any of them has no Colleagues pod.
- **`podcat:KnowledgeBases` → `podcat:KB`**, labeled "KB"; `ctpl:KnowledgeBasesTemplatePod` → `ctpl:KBTemplatePod`. `ctpl:PeopleTemplatePod` is gone.
- **Diagrams.** No example pod was tagged People, but work.png and scooterzone.png draw a `#People` group header above Employees pods, which now have no header and are listed first in their panel. `images/pod-categories/pod-categories.png` loses People and KB is relabeled.
