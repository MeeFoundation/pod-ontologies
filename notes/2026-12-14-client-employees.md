# Client Employees

- **The gap.** Suppose Alice works for Acme, Acme has a customer, Scooters, Inc., and Alice works with Sam, an employee of Scooters. Sam was only named in the Scooters pod in Alice's Acme space. Sam could not have a Colleagues pod either, because the Acme space already holds Sam. So Alice's working relationship with Sam had no pod and no category tag of its own.
- **New concept.** `podcat:ClientEmployees` ("Client Employees") sits beneath People (org) and gives one pod per person who works for one of the organization's customers. The pod sits in the organization's space, and the person's employer is recorded in the pod's content. `ctpl:ClientEmployeesTemplatePod` uses Contact Info as its member shape.
- **Threshold.** A customer's employee gets a pod of their own once the user has met them and had an exchange with them, the same threshold as Colleagues. Until then they are named in their firm's pod, which stays tagged Customers.
- **Customers only.** People at suppliers and partners are still named in those firms' pods.
- **Cross-references.** The descriptions of Customers, Contacts and Colleagues now point to the new concept. README's placement bullet on a company's people states the exception.
