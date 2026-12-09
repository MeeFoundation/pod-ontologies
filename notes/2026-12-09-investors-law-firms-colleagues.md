# Investors, Fundraising, Law Firms and Colleagues

*Elepod pod ontology: concept summary, 2026-12-09*

## The concepts

Four categories join the taxonomy, three in the Organization branch and one in the Person branch:

```
Organization                         Person
├─ Legal (org)                       ├─ Family
│  └─ Law Firms          (new)       ├─ Friends & Others
├─ Finances (org)                    ├─ Work
│  ├─ Banking & Payments (org)       │  └─ Colleagues         (new)
│  ├─ Investors          (renamed)   ├─ Groups, ...
│  ├─ Fundraising        (new)
│  ├─ Lending & Credit (org)
├─ Suppliers, ...
```

- **`podcat:Investors`** replaces `podcat:Investing(org)`. It holds the parties that invest in the organization, one pod per investor: venture capital and private equity firms, angel investors, and, for a nonprofit, its major donors and grant-making foundations.
- **`podcat:Fundraising`** holds one pod per effort to raise money: an equity or debt round, a donor or capital campaign, a grant application, or a crowdfunding drive.
- **`podcat:BankingPayments(org)`** now also holds the brokerage firms and mutual fund companies that invest the organization's cash. These sat under Investing (org) before.
- **`podcat:LawFirms`**, under Legal (org), holds one pod per law firm or individual lawyer the organization engages as outside counsel. Suppliers names it as a carve-out: law firms and lawyers are tagged Law Firms, not Suppliers. Each contract, patent or dispute keeps its own pod under Legal (org).
- **`podcat:Colleagues`**, under Work, holds one pod per person the user knows through work. These are coworkers at the user's employer, and contacts at clients, suppliers, partners and the firms the user's organization engages. Friends & Others now sends a colleague to Colleagues, as it already sends a bookkeeper to Advisory Firms and a doctor to Primary Care Physician.

Each new concept has a plain template carrying `pshapes:ContactInfoShape` and declaring no tool.

## Why it is built this way

- **One pod per party, one pod per effort.** Investing (org) mixed two kinds of firm, those that invest *in* the organization and those that invest *its cash*. It also had nowhere to put a fundraising round. Investors and Fundraising split the party from the effort, and each names the other (category rule 3). Cash management is a banking service, so those firms join Banking & Payments (org).
- **Law firms are suppliers with a home of their own.** A law firm could otherwise be tagged Suppliers or Legal (org). Category rule 3 requires exactly one home, and Legal (org) is where a user looks for counsel. "Outside counsel" moves out of Legal (org)'s own description and into Law Firms. Legal (org) keeps the matters. The concept has no `(org)` suffix because the Person branch has no law-firm concept for it to clash with.
- **A company's people belong to its pod.** The lawyers at a law firm, and the contacts at a supplier, customer or partner, are members of that company's pod or are named in its content. They are not pods of their own under an Employees tag, because `podcat:Employees` names only the space subject's own employees. Nor are they a reason to create a space for the company, since a space is for a life the user helps run. README's placement list now states this outright.
- **A relationship with one of them is the user's own.** A two-party pod between the user and such a person is about their relationship. Under the Placement Rules its principals are the two parties, the user among them, so it goes in the default space (step 2). The exception is a pod whose Note or Chat shows it is really the organization's business; that one is the organization's pod. Friends & Others was too vague a tag for a work relationship, so Colleagues was added.

- **Colleagues belongs under Work.** Three things put it there:
  - Friends & Others is, by its own description, for people "not otherwise tied to a specific domain", and a colleague is tied to work.
  - The taxonomy already files people under the domain that ties them to the user: Advisory Firms within Finances, Primary Care Physician within Health & Wellness, Law Firms within Legal (org).
  - A Work search then gathers the user's whole working life: the employer's pod, the career pods and the people.

  Placement is unaffected. Work is already a relationship tag in the Placement Rules and the placement hint, so a pod tagged Colleagues reads as a relationship and lands in the default space. A colleague who is also a friend is one pod carrying both tags.

## Prompted by

The ObsidianVault, which mirrors the taxonomy as folders, had produced an `Employees` folder inside a law firm's folder under `Legal/Law Firms/`. That folder re-creates pod nesting by applying the Organization taxonomy inside one company's pod. The vault's conventions are to change to match. Each person note stays its own file, and that subfolder becomes `Contacts (UD)`. A personal note goes under `Paul Trevithick/Work/Colleagues/` only where a relationship exists in its own right.

## In the example

No pod's tags change. Bob Johnson and Fred Flintstone are friends, so they stay under Friends & Others. Paula Arnold is family. No example pod uses the new Organization concepts.
