# Elepod Ontologies — Illustrative Example

This file continues [README.md](README.md), which describes the Category, Pod, Graph, Persona, Organization, and Service ontologies, and is continued by [app-behavior.md](app-behavior.md), which documents how the Elepod app behaves on top of this data, and [assistant.md](assistant.md), which documents the user's Assistant. It provides an illustrative example — a hypothetical user, Alice Walker — showing how those ontologies are used together, followed by diagram-generation instructions and the full validation pipeline for the example dataset.

## How Alice uses Elepod

Alice has been using the app for some time, creating pods of her own and being invited into others. The Elepod UI lets her find any of them by category tag, user tag or pod name, and open it to see its contents. Depending on her role in a pod, she may be able to edit its contents — including inserting links to other pods — and delete it for every member (see app-behavior.md's [Permissions](app-behavior.md#permissions)). She can also create new pods of her own, and keep the searches she returns to as persistent views (see README's [Tags](README.md#tags) and app-behavior.md's [Persistent Views](app-behavior.md#persistent-views)).

This repo carries each pod as a folder inside a folder for its pod space, holding its pod DataBook at `example/pod-spaces/<Space>/<Name>/<Name>.databook.md`, a `_pod-files` folder (the pod marker) for the files its graphs hold and, in a pod that has attachments, an `_attachment-files` folder for them — all of which is [development scaffolding](pod-databook.md#development-scaffolding) rather than anything a running Elepod produces (see [storage.md](storage.md)). Every mention of "Self" in the following is a reference to the user, Alice.

### Tags and Views

Alice keeps nine persistent views. A view is scoped to all spaces unless she narrows it to one; the five marked "all spaces" are left that way, and the other four she has narrowed to her default space. Four of the six category-tag views lean on broader-concept matching (see app-behavior.md's [Finding Pods by Tag](app-behavior.md#finding-pods-by-tag)), as the table's "via" notes show:

| View | Query | Pods it gathers |
|---|---|---|
| Family | category tag `podcat:Family` | Sophia Walker and Paula Arnold (via `podcat:ImmediateFamily`) and Ginger (via `podcat:Pets`) |
| Friends & Others | category tag `podcat:Others` | Bob Johnson, Fred Flintstone and Pebbles Flintstone |
| Government | category tag `podcat:Government` | Passport and SSN (via `podcat:Federal`), Birth Certificate, Drivers License and Marriage License (via `podcat:State`) |
| Companies | category tag `podcat:Companies` | Google, ATT, Arca and Facenook directly, and PRIVO via `podcat:IdVerification` |
| Vehicles | category tag `podcat:Vehicles`, all spaces | RAV4, and Honda in her space for Paula |
| Primary Care Physicians | category tag `podcat:PrimaryCarePhysician`, all spaces | Marcus Bell, Ruth Alvarez, Jane Starostina |
| Groups | category tag `podcat:Groups` | Chestnut Hill Village Association directly, and Boston Hub Society via `bhscat:BostonHubSociety`'s `skos:broadMatch` |
| Sophia | user tag `#Sophia`, all spaces | Sophia Walker, Sophia's Health, Jane Starostina, Appointment |
| Ginger | user tag `#Ginger`, all spaces | Ginger, Medical, Untitled-1 |
| Acme | user tag `#Acme`, all spaces | Acme, Alice Walker, Paula Arnold |

The user-tag views gather what no category can. Sophia's four pods carry four different category tags — `podcat:ImmediateFamily`, `podcat:HealthWellness`, `podcat:PrimaryCarePhysician`, `podcat:MedicalAppointment` — whose nearest common ancestor is the top concept `podcat:Person`, which would gather nearly everything Alice has. The "Acme" view likewise picks out one employer's pods. Both are left at all spaces, because their pods sit in more than one: the Sophia view's in her default space and her space for Sophia, the Acme view's in her default space and her space for Acme.

In the Family, Sophia, Ginger and Acme views, the *Sophia Walker*, *Paula Arnold*, *Ginger* and *Acme* pods each carry a [space link](app-behavior.md#space-links) to the space Alice keeps for that party ("Open space: Sophia Walker" and so on), while the pods already inside those spaces carry none.

The Vehicles and Primary Care Physicians views are left at all spaces for the opposite reason: to put side by side pods a category tag alone cannot tell apart, which is the case for pod spaces that the [next section](#pod-spaces) makes.

#### Three Ways to Tag

How a user tags is their own preference, and the example has one user of each kind. Tags are per-member, so the members of a shared pod can each tag it in their own way:

| User | Tags with | Pods | Their tags | How they find them |
|---|---|---|---|---|
| Alice | both | all of hers | a category tag on every pod, and a user tag on nine | the category views above, and her Sophia, Ginger and Acme views |
| Paula | category tags only | Medical, Untitled-1 | the suggested `podcat:PetMedications` and `podcat:PetCareAndFeeding`, accepted; no user tag | by category: a Health search in her own space for Ginger finds Medical through `podcat:PetHealth` |
| Dave | user tags only | Sophia Walker, Appointment, Kyoto Trip 2027 | `#Sophia`, `#Sophia` and `#Kyoto`; every suggested category tag declined, so all three are Custom on his side | by his own words |

Most of Alice's pods carry only a category tag, since that is what gives a pod its template's tools. She adds a user tag where a category falls short — to gather pods that span several branches of the taxonomy, or several of her pod spaces. Paula files everything by category and never types a tag of her own. Dave never opens the taxonomy at all (see [Taking Care of Sophia](#taking-care-of-sophia) and [Planning a Trip with an Agent](#planning-a-trip-with-an-agent)). None of this is stored in the pods here, which record Alice's tags only: Paula's and Dave's live in their own instances.

The diagrams embedded below show what the desktop app displays. A view's header has two lines: the pod space it is scoped to — `Pod space: Alice Walker (default)`, or `Pod space: all` for an all-spaces view, which draws each space as a grey panel holding its pods — and the tags it searches for. The green `#Tag` labels above groups of pods are UI-generated group headers, each naming a broader concept that the pods' own category tags fall under; they are not pods and are not stored in any data. A pod box's green `#tag` lines are its category tags, and its grey `#tag` its user tags.

### Pod Spaces

A category tag says what kind of thing a pod is about, never whose (see README's [Pod Spaces](README.md#pod-spaces)). Alice keeps five pod spaces, her default space and four she created:

| Space | Root | Subject | Pods in it |
|---|---|---|---|
| Alice Walker (default) | `podcat:Person` | `:Self` | 26 pods, *Sophia Walker*, *Paula Arnold*, *Acme* and *Ginger* included |
| Sophia Walker | `podcat:Person` | `:Sophia_Walker` | Sophia's Health, Jane Starostina, Appointment |
| Paula Arnold | `podcat:Person` | `:Paula_Arnold` | Honda, Ruth Alvarez |
| Acme | `podcat:Organization` | `:Acme` | Alice Walker |
| Ginger | `podcat:Pet` | `:Ginger` | Medical, Untitled-1 |

Each space Alice created names its subject: the person, organization or pet whose life it holds. Sophia and Paula are people, so their spaces are rooted at `podcat:Person` and reuse the whole Person branch: Alice's space for her mother has its own Things, just as her default space does. Acme is an organization, so its space is rooted at `podcat:Organization`, the only kind of space where an Organization-branch tag such as `podcat:Employees` can be used. Ginger is Alice's cat, so the space for her is rooted at `podcat:Pet`, whose branch holds a pet's Health, Care & Feeding, Care Providers, Records, Things and Travel.

The spaces link to nothing. The *Sophia Walker*, *Paula Arnold*, *Acme* and *Ginger* pods sit in Alice's default space (see [Placing Pods in Spaces](#placing-pods-in-spaces) below), and nothing connects any of them to the space of the same name.

Two of Alice's views show why spaces are needed: in each, a category tag says what kind of thing a pod is about, and only the space says whose.

- **Vehicles.** Alice keeps a pod for her own car, [*RAV4*](<example/pod-spaces/Alice Walker (default)/RAV4/RAV4.databook.md>), in her default space, and one for her mother's car, [*Honda*](<example/pod-spaces/Paula Arnold/Honda/Honda.databook.md>), in her space for Paula. Both are tagged `podcat:Vehicles` and hold the same Vehicle form, so nothing in the tag or the form says whose car each is. In her default space, a Vehicles search finds only her own; her all-spaces Vehicles view shows both cars, each in the panel of its own space.
- **Primary care physicians.** Alice keeps a pod for her own doctor, [*Marcus Bell*](<example/pod-spaces/Alice Walker (default)/Marcus Bell/Marcus Bell.databook.md>), in her default space; one for her mother's, [*Ruth Alvarez*](<example/pod-spaces/Paula Arnold/Ruth Alvarez/Ruth Alvarez.databook.md>), in her space for Paula; and one for her daughter's, *Jane Starostina*, in her space for Sophia. All three are tagged `podcat:PrimaryCarePhysician`, and each holds the same Primary Care Physician form ([graph 110](<example/pod-spaces/Alice Walker (default)/Marcus Bell/Marcus Bell.databook.md#graph-110>), [graph 112](<example/pod-spaces/Paula Arnold/Ruth Alvarez/Ruth Alvarez.databook.md#graph-112>), [graph 25](<example/pod-spaces/Sophia Walker/Jane Starostina/Jane Starostina.databook.md#graph-25>)), so nothing in the tag or the form says whose doctor each one is. The space does. Her all-spaces Primary Care Physicians view gathers all three, each in the panel of the space it sits in, beneath that space's own `#Provider` group header.

<p align="center"><img src="example/images/medical.png" alt="Primary care physicians across spaces — Marcus Bell in Alice's default space, Ruth Alvarez in her space for Paula, Jane Starostina in her space for Sophia"></p>

### Placing Pods in Spaces

Every one of Alice's pods is placed by README's [test](README.md#placing-pods-in-spaces) and [rules](README.md#the-placement-rules): a pod belongs in the space of the party whose life it is part of, and its category tag says whose. Reading each tag with a space's subject in front of it settles where the pod goes:

- **Relationship pods stay in her default space.** *Sophia Walker* and *Paula Arnold* are Alice's Immediate Family, *Ginger* her Pets and *Acme* her Work, so all four sit in her default space even though Alice also keeps a space for each of those parties. So do *Bob Johnson*, *Fred Flintstone* and *Pebbles Flintstone*, tagged Others.
- **Pods about another party's own life go in that party's space.** *Sophia's Health* is Sophia's Health & Wellness, *Jane Starostina* her Primary Care Physician and *Appointment* her Medical Appointment. *Honda* is Paula's Vehicles and *Ruth Alvarez* her Primary Care Physician. *Medical* and *Untitled-1* are Ginger's medical care and her care & feeding. Were Alice to record Sophia's Social Security number, it would join Sophia's pods, tagged `podcat:SSN` (see [Taking Care of Sophia](#taking-care-of-sophia)).
- **Who a pod is about does not decide.** *Sophia Walker* and *Sophia's Health* both have Sophia as their form topic, yet sit in different spaces. *Marcus Bell* is about Marcus but is Alice's own Primary Care Physician, so it sits in her default space. And Alice's *Alice Walker* pod, about nobody but herself, is one of Acme's Employees, so it sits in Acme's space.
- **Spaces only for lives Alice helps run.** She has spaces for her daughter, her mother, her cat and her employer, the four parties whose own affairs she keeps pods about. Bob, Fred and Pebbles have relationship pods and no space, and need none: that Pebbles is Fred's daughter is no reason for a space for Fred.
- **No untagged pods.** Every one of Alice's thirty-five pods carries a category tag, so the rule's case for an untagged pod never arises.

Run through README's [Placement Rules](README.md#the-placement-rules), the pods whose placement the possessive reading alone does not settle — those with more than one party, and those whose matter is a thing rather than a person — come out as follows. Alice is M throughout; "parties" and the "step" in the Matter column are as the Placement Rules define them.

| Pod | Parties | Matter | Tag kind | Principals | Space |
|---|---|---|---|---|---|
| *Bob Johnson* | Alice, Bob | their relationship (step 3: no form topic outside the members, relationship tag) | relationship (Others) | Alice, Bob | default, since Alice is a principal |
| *Sophia Walker* | Alice, Dave | Sophia (step 1) | relationship (Immediate Family) | Alice | default |
| *Sophia's Health* | Alice | Sophia | life-aspect (Health & Wellness) | Sophia | Sophia's: Alice is a steward |
| *Appointment* | Alice, Dave | Sophia, the topic of its form (step 1) | life-aspect (Medical Appointment), describing her own medical life | Sophia, the patient | Sophia's: Alice and Dave are stewards |
| *Kyoto Trip 2027* | Alice, Dave | the trip (step 1: a form topic outside the members) | life-aspect (Trips) | Alice, Dave, since the user shares the trip with Dave | default, since Alice is a principal |
| *Marriage License* | Alice | the marriage of Alice and Dave (step 1) | life-aspect (Marriage License) | Alice, Dave, since the marriage is theirs | default |
| *Marcus Bell* | Alice | Marcus, as a provider (step 1) | life-aspect (Primary Care Physician) | Alice, whom he treats | default |
| *Ruth Alvarez* | Alice | Ruth, as a provider (step 1) | life-aspect (Primary Care Physician) | Paula, whom she treats, as the user says | Paula's: Alice is a steward |
| *Citibank* | Alice, Citibank | Alice's accounts with the bank (step 4: the form topic is Alice herself, a party) | life-aspect (Banking & Payments) | Alice, Citibank | default, since Alice is a principal |
| *Alice Walker* in Acme's space | Alice | Alice's employment record (step 4) | life-aspect (Employees, from the Organization branch) | Acme, whose life the tag names | Acme's: the Organization-branch tag leaves only Organization-rooted candidates |
| *Medical* | Alice, Paula | Ginger (step 1) | life-aspect (Pets Medical, from the Pet branch) | Ginger, whose life the tag names | Ginger's: the only Pet-rooted space |

A hypothetical pod holding the documents for Sophia's purchase of a car, which Alice co-signs, shows where a stake stops short of being a principal. Alice and Sophia are its two parties, and its matter is the purchase, an arrangement or event (step 2). The car will be Sophia's to drive, own and register, so Sophia is the principal; Alice only backs the deal, which makes her a steward, and the pod goes in Sophia's space. *Kyoto Trip 2027* and *Marriage License* differ because Alice shares the trip and the marriage, so she is a principal there and the pod stays in her default space.

Two of these show the matter at work. *Sophia Walker* and *Sophia's Health* have the same matter, Sophia, and different principals, because one tag is a relationship and the other names her own life. And *Kyoto Trip 2027* and a pod holding only the Alice–Dave relationship have the same two parties and different matters: the trip has a form whose topic is the trip. Without that form, the trip pod tagged Trips would still be about the trip, by the third step; untagged, or tagged with a relationship such as Immediate Family, it would be about the two of them. Either way the principals include Alice, so the pod sits in her default space. *Alice Walker* in Acme's space is the one pod M is not a principal of: the tag comes from the Organization branch, so its principal is Acme, and Acme's space is the only candidate whose subject is Acme.

The rule places pods, not claims, and Alice uses that latitude once: Paula is also one of Acme's employees. A pod recording that would belong in Acme's space, tagged `podcat:Employees`, but Alice keeps no such pod. She keeps that claim in her *Paula Arnold* relationship pod instead, which holds whatever she chooses to keep about Paula, and gathers it with her #Acme user tag. A claim can also be made in more than one pod: the name of Sophia's doctor is in *Jane Starostina* and, copied, in *Appointment*.

## Alice's Pods and Spaces

Alice holds thirty-five pods in all. Every one carries one category tag, and each sits in one of her pod spaces (see [Pod Spaces](#pod-spaces)). The sections below walk through them one group at a time; [Pods Mentioned](#pods-mentioned) lists them all.

### Bob, Fred and Pebbles

Alice knows two people, Bob and Fred. She has created a two-member pod for each, tagged `podcat:Others`, sharing one with Bob and the other with Fred. Both turn up in her Friends & Others view; neither turns up in her Family view, since `podcat:Others` sits beside `podcat:Family`, not beneath it.

In her shared [*Bob Johnson*](<example/pod-spaces/Alice Walker (default)/Bob Johnson/Bob Johnson.databook.md>) pod Alice has included some claims about herself ([graph 12](<example/pod-spaces/Alice Walker (default)/Bob Johnson/Bob Johnson.databook.md#graph-12>)), such as her given name "Alice" and her family name "Walker", and her claim that Bob's favorite drink is an oat milk cappuccino ([graph 4](<example/pod-spaces/Alice Walker (default)/Bob Johnson/Bob Johnson.databook.md#graph-04>)). Bob has claimed some contact information about himself ([graph 2](<example/pod-spaces/Alice Walker (default)/Bob Johnson/Bob Johnson.databook.md#graph-02>)), and he claims that Alice's favorite drink is Pepsi ([graph 8](<example/pod-spaces/Alice Walker (default)/Bob Johnson/Bob Johnson.databook.md#graph-08>)). Alice keeps her own view of that in the pod's [meta note](<example/pod-spaces/Alice Walker (default)/Bob Johnson/Bob Johnson.meta.md>), her personal note about the pod, which Bob never sees: Pepsi isn't her favorite, and she has decided not to tell him. It also links to her Boston Hub Society pod, where Bob is a member too, and carries a to-do for her before the next meeting (see [Meta Note Permissions](app-behavior.md#meta-note-permissions) in app-behavior.md).

In her [*Fred Flintstone*](<example/pod-spaces/Alice Walker (default)/Fred Flintstone/Fred Flintstone.databook.md>) pod, Alice's member entry ([graph 29](<example/pod-spaces/Alice Walker (default)/Fred Flintstone/Fred Flintstone.databook.md#graph-29>)) carries her social network with Fred, and Fred has claimed his own persona ([graph 31](<example/pod-spaces/Alice Walker (default)/Fred Flintstone/Fred Flintstone.databook.md#graph-31>)). The pod also holds both kinds of file as placeholders: `file 1.md` and `file 2.md`, `sources:Document` individuals asserted in Alice's graph, so Alice claims them and they travel with that graph; and `attachment 1.md` and `attachment 2.md`, attachments that no graph claims and that every member of the pod receives.

In her [*Pebbles Flintstone*](<example/pod-spaces/Alice Walker (default)/Pebbles Flintstone/Pebbles Flintstone.databook.md>) pod, Alice keeps her own relationship with Fred's daughter Pebbles, whom she knows through Fred. Pebbles is Fred's family, not Alice's, so the pod is tagged `podcat:Others` like his, never from Family, and it sits beside Fred's pod in her default space rather than beneath it: pods do not nest. The tag says only that Pebbles is one of Alice's Friends & Others. That she is Fred's daughter is recorded in the pod's content (see README's [What categories don't do](README.md#pod-categories)): Pebbles has no instance of the app and is not a member, so Alice added a Contact Info form by hand ([graph 117](<example/pod-spaces/Alice Walker (default)/Pebbles Flintstone/Pebbles Flintstone.databook.md#graph-117>)), whose topic is `:Pebbles_Flintstone` and which carries `:Pebbles_Flintstone` *is daughter of* `:Fred_Flintstone` (`cco:ont00001858`). Its one member entry ([graph 116](<example/pod-spaces/Alice Walker (default)/Pebbles Flintstone/Pebbles Flintstone.databook.md#graph-116>)) carries Alice's given name and her social network with Pebbles, the record of Alice's own relationship with her. Because `:Fred_Flintstone` is the derived subject of the Fred Flintstone pod, the app shows a [party link](app-behavior.md#party-links) on each pod to the other, "Open pod: Fred Flintstone" and "Open pod: Pebbles Flintstone". Fred needs no space for this: a space is for a life Alice helps run, and Pebbles is part of hers as a friend.

Bob's and Fred's are bare two-member pods, so each pod's name is its member's own rather than shared. Alice named the first "Bob Johnson" on her side, but when she shared it Bob's app did not copy that name — it is Alice's name for *him*. It took the given name from Alice's own member graph ([graph 12](<example/pod-spaces/Alice Walker (default)/Bob Johnson/Bob Johnson.databook.md#graph-12>)) and named the pod "Alice" on Bob's side, and either of them may rename their own copy without touching the other's (see app-behavior.md's [Naming, Renaming, and Sharing](app-behavior.md#naming-renaming-and-sharing)).

Alice syncs both pods with her Apple Contacts address book through a `pod:Contacts` connector on her own copy of each, and Bob and Fred sit in her Apple Contacts group "Christmas List". Each pod therefore carries a hidden module tag in namespace `foundation.mee.applecontacts`, key `group`, value `Christmas List`, which is how the connector can carry a later edit back to the right group (see app-behavior.md's [Apple Contacts](app-behavior.md#apple-contacts)). Neither the tag nor the connector reaches Bob or Fred.

<p align="center"><img src="example/images/friends-others.png" alt="Friends & Others pods"></p>

### Taking Care of Sophia

To capture her relationship with her daughter, Sophia Walker, Alice created a [*Sophia Walker*](<example/pod-spaces/Alice Walker (default)/Sophia Walker/Sophia Walker.databook.md>) pod, tagged `podcat:ImmediateFamily` and carrying her user tag "Sophia". Its two members are Alice herself ([graph 21](<example/pod-spaces/Alice Walker (default)/Sophia Walker/Sophia Walker.databook.md#graph-21>)) and her husband Dave ([graph 5](<example/pod-spaces/Alice Walker (default)/Sophia Walker/Sophia Walker.databook.md#graph-05>)), who declined the suggested `podcat:ImmediateFamily` when he joined and tagged the pod "Sophia" himself. Sophia has no instance of the app, so she cannot join the pod as a member: Alice selected the pod and tapped **Add Tool**, and from the modal dialog that asks which template the new form's information should follow, she kept the default, *Contact Info* (`pshapes:ContactInfoShape`) — the dialog offers many other choices alongside it, from *Debit Card* to *Passport* to *Trip Itinerary* (see app-behavior.md's [Adding a Tool](app-behavior.md#adding-a-tool)). That added a hand-entered graph about Sophia, held by a form tool on the pod ([graph 7](<example/pod-spaces/Alice Walker (default)/Sophia Walker/Sophia Walker.databook.md#graph-07>)). That manual step is what gives a pod tagged only `podcat:ImmediateFamily` — a category whose template pod declares no tool — a form tool all the same, with Sophia as its derived subject (see integrity.md's YAML-4).

Alice spends time taking care of her daughter, so she has assembled some information about Sophia in pods she has not shared, each carrying the same "Sophia" user tag so that her Sophia view gathers them alongside the *Sophia Walker* pod. In the [*Sophia's Health*](<example/pod-spaces/Sophia Walker/Sophia's Health/Sophia's Health.databook.md>) pod (`podcat:HealthWellness`), Alice keeps a record of Sophia's physical characteristics such as height, eye color, and hair color, held by the pod's form tool ([graph 17](<example/pod-spaces/Sophia Walker/Sophia's Health/Sophia's Health.databook.md#graph-17>)). This is a single-member pod whose subject is Sophia; its required `member` entry is a minimal graph about Alice herself ([graph 35](<example/pod-spaces/Sophia Walker/Sophia's Health/Sophia's Health.databook.md#graph-35>)).

In a [*Jane Starostina*](<example/pod-spaces/Sophia Walker/Jane Starostina/Jane Starostina.databook.md>) pod (`podcat:PrimaryCarePhysician`), Alice keeps a record of Dr. Jane Starostina, Sophia's primary care physician, held by the pod's form tool ([graph 25](<example/pod-spaces/Sophia Walker/Jane Starostina/Jane Starostina.databook.md#graph-25>)). This is a single-member pod whose subject is Jane; its required `member` entry is again a minimal graph about Alice ([graph 34](<example/pod-spaces/Sophia Walker/Jane Starostina/Jane Starostina.databook.md#graph-34>)).

Alice's husband Dave is involved in taking care of their daughter. The two parents need to arrange medical appointments, and to do so they need to share and synchronize medical information about Sophia: her list of medications, medical history, health insurance policy, contact information, and so on. To work on this as a team, Alice has created an [*Appointment*](<example/pod-spaces/Sophia Walker/Appointment/Appointment.databook.md>) pod (`podcat:MedicalAppointment`) and shared it with Dave; its two members are Alice ([graph 30](<example/pod-spaces/Sophia Walker/Appointment/Appointment.databook.md#graph-30>)) and Dave ([graph 28](<example/pod-spaces/Sophia Walker/Appointment/Appointment.databook.md#graph-28>)). Her `#Sophia` user tag on it is hers alone: Dave received the pod's content, and her category tag as a suggestion, but never the user tag. Dave, who tags only with words of his own, declined `podcat:MedicalAppointment` and tagged the pod `#Sophia` too. The two tags are spelled the same, but each was typed by its own member and lives only in that member's copy. They both use it to share information about Sophia's upcoming medical appointment ([graph 26](<example/pod-spaces/Sophia Walker/Appointment/Appointment.databook.md#graph-26>)). This graph includes the name of Sophia's doctor (primary care physician), which the app copies from the *Jane Starostina* pod ([graph 25](<example/pod-spaces/Sophia Walker/Jane Starostina/Jane Starostina.databook.md#graph-25>)). The pod also carries a photo of Sophia's insurance card, `sophia-insurance-card.png`, as an attachment: both parents receive it, and neither graph claims it.

Three of these pods — *Sophia's Health*, *Jane Starostina* and *Appointment* — belong to Sophia's life rather than to Alice's own, so Alice keeps them in a pod space for Sophia (see [Pod Spaces](#pod-spaces) below). Their tags mean what they would in Alice's own space — Health & Wellness, a primary care physician, a medical appointment — but Sophia's. Dave received the *Appointment* pod with no word of Alice's space, and where it sits on his side is his own choice. Its name, though, is shared: like *Sophia Walker*, it is a two-member pod whose form tool is about a third party, Sophia, so it is not a bare two-member pod, and its one name is kept in sync on both sides and renamable by either parent (see app-behavior.md's [Naming, Renaming, and Sharing](app-behavior.md#naming-renaming-and-sharing)). Were Alice to record Sophia's Social Security number, it would go there too, in a pod of its own tagged `podcat:SSN` like her own *SSN* pod: it is Sophia's government record, not Alice's immediate family, so it does not belong in the *Sophia Walker* pod, and if Dave should hold it as well, Alice shares the SSN pod with him.

<p align="center"><img src="example/images/sophia.png" alt="Sophia's pods — Sophia Walker, Sophia's Health, Jane Starostina, and Appointment"></p>

### Working for Acme

Alice is an employee of Acme, so she has created an *Acme* pod to represent her employer. It sits in her default space, whose root is `podcat:Person`, so she tagged it `podcat:Work`: Acme is, in her own life, where she works. Her three Acme-related pods all carry her user tag #Acme, which is how her Acme view gathers them. The *Acme* pod's form tool, whose topic is `:Acme`, holds the company's own profile as Alice records it, entered with the Organization form — its employee count and website ([graph 94](<example/pod-spaces/Alice Walker (default)/Acme/Acme.databook.md#graph-94>)) — while its required `member` entry ([graph 53](<example/pod-spaces/Alice Walker (default)/Acme/Acme.databook.md#graph-53>)) is her usual given-name stub.

Alice also keeps an Organization-rooted pod space for Acme, in which the taxonomy's organizational half is available: Customers, Meetings, People (org) and the rest. There Alice keeps her own *Alice Walker* pod, tagged `podcat:Employees` (shown in light blue), holding her Contact Info claims ([graph 10](<example/pod-spaces/Acme/Alice Walker/Alice Walker.databook.md#graph-10>)) — job title at Acme, work telephone number, work email, etc. — her record of herself as one of Acme's employees. One of the employees she works with is Paula Arnold, her mother. Alice's *Paula Arnold* pod sits in her default space, tagged `podcat:ImmediateFamily` alone, since family takes precedence over work; the Acme connection is carried by her #Acme user tag and by what the pod's form records, a `podcat:Employees` tag being out of reach of a pod in a Person-rooted space. Alice has not yet shared the pod with Paula, so it is a single-member pod: its one `member` entry is Alice's own claims about herself ([graph 20](<example/pod-spaces/Alice Walker (default)/Paula Arnold/Paula Arnold.databook.md#graph-20>)). Paula, not being a member, cannot have a member entry, so Alice added a form tool about her by hand, choosing Contact Info exactly as she did for Sophia; its graph ([graph 6](<example/pod-spaces/Alice Walker (default)/Paula Arnold/Paula Arnold.databook.md#graph-06>)) records Paula's name and that she is Alice's mother, and makes Paula the pod's derived subject.

<p align="center"><img src="example/images/work.png" alt="Work pods"></p>

### Service Providers

Alice has relationships with two companies, Google and AT&T (her cell phone provider). Both are `podcat:Companies` pods carrying a form tool: each `pod:member` entry is the usual bare contact-info stub, and each tool graph carries that company's service account itself — service name, username, and password, plus a service URI for AT&T — typed `sa:ServiceAccount`. Google's username is her Gmail address; AT&T's is her mobile phone number, since AT&T uses the phone number as the login rather than a separate handle.

Alice has a third such relationship, with Arca: she holds a **subscription to the Arca pod backup service**. The *Arca* pod carries the same `podcat:Companies` tag as *Google* and *ATT*, and from the outside it looks like them — a `podcat:Companies` pod whose form tool's graph carries the account she holds with the provider ([graph 97](<example/pod-spaces/Alice Walker (default)/Arca/Arca.databook.md#graph-97>)), typed `sa:ServiceAccount`. What sets it apart is covered in [Backing Up Pods](#backing-up-pods) below.

<p align="center"><img src="example/images/companies.png" alt="Companies pods"></p>

### Backing Up Pods

Alice has invited Arca's backup service into the *Arca* pod as a member, so that pod is backed up in full. None of her other pods is: each would be backed up only if she invited the service into it as well (see app-behavior.md's [Inviting Backup Services](app-behavior.md#inviting-backup-services)).

What sets the *Arca* pod apart from *Google* and *ATT* structurally is its second `pod:member` entry. `:Arca_Backup`, the `s:ArcaBackup` service Arca provides, joins the pod as a real member with its own self-claimed graph ([graph 96](<example/pod-spaces/Alice Walker (default)/Arca/Arca.databook.md#graph-96>)), carrying both `s:actsFor :Self` and `s:providedBy :Arca`. Two distinct members — Alice ([graph 95](<example/pod-spaces/Alice Walker (default)/Arca/Arca.databook.md#graph-95>)) and the backup service — make this a two-member pod, where the *Google* and *ATT* pods each have only Alice.

`s:ArcaBackup` is an `s:AgentService` (see [Service Ontology](README.md#service-ontology)), and it acts for Alice, who invited it: the copy of the pod it preserves is hers. Unlike the `s:ServiceProvider` in the *Citibank* and *Boston Hub Society* pods, which acts for the bank or the society, no organization claims on Arca Backup's behalf: `:Arca` is named only as its `s:providedBy` value, and the service claims its own member graph directly. Alice alone created and owns this pod.

### Storing and Presenting Credentials

Alice's app also serves as her credential wallet, through the `pod:Browser` connector and the Elepod extension she has installed in her web browser (see [Browser Extension](app-behavior.md#browser-extension) in app-behavior.md). The credential in this example is a W3C verifiable credential.

**Issuing.** Alice visits privo.com, an age-verification provider, which issues her a credential stating that she is over 18. The extension asks whether to store it in Elepod. None of her pods yet has a member whose `s:siteDomain` is `privo.com`, so the app creates [PRIVO](<example/pod-spaces/Alice Walker (default)/PRIVO/PRIVO.databook.md>). The app's classifier is confident about what kind of company PRIVO is, so it gives the pod the category tag `podcat:IdVerification`, and that concept's template gives Alice's copy of it a `pod:Browser` connector. Because `podcat:IdVerification` is narrower than `podcat:Companies`, the pod appears in her Companies view alongside the other company pods. The pod has two members: Alice ([graph 102](<example/pod-spaces/Alice Walker (default)/PRIVO/PRIVO.databook.md#graph-102>)) and `:PRIVO_Site` ([graph 103](<example/pod-spaces/Alice Walker (default)/PRIVO/PRIVO.databook.md#graph-103>)). PRIVO supports the Pod Interface natively, so it joins the pod itself rather than having Alice's app mint a member on its behalf: `:PRIVO_Site` is an `s:WebsiteService` carrying `s:siteDomain "privo.com"`, and also an `s:ServiceProvider` carrying `s:providedBy :PRIVO`, so its member entry is claimed by PRIVO Inc., the organization behind it. The credential is a file, `privo-age-credential.json`, a `sources:Document` asserted in that member graph and so claimed by PRIVO Inc., kept exactly as PRIVO Inc. issued it. PRIVO bound the credential to Alice's own identifier (`did:example:alice-walker`), so only she can present it. `:PRIVO_Site` is a member of this pod and holds the graph the file is in, so it can read it, but could not present it (see [Browser Extension](app-behavior.md#browser-extension)). (In this repo's development scaffolding it sits in the pod's own `_pod-files` folder, and its proof value is a placeholder.)

**Presenting.** Later, Alice signs up at facenook.com, a social network site, which asks for an age credential from any of a set of age-verification providers it trusts, PRIVO among them. No pod has a member for `facenook.com` either, so the app creates [Facenook](<example/pod-spaces/Alice Walker (default)/Facenook/Facenook.databook.md>). This time the classifier isn't confident what kind of company the site is, so it falls back to the broader category tag `podcat:Companies`. Its members are Alice ([graph 104](<example/pod-spaces/Alice Walker (default)/Facenook/Facenook.databook.md#graph-104>)) and `:Facenook_Site` ([graph 105](<example/pod-spaces/Alice Walker (default)/Facenook/Facenook.databook.md#graph-105>)). Unlike PRIVO, facenook.com takes no part in the pod, so Alice's app mints its member itself and Alice claims that entry. The new pod holds no suitable credential, so the app searches every pod for one from a trusted issuer, finds PRIVO's, copies it bit for bit into the Facenook pod as the same file, asserted in Alice's own tool graph and so claimed by her, and hands it through the extension to facenook.com.

The Facenook pod carries one tool and, in Alice's copy, one connector. The tool is the form tool the Companies template declares, holding Alice's Facenook account ([graph 106](<example/pod-spaces/Alice Walker (default)/Facenook/Facenook.databook.md#graph-106>)), typed `sa:ServiceAccount` like the *Google*, *ATT*, and *Arca* accounts. The connector is a `pod:Browser`, which the Companies template does not declare: the app added it to Alice's copy during the presenting flow. The PRIVO pod, by contrast, carries no tool but its note, and in Alice's copy only the `pod:Browser` connector its template declares. Being connectors, neither would reach anyone Alice shared these pods with: the link is to the browser on her own device.

### Checking Account and Debit Card

Alice has a checking account (and associated debit card) at Citibank. In our example Citibank runs its own node on The Mee Foundation's Personal Data Network (PDN; see [README](README.md#elepod-ontologies)) and participates directly, claiming the *Citibank* pod's (`podcat:BankingPayments`) tool content — a debit card, a checking account, and Citibank's own record of Alice's online service account — in [graph 76](<example/pod-spaces/Alice Walker (default)/Citibank/Citibank.databook.md#graph-76>). In the diagram that graph is colored green because the claimant is Citibank, not Alice. Citibank also claims its own member entry, [graph 27](<example/pod-spaces/Alice Walker (default)/Citibank/Citibank.databook.md#graph-27>) — the identity the bank presents as one of the pod's two members, carried by `:Citibank_Service`, the `s:ServiceProvider` it provides — and that graph is green for the same reason. Alice separately self-asserts her own username and password for that same online account in [graph 75](<example/pod-spaces/Alice Walker (default)/Citibank/Citibank.databook.md#graph-75>). Her own required given-name member entry is [graph 77](<example/pod-spaces/Alice Walker (default)/Citibank/Citibank.databook.md#graph-77>), which also carries her own notes about Citibank as an institution.

<p align="center"><img src="example/images/finances.png" alt="Financial pods"></p>

### Birth Certificate, Driver's License and Marriage License

Each of these pods keeps a record, the set of claims the document makes, apart from the things that carry it: the paper or plastic original, a verifiable credential when the authority issued one, and Alice's scan or photo of the paper. Which of them is authoritative differs between the two pods (see [Records, Paper Originals, Scans and Credentials](other-ontologies.md#records-paper-originals-scans-and-credentials) in other-ontologies.md).

Alice was born in Texas, and its vital records department issued her a birth certificate on paper, and on paper only. The *Birth Certificate* pod's tool graph ([graph 78](<example/pod-spaces/Alice Walker (default)/Birth Certificate/Birth Certificate.databook.md#graph-78>)) therefore names the paper certificate, `:Alice_BirthCertificate_Paper`, as the record's carrier and its `sources:authoritativeSource`. Alice scanned the paper, and the scan, `birth-certificate.pdf`, is a file of that graph: a `sources:Document` asserted there, and so her claim like every other value in it, which pictures the paper rather than carrying the record. The app read her legal and maiden names off the scan by OCR, and the record points to that `sources:Extraction` with `sources:derivedBy`.

She recently moved to Paradise, California, and the California DMV issued her a driver's license twice over: as a signed verifiable credential, `ca-dmv-license-credential.json`, and as the plastic card in her wallet. In the *Drivers License* pod's tool graph ([graph 79](<example/pod-spaces/Alice Walker (default)/Drivers License/Drivers License.databook.md#graph-79>)) the credential and the card are both carriers of the record, `:Alice_CA_DriversLicense`, and the credential is its authoritative source, since the DMV's signature on it can be checked. The app parsed the record's values from the credential. Alice also photographed the card's front, `drivers-license-front.png`; the photo pictures `:Alice_DriversLicense_Card`, the same card her *Things* pod records in her wallet (see [Possessions (Things)](#possessions-things) below), and corroborates the credential without deciding anything. Each pod's required `member` entry ([graph 24](<example/pod-spaces/Alice Walker (default)/Birth Certificate/Birth Certificate.databook.md#graph-24>), [graph 15](<example/pod-spaces/Alice Walker (default)/Drivers License/Drivers License.databook.md#graph-15>)) is just her bare given name.

Alice and Dave married in Austin, Texas, under a license the Travis County Clerk issued under Texas law. Alice keeps the certified copy of the license and certificate in a *Marriage License* pod and has entered what it says into the pod's tool graph ([graph 115](<example/pod-spaces/Alice Walker (default)/Marriage License/Marriage License.databook.md#graph-115>)), a `marriages:MarriageRecord` whose `pod:formTopic` is the marriage itself, `:Alice_Dave_Marriage`. The record names its two spouses through two `marriages:MarriageParty` nodes, one for `:Self` and one for `:Dave`, each carrying the names and details the license recorded for that applicant; Alice's name before marriage, Margery Alice Arnold, is the maiden name on her birth certificate. It also records the license number and dates, the ceremony location, officiant and witnesses, and the date the county recorded the marriage, and carries a scan of the certificate, `marriage-certificate.pdf`, as a file of the graph, so the scan is Alice's claim like the rest. As with her birth certificate, the certified paper copy is the record's carrier and its authoritative source, and the scan pictures it. Alice keeps the paper in her vault in the attic of her home in Paradise, and the graph says so: the certified copy is located in (`BFO_0000171`) the vault, the vault in the attic, and the attic in the house; Alice typed the record's values in while reading the scan. The officiant and witnesses are `mention:PersonMention` nodes, each carrying the name exactly as the license gives it. Alice confirmed that the two witnesses are her mother and her friend Bob, so their mentions also link to `:Paula_Arnold` and `:Bob_Johnson`; the officiant, Rev. Thomas Okafor, is not someone she keeps track of, so his mention is his name alone. Like the other two, the pod's required `member` entry ([graph 114](<example/pod-spaces/Alice Walker (default)/Marriage License/Marriage License.databook.md#graph-114>)) is just her bare given name.

All three pods' category tags, `podcat:BirthCertificate`, `podcat:DriversLicense` and `podcat:MarriageLicense`, are narrower than `podcat:State`, which is in turn narrower than `podcat:Government`, so Alice's Government view finds them without any of them carrying a Government tag of its own.

<p align="center"><img src="example/images/gov-state.png" alt="Government — State pods"></p>

### Passport and Social Security Number

Alice has a Social Security number (SSN) issued to her by the Social Security Administration, recorded in the *SSN* pod's tool graph ([graph 80](<example/pod-spaces/Alice Walker (default)/SSN/SSN.databook.md#graph-80>)). Similarly, she has a passport issued to her by the US Department of State, recorded in the *Passport* pod's tool graph ([graph 81](<example/pod-spaces/Alice Walker (default)/Passport/Passport.databook.md#graph-81>)). Each pod's required `member` entry ([graph 23](<example/pod-spaces/Alice Walker (default)/SSN/SSN.databook.md#graph-23>), [graph 19](<example/pod-spaces/Alice Walker (default)/Passport/Passport.databook.md#graph-19>)) is just her bare given name. `podcat:SSN` and `podcat:Passport` reach `podcat:Government` through `podcat:Federal`, so the same Government view gathers these two as well.

<p align="center"><img src="example/images/gov-federal.png" alt="Government — Federal pods"></p>

### Current and Former Homes

Alice lived in Boston until August 2025 and now lives in Paradise, CA. Her *Paradise* pod is tagged `podcat:Home`, and her *Boston* pod `podcat:Home` and `podcat:Former`, the qualifier that marks a pod as no longer current, so a search for `podcat:Home` finds both and a search for `podcat:Former` finds only Boston. Boston was tagged `podcat:Home` while she lived there, and adding that tag gave the pod the `residences:Residence` form tool `podcat:Home`'s template declares (see app-behavior.md's [Lazy Instantiation](app-behavior.md#lazy-instantiation)). When she moved she added `podcat:Former`, whose template declares no tool; the pod kept its Home tag and the form that came with it. Both pods carry a form tool: each `pod:member` entry ([graph 13](<example/pod-spaces/Alice Walker (default)/Boston/Boston.databook.md#graph-13>), [graph 18](<example/pod-spaces/Alice Walker (default)/Paradise/Paradise.databook.md#graph-18>)) is the usual bare given-name stub, and each tool graph carries the actual `residences:Residence` — Boston's in [graph 82](<example/pod-spaces/Alice Walker (default)/Boston/Boston.databook.md#graph-82>), Paradise's in [graph 83](<example/pod-spaces/Alice Walker (default)/Paradise/Paradise.databook.md#graph-83>).

The *Paradise* pod also carries a second form, the example's one pod with more than one. When Alice set up her gas and electric service in Paradise, she kept her PG&E account in the pod for the home it serves rather than in a pod of its own: she selected the pod, tapped **Add Tool**, and picked the Service Account form type, though `podcat:Home`'s template declares only the Residence form (see app-behavior.md's [Adding a Tool](app-behavior.md#adding-a-tool)). She could instead have given PG&E a pod of its own tagged `podcat:HomeProvider`, whose template supplies the same Service Account form. Its one graph ([graph 113](<example/pod-spaces/Alice Walker (default)/Paradise/Paradise.databook.md#graph-113>)) holds the account — service name, username, service URI and password — typed `sa:ServiceAccount` like her *Google* and *ATT* accounts. The two forms have different topics, the residence being about Alice herself and the new form about `:Alice_PGE_Account`, so the pod's derived subject is both together.

<p align="center"><img src="example/images/home.png" alt="Home pods"></p>

### Possessions (Things)

Alice, like everyone, owns (or borrows, or rents) zillions of things. A few of them are described in her *Things* pod (`podcat:Things`), in [graph 22](<example/pod-spaces/Alice Walker (default)/Things/Things.databook.md#graph-22>), which concentrates on cards: a plastic driver's license card, a payment card, a health insurance card, and a Social Security card. Alice also has a wallet, and keeps all four cards in it. She has a vehicle too — see [Vehicles](#vehicles) below. Everything else she owns is out of scope for this example.

Here are a few lines from [graph 22](<example/pod-spaces/Alice Walker (default)/Things/Things.databook.md#graph-22>):

```turtle
:Self persona:hasWallet :Alice_Wallet ;
    persona:hasPhysicalCard :Alice_HealthInsuranceCard ;   # in wallet
    persona:hasPhysicalCard :Alice_SSNCard ;               # in wallet
    persona:hasPhysicalCard :Alice_DriversLicense_Card ;   # in wallet
    persona:hasPhysicalCard :Alice_PaymentCard .           # in wallet

:Alice_DriversLicense_Card rdf:type persona:PhysicalDriversLicense ;
    BFO_0000171 :Alice_Wallet .                            # located in the wallet

:Alice_PaymentCard rdf:type persona:PhysicalPaymentCard ;
    BFO_0000171 :Alice_Wallet .                            # located in the wallet

:Alice_HealthInsuranceCard rdf:type persona:PhysicalHealthInsuranceCard ;
    BFO_0000171 :Alice_Wallet .                            # located in the wallet

:Alice_SSNCard rdf:type persona:PhysicalSocialSecurityCard ;
    BFO_0000171 :Alice_Wallet .                            # located in the wallet
```

#### Vehicles

Alice has a pod for her car, named *RAV4* after the car itself and tagged `podcat:Vehicles`. Since `podcat:Vehicles` is a top-level category beneath `podcat:Person`, a search for `podcat:Things` does not find it; a search for `podcat:Person` finds it together with the *Things* pod. Tagging it `podcat:Vehicles` gave it the form tool that concept's template declares, whose graph ([graph 63](<example/pod-spaces/Alice Walker (default)/RAV4/RAV4.databook.md#graph-63>)) records the car as a real `v:Vehicle` individual rather than a bare label: its vehicle type, make and model (real Wikidata individuals — Toyota and the Toyota RAV4), model year, VIN, color, body type, fuel type, drive wheel configuration, current odometer reading, and engine specification. Its required `member` entry ([graph 62](<example/pod-spaces/Alice Walker (default)/RAV4/RAV4.databook.md#graph-62>)) is the usual given-name stub. When Alice filled in the form, choosing "Toyota" as the make narrowed the model dropdown to Toyota's own vendored models before she picked "Toyota RAV4" (see app-behavior.md's [Form Fields from SHACL Shapes](app-behavior.md#form-fields-from-shacl-shapes)).

Here is a snippet from [graph 63](<example/pod-spaces/Alice Walker (default)/RAV4/RAV4.databook.md#graph-63>):

```turtle
:Alice_RAV4 rdf:type owl:NamedIndividual ,
                     vehicles:Vehicle ;
    rdfs:label "Alice Walker's RAV4"@en ;

    vehicles:hasVehicleType vehicles:Car ;
    vehicles:hasMake wd:Q53268 ;   # Toyota
    vehicles:hasModel wd:Q819982 ;  # Toyota RAV4
    vehicles:modelYear "2022"^^xsd:gYear ;
    vehicles:vehicleIdentificationNumber "JT3RWRFV1NU012345" ;
    vehicles:color "Silver" ;
    vehicles:bodyType "SUV" ;
    vehicles:fuelType "Gasoline" ;
    vehicles:driveWheelConfiguration "AWD" ;
    vehicles:hasOdometerReading :Alice_RAV4_Odometer ;
    vehicles:hasEngineSpecification :Alice_RAV4_Engine .
```

Paula has a car too, and Alice keeps track of it in a [*Honda*](<example/pod-spaces/Paula Arnold/Honda/Honda.databook.md>) pod in her space for Paula, tagged `podcat:Vehicles` like her own RAV4. Its form tool ([graph 108](<example/pod-spaces/Paula Arnold/Honda/Honda.databook.md#graph-108>)), the one the `podcat:Vehicles` template declares, records Paula's car, a 2015 Honda Fit; its required `member` entry ([graph 107](<example/pod-spaces/Paula Arnold/Honda/Honda.databook.md#graph-107>)) is the usual given-name stub. The two pods carry the same tag and the same form, and what tells the two cars apart is the pod space each sits in: one in Alice's default space, the other in her space for Paula, so a Vehicles search in either space finds only the one, and her all-spaces Vehicles view shows both (see [Pod Spaces](#pod-spaces) below).

<p align="center"><img src="example/images/vehicles.png" alt="Vehicles pods — RAV4 in Alice's default space, Honda in her space for Paula"></p>

### Caring for Ginger

Alice also has a cat, Ginger, and three pods about him, all three carrying her user tag #Ginger, which her all-spaces Ginger view searches for. The first is a [*Ginger*](<example/pod-spaces/Alice Walker (default)/Ginger/Ginger.databook.md>) pod for this specific pet, in Alice's default space and tagged `podcat:Pets`, the Person-branch concept for a pet in its owner's life. `podcat:Pets` sits under `podcat:Family` beside `podcat:ImmediateFamily`, so Alice's Family view, and a question to her Assistant about her family, finds Ginger along with Sophia and Paula. The other two belong to Ginger's own life, so Alice keeps them in her pod space for Ginger, rooted at `podcat:Pet` (see [Pod Spaces](#pod-spaces) above). Tagging it `podcat:Pets` gave it the form tool that concept's template declares, whose graph ([graph 37](<example/pod-spaces/Alice Walker (default)/Ginger/Ginger.databook.md#graph-37>)) records Ginger as a real `pets:Pet` individual rather than a bare label: his name, species (*Felis catus*, an NCBITaxon class IRI), breed (VBO's own "Mixed Breed (Cat)" class), birth date, and current body weight. Its required `member` entry ([graph 36](<example/pod-spaces/Alice Walker (default)/Ginger/Ginger.databook.md#graph-36>)) is the usual given-name stub.

<p align="center"><img src="example/images/pets.png" alt="Pets pods"></p>

The second is a [*Medical*](<example/pod-spaces/Ginger/Medical/Medical.databook.md>) pod (`podcat:PetMedications`, under `podcat:PetMedical` and `podcat:PetHealth` in the Pet branch) that Alice created and shared with Paula, who also helps look after Ginger. Its form tool, whose topic is Ginger, holds a record of his medications — a completed course of amoxicillin/clavulanate (brand name Clavamox, from Zoetis) and an ongoing daily glucosamine/chondroitin joint supplement ([tool graph 32](<example/pod-spaces/Ginger/Medical/Medical.databook.md#graph-32>)). The pod contains Alice's claims as a pod `member` in [graph 33](<example/pod-spaces/Ginger/Medical/Medical.databook.md#graph-33>) and Paula's claims as a pod `member` in [graph 57](<example/pod-spaces/Ginger/Medical/Medical.databook.md#graph-57>).

The third is a pod tagged `podcat:PetCareAndFeeding` (directly under `podcat:Pet`), which Alice also created and shared with Paula. She never gave it a name, so the app named it [*Untitled-1*](<example/pod-spaces/Ginger/Untitled-1/Untitled-1.databook.md>) (see app-behavior.md's [Naming, Renaming, and Sharing](app-behavior.md#naming-renaming-and-sharing)); its tags and its space say what it is. Its form tool, whose topic is again Ginger, holds Alice's day-to-day care instructions for him: his feeding schedule, his food, and where he sleeps ([tool graph 60](<example/pod-spaces/Ginger/Untitled-1/Untitled-1.databook.md#graph-60>)). The pod contains Alice's claims as a pod `member` in [graph 58](<example/pod-spaces/Ginger/Untitled-1/Untitled-1.databook.md#graph-58>) and Paula's claims as a pod `member` in [graph 59](<example/pod-spaces/Ginger/Untitled-1/Untitled-1.databook.md#graph-59>).

When Alice shares *Medical* with Paula, the invitation carries Alice's category tag `podcat:PetMedications` as a suggestion, which Paula may adopt or decline while joining, once she has chosen a Pet-rooted space of her own for the pod; nothing about Alice's space is sent, and Alice's "Ginger" user tag is never sent either. Paula creates a space of her own for Ginger, rooted at `podcat:Pet`, and chooses it, so her app offers `podcat:PetMedications`; had she chosen her default space, rooted at `podcat:Person`, the suggestion would not have been offered. Paula tags only by category: she accepts `podcat:PetMedications`, and later `podcat:PetCareAndFeeding` on *Untitled-1*, and adds no user tag to either. Because `podcat:PetMedications` is narrower than `podcat:PetHealth`, a search for Health in her space for Ginger then finds the pod. See app-behavior.md's [Joining a Pod](app-behavior.md#joining-a-pod) for the rule.

### Boston Hub Society

Alice is a member of the Boston Hub Society, an informal professional networking society. In our example BHS runs a PDN node of its own, allowing it to participate directly in Alice's *Boston Hub Society* pod alongside Alice and Bob through the service it provides: what joins the pod is `:BHS_Service`, the `s:ServiceProvider` the society provides, carrying `s:providedBy :BHS` (see [Service Ontology](README.md#service-ontology)). The pod has three members. Alice maintains her BHS profile in [graph 14](<example/pod-spaces/Alice Walker (default)/Boston Hub Society/Boston Hub Society.databook.md#graph-14>). Bob, another member, keeps his own profile updated in [graph 3](<example/pod-spaces/Alice Walker (default)/Boston Hub Society/Boston Hub Society.databook.md#graph-03>). BHS contributes the identity it presents in [graph 1](<example/pod-spaces/Alice Walker (default)/Boston Hub Society/Boston Hub Society.databook.md#graph-01>): that graph's subject is `:BHS_Service`, but its claimant is `:BHS`, the organization, since the society is the party really making the claim. BHS also claims the pod's one tool graph — its own organizational profile, recording that the society currently has 80 members and where its website lives ([graph 92](<example/pod-spaces/Alice Walker (default)/Boston Hub Society/Boston Hub Society.databook.md#graph-92>)). That tool's topic is what makes the pod's derived subject `:BHS` alone, rather than the set of all three member subjects (see integrity.md's YAML-4). The template pod for `bhscat:BostonHubSociety` declares that form tool, naming its shape up front — `pod:formShape oshapes:OrganizationShape` — so Alice's pod gained it when she tagged it.

This pod is also the worked example of a **category extension**. Its category tag is not a concept of `podcat:PodCategoryScheme` at all but `bhscat:BostonHubSociety`, published in `pod-category-ext/boston-hub-society.ttl` — the society's own SKOS scheme, linked to the app's taxonomy by `skos:broadMatch podcat:Groups`. That link does two jobs. It puts the pod in Alice's Groups view beside the Chestnut Hill Village Association, though its tag has no `skos:broader` link into the core scheme at all. And when the pod is shared with someone whose app lacks the extension, the invitation suggests `podcat:Groups` in place of the concept that app cannot read. The extension's template pod names `bhsshapes:MemberShape` as its `pod:memberShape`, making this the one pod in the example whose member graphs are validated against something other than `pshapes:ContactInfoShape`: the society's own two-page member directory form, which asks for schooling, industry, family, and career history alongside the usual contact details.

The bundle publishes four things, and `pod-categories.ttl` and `pod-category-templates.ttl` change for none of them:

| Term | What it is |
|---|---|
| `bhscat:BostonHubSocietyScheme` | the society's own `skos:ConceptScheme` |
| `bhscat:BostonHubSociety` | the concept, `skos:broadMatch podcat:Groups` |
| `bhscat:BostonHubSocietyTemplatePod` | the template pod, naming `bhsshapes:MemberShape` as its `pod:memberShape`; its declared tool is unchanged from `ctpl:GroupsTemplatePod`'s |
| `bhsshapes:MemberShape` | the member shape, in `pod-category-ext/shacl/boston-hub-society-shacl.ttl` |

The extension introduces no vocabulary of its own — every field its shape constrains comes from CCO, `persona.ttl`, `persona-ext/directory-profile.ttl`, or `other/education.ttl`. What belongs to the society is the constraints: a FamilyName required exactly once where `pshapes:ContactInfoShape` requires none, `dp:industry` restricted to the form's 19 values, and at most one `education:EducationRecord` per level for its single High School and College rows. Its one job-function answer is the exception that proves the rule: `dp:jobFunction`'s 23 permitted values are the US Standard Occupational Classification's job families, which are not the society's to vary, so `bhsshapes:MemberShape` caps the answer at one and leaves the list to `dpshapes:DirectoryProfileShape`. For the mechanism itself, see [Category Extensions](README.md#category-extensions).

The pod also carries the completed form itself as an **attachment** — `Personal Page for BHS 2026 Directory (Alice Walker).pdf` — which every member of the pod receives and which no graph claims. (In this repo's development scaffolding it sits in the pod's own `_attachment-files` folder.) Its answers are the same ones [graph 14](<example/pod-spaces/Alice Walker (default)/Boston Hub Society/Boston Hub Society.databook.md#graph-14>) carries as RDF, field for field, so the pod holds the paper and the data side by side: the questions and Alice's handwritten answers in its Attachments area, the same answers structured and validated in its member graph.

<p align="center"><img src="example/images/groups.png" alt="Groups pods"></p>

### Chestnut Hill Village Association

The second pod in the same diagram is Alice's neighborhood association — the homeowners on the three streets that make up Chestnut Hill Village. It shares the Groups view with the Boston Hub Society, but carries the core `podcat:Groups` category tag rather than an extension concept, and it is the opposite case in one respect: the association runs no PDN node of its own, so nothing joins the pod on its behalf and Alice enters its profile herself. Its tool's topic — the association as an `o:Organization` in its own right, with the number of households it covers and its public website — is therefore claimed by `:Self` ([graph 101](<example/pod-spaces/Alice Walker (default)/Chestnut Hill Village Association/Chestnut Hill Village Association.databook.md#graph-101>)), whereas BHS claims its own equivalent (graph 92). Alongside Alice's own profile ([graph 9](<example/pod-spaces/Alice Walker (default)/Chestnut Hill Village Association/Chestnut Hill Village Association.databook.md#graph-09>)), two of her neighbors are members who keep their own profiles updated from their own instances of the app: Marcy ([graph 45](<example/pod-spaces/Alice Walker (default)/Chestnut Hill Village Association/Chestnut Hill Village Association.databook.md#graph-45>)) and Henry ([graph 100](<example/pod-spaces/Alice Walker (default)/Chestnut Hill Village Association/Chestnut Hill Village Association.databook.md#graph-100>)). The topic still governs the derived subject, so this pod is about `:CHVA` rather than about its three members (see integrity.md's YAML-4). What the association actually does day to day — its recommended contractors (plumbers, electricians, lawn care and the like), the dates of its annual in-person meeting and its annual spring cleanup event, the name of the current president, and its annual dues — is free text rather than modeled data, and lives in the pod's note (see app-behavior.md's [Note Area](app-behavior.md#note-area)) rather than in any of its graphs — in this repo's scaffolding, the [`Chestnut Hill Village Association.md`](<example/pod-spaces/Alice Walker (default)/Chestnut Hill Village Association/Chestnut Hill Village Association.md>) file beside its DataBook. It is the example's one substantial note. The only other note with content is the *Fred Flintstone* pod's, a two-item to-do list Alice and Fred keep between them; every other pod here carries its content in graphs alone, and so has no note file.

### Planning a Trip with an Agent

Alice is planning a trip with her spouse Dave, with help from her own Assistant. She has created a pod for this specific trip — *Kyoto Trip 2027*, tagged `podcat:Trips`, which gave it the itinerary form tool that concept's template declares. Dave declined the suggested `podcat:Trips` when he joined and tagged the pod `#Kyoto`; the itinerary tool reached him all the same, since a tool is shared content and a tag is not. Its two members are Alice ([graph 66](<example/pod-spaces/Alice Walker (default)/Kyoto Trip 2027/Kyoto Trip 2027.databook.md#graph-66>)) and Dave ([graph 68](<example/pod-spaces/Alice Walker (default)/Kyoto Trip 2027/Kyoto Trip 2027.databook.md#graph-68>)).

The trip itself is backed by one form tool whose topic is `:Kyoto_Trip_2027`, holding two graphs, one per member, each claimed from a different side: Alice's own draft itinerary ([graph 69](<example/pod-spaces/Alice Walker (default)/Kyoto Trip 2027/Kyoto Trip 2027.databook.md#graph-69>)) and Dave's own contribution ([graph 91](<example/pod-spaces/Alice Walker (default)/Kyoto Trip 2027/Kyoto Trip 2027.databook.md#graph-91>)) — reaching `pod:formGraph`'s cap of one graph per member (see README.md's [Tools](README.md#tools) section). It is one of the example's two tools holding graphs from more than one claimant — one topic, two claims about it; the other is the *Citibank* pod's, whose graphs 75 and 76 are claimed by Alice and by Citibank.

Alice works out her itinerary with her Assistant in the secret Assistant chat. Since Dave can see her entry, the Assistant works in a draft of it, revising the draft turn by turn where only Alice sees it; when she is happy with it she publishes the draft, and it becomes graph 69, written as her (see assistant.md's [Overview](assistant.md#overview), [How a Turn Is Applied](assistant.md#how-a-turn-is-applied) and [Drafts](assistant.md#drafts)). Alice's Assistant is not a member of the *Kyoto Trip 2027* pod and appears in none of its graphs: graph 69 is Alice's claim, so no `s:Assistant` individual occurs anywhere in the example.

<p align="center"><img src="example/images/travel.png" alt="Travel pods"></p>

### Travel Providers

Alongside her trips, Alice keeps a pod per travel provider she books with, each tagged `podcat:TravelProvider`; since both that concept and `podcat:Trips` are narrower than `podcat:Travel`, a search for `podcat:Travel` gathers the providers and the trips together. Her [Hilton](<example/pod-spaces/Alice Walker (default)/Hilton/Hilton.databook.md>) pod is the one worked example: a single form tool whose graph ([graph 84](<example/pod-spaces/Alice Walker (default)/Hilton/Hilton.databook.md#graph-84>)) carries her Hilton Honors account — username, password, service URI, and `sa:loyaltyProgramID`, her membership number. `podcat:TravelProvider` declares a form tool carrying `pod:formShape sashapes:ServiceAccountShape`, so that tool is template-driven: [Lazy Instantiation](app-behavior.md#lazy-instantiation) gives the pod the tool from the start and stamps the graph's `pod:shape` straight from that shape. Its required `member` entry ([graph 99](<example/pod-spaces/Alice Walker (default)/Hilton/Hilton.databook.md#graph-99>)) is the usual given-name stub.

The pod carries no user tag, and needs none: `sa:loyaltyProgramID` in its own tool graph is what makes it findable. Asking for every pod where Alice holds a loyalty program is a search for that property, which returns this pod without anyone having had to label it — see [Finding Pods by Property](app-behavior.md#finding-pods-by-property) in app-behavior.md, and [Tags](README.md#tags) for the cases a property search cannot reach.

## Pods Mentioned

A summary of all thirty-five pods under `example/pod-spaces/`, grouped by the subsection that describes each. User tags and pod spaces are Alice's own and secret to her; a pod with no space noted sits in her default space.

| Subsection | Name | Pod DataBook | Subject(s) | Category Tag | Space | User Tags | Graphs |
|---|---|---|---|---|---|---|---|
| Bob, Fred and Pebbles | Bob Johnson | [Bob Johnson.databook.md](<example/pod-spaces/Alice Walker (default)/Bob Johnson/Bob Johnson.databook.md>) {16} | Self, Bob Johnson | `podcat:Others` | — | — | 2, 4, 8, 12 |
| Bob, Fred and Pebbles | Fred Flintstone | [Fred Flintstone.databook.md](<example/pod-spaces/Alice Walker (default)/Fred Flintstone/Fred Flintstone.databook.md>) {17} | Self, Fred Flintstone | `podcat:Others` | — | — | 29, 31 |
| Bob, Fred and Pebbles | Pebbles Flintstone | [Pebbles Flintstone.databook.md](<example/pod-spaces/Alice Walker (default)/Pebbles Flintstone/Pebbles Flintstone.databook.md>) {59} | Pebbles Flintstone | `podcat:Others` | — | — | 116, 117 |
| Taking Care of Sophia | Sophia Walker | [Sophia Walker.databook.md](<example/pod-spaces/Alice Walker (default)/Sophia Walker/Sophia Walker.databook.md>) {12} | Sophia Walker | `podcat:ImmediateFamily` | — | "Sophia" | 5, 7, 21 |
| Taking Care of Sophia | Sophia's Health | [Sophia's Health.databook.md](<example/pod-spaces/Sophia Walker/Sophia's Health/Sophia's Health.databook.md>) {13} | Sophia Walker | `podcat:HealthWellness` | Sophia Walker | "Sophia" | 17, 35 |
| Taking Care of Sophia | Jane Starostina | [Jane Starostina.databook.md](<example/pod-spaces/Sophia Walker/Jane Starostina/Jane Starostina.databook.md>) {14} | Jane Starostina | `podcat:PrimaryCarePhysician` | Sophia Walker | "Sophia" | 25, 34 |
| Taking Care of Sophia | Medical Appointment | [Appointment.databook.md](<example/pod-spaces/Sophia Walker/Appointment/Appointment.databook.md>) {15} | Sophia Walker | `podcat:MedicalAppointment` | Sophia Walker | "Sophia" | 26, 28, 30 |
| Working for Acme | Acme | [Acme.databook.md](<example/pod-spaces/Alice Walker (default)/Acme/Acme.databook.md>) {35} | Acme | `podcat:Work` | — | "Acme" | 53, 94 |
| Working for Acme | Alice Walker | [Alice Walker.databook.md](<example/pod-spaces/Acme/Alice Walker/Alice Walker.databook.md>) {18} | Self | `podcat:Employees` | Acme | "Acme" | 10 |
| Working for Acme | Paula Arnold | [Paula Arnold.databook.md](<example/pod-spaces/Alice Walker (default)/Paula Arnold/Paula Arnold.databook.md>) {19} | Paula Arnold | `podcat:ImmediateFamily` | — | "Acme" | 6, 20 |
| Service Providers | Google | [Google.databook.md](<example/pod-spaces/Alice Walker (default)/Google/Google.databook.md>) {3} | Alice's Google Account | `podcat:Companies` | — | — | 16, 73 |
| Service Providers | ATT | [ATT.databook.md](<example/pod-spaces/Alice Walker (default)/ATT/ATT.databook.md>) {2} | Alice's AT&T Account | `podcat:Companies` | — | — | 11, 74 |
| Backing Up Pods | Arca | [Arca.databook.md](<example/pod-spaces/Alice Walker (default)/Arca/Arca.databook.md>) {50} | Alice's Arca Account | `podcat:Companies` | — | — | 95, 96, 97 |
| Storing and Presenting Credentials | PRIVO | [PRIVO.databook.md](<example/pod-spaces/Alice Walker (default)/PRIVO/PRIVO.databook.md>) {53} | Self, PRIVO's site | `podcat:IdVerification` | — | — | 102, 103 |
| Storing and Presenting Credentials | Facenook | [Facenook.databook.md](<example/pod-spaces/Alice Walker (default)/Facenook/Facenook.databook.md>) {54} | Alice's Facenook Account | `podcat:Companies` | — | — | 104, 105, 106 |
| Checking Account and Debit Card | Citibank | [Citibank.databook.md](<example/pod-spaces/Alice Walker (default)/Citibank/Citibank.databook.md>) {4} | Self | `podcat:BankingPayments` | — | — | 27, 75, 76, 77 |
| Birth Certificate, Driver's License and Marriage License | Birth Certificate | [Birth Certificate.databook.md](<example/pod-spaces/Alice Walker (default)/Birth Certificate/Birth Certificate.databook.md>) {10} | Self | `podcat:BirthCertificate` | — | — | 24, 78 |
| Birth Certificate, Driver's License and Marriage License | Drivers License | [Drivers License.databook.md](<example/pod-spaces/Alice Walker (default)/Drivers License/Drivers License.databook.md>) {9} | Self | `podcat:DriversLicense` | — | — | 15, 79 |
| Birth Certificate, Driver's License and Marriage License | Marriage License | [Marriage License.databook.md](<example/pod-spaces/Alice Walker (default)/Marriage License/Marriage License.databook.md>) {58} | Alice and Dave's marriage | `podcat:MarriageLicense` | — | — | 114, 115 |
| Passport and Social Security Number | Passport | [Passport.databook.md](<example/pod-spaces/Alice Walker (default)/Passport/Passport.databook.md>) {5} | Self | `podcat:Passport` | — | — | 19, 81 |
| Passport and Social Security Number | SSN | [SSN.databook.md](<example/pod-spaces/Alice Walker (default)/SSN/SSN.databook.md>) {6} | Self | `podcat:SSN` | — | — | 23, 80 |
| Current and Former Homes | Boston | [Boston.databook.md](<example/pod-spaces/Alice Walker (default)/Boston/Boston.databook.md>) {7} | Self | `podcat:Home`, `podcat:Former` | — | — | 13, 82 |
| Current and Former Homes | Paradise | [Paradise.databook.md](<example/pod-spaces/Alice Walker (default)/Paradise/Paradise.databook.md>) {8} | Self, Alice's PG&E Account | `podcat:Home` | — | — | 18, 83, 113 |
| Possessions (Things) | Things | [Things.databook.md](<example/pod-spaces/Alice Walker (default)/Things/Things.databook.md>) {11} | Self | `podcat:Things` | — | — | 22 |
| Pod Spaces | Marcus Bell | [Marcus Bell.databook.md](<example/pod-spaces/Alice Walker (default)/Marcus Bell/Marcus Bell.databook.md>) {56} | Marcus Bell | `podcat:PrimaryCarePhysician` | — | — | 109, 110 |
| Pod Spaces | Ruth Alvarez | [Ruth Alvarez.databook.md](<example/pod-spaces/Paula Arnold/Ruth Alvarez/Ruth Alvarez.databook.md>) {57} | Ruth Alvarez | `podcat:PrimaryCarePhysician` | Paula Arnold | — | 111, 112 |
| Vehicles | RAV4 | [RAV4.databook.md](<example/pod-spaces/Alice Walker (default)/RAV4/RAV4.databook.md>) {44} | Alice's RAV4 | `podcat:Vehicles` | — | — | 62, 63 |
| Vehicles | Honda | [Honda.databook.md](<example/pod-spaces/Paula Arnold/Honda/Honda.databook.md>) {55} | Paula's Honda | `podcat:Vehicles` | Paula Arnold | — | 107, 108 |
| Caring for Ginger | Ginger | [Ginger.databook.md](<example/pod-spaces/Alice Walker (default)/Ginger/Ginger.databook.md>) {41} | Ginger | `podcat:Pets` | — | "Ginger" | 36, 37 |
| Caring for Ginger | Medical | [Medical.databook.md](<example/pod-spaces/Ginger/Medical/Medical.databook.md>) {40} | Ginger | `podcat:PetMedications` | — | "Ginger" | 32, 33, 57 |
| Caring for Ginger | Untitled-1 | [Untitled-1.databook.md](<example/pod-spaces/Ginger/Untitled-1/Untitled-1.databook.md>) {42} | Ginger | `podcat:PetCareAndFeeding` | — | "Ginger" | 58, 59, 60 |
| Boston Hub Society | Boston Hub Society | [Boston Hub Society.databook.md](<example/pod-spaces/Alice Walker (default)/Boston Hub Society/Boston Hub Society.databook.md>) {1} | BHS | `bhscat:BostonHubSociety` | — | — | 1, 3, 14, 92 |
| Chestnut Hill Village Association | Chestnut Hill Village Association | [Chestnut Hill Village Association.databook.md](<example/pod-spaces/Alice Walker (default)/Chestnut Hill Village Association/Chestnut Hill Village Association.databook.md>) {27} | CHVA | `podcat:Groups` | — | — | 9, 45, 100, 101 |
| Planning a Trip with an Agent | Kyoto Trip 2027 | [Kyoto Trip 2027.databook.md](<example/pod-spaces/Alice Walker (default)/Kyoto Trip 2027/Kyoto Trip 2027.databook.md>) {47} | Kyoto Trip 2027 | `podcat:Trips` | — | — | 66, 68, 69, 91 |
| Travel Providers | Hilton | [Hilton.databook.md](<example/pod-spaces/Alice Walker (default)/Hilton/Hilton.databook.md>) {52} | Alice's Hilton Honors Account | `podcat:TravelProvider` | — | — | 84, 99 |

## Graphs

The graphs in the table below are *about* Alice and claimed *by* Alice. The "Pod DataBook" link jumps straight to each graph's own `### Graph NN` section inside its owning pod-databook file under `example/pod-spaces/`. See [pod-databook.md](pod-databook.md#body-structure) for that body structure. The Category Tag column in this and the following tables gives Alice's own category tag on the owning pod; a pod's tags are per-member, so another member of a shared pod may tag it differently.

| #  | Pod DataBook                                                                          | Category Tag | Key data                                                         | Diagram |
|--- |:--------------------------------------------------------------------------------------|:-------------|:-----------------------------------------------------------------|:--------|
| 9  | [Chestnut Hill Village Association.databook.md](<example/pod-spaces/Alice Walker (default)/Chestnut Hill Village Association/Chestnut Hill Village Association.databook.md#graph-09>) {27} | `podcat:Groups` | Alice's Chestnut Hill Village Association profile — the name she goes by with her neighbors, the email the association's mailing list reaches her at, and her association social network, whose members are Marcy and Henry | [view](example/graphs/images/graph-09.png) |
| 10 | [Alice Walker.databook.md](<example/pod-spaces/Acme/Alice Walker/Alice Walker.databook.md#graph-10>) {18} | `podcat:Employees`     | Contact info — given name, family name, email, phone, employer  | [view](example/graphs/images/graph-10.png) |
| 11 | [ATT.databook.md](<example/pod-spaces/Alice Walker (default)/ATT/ATT.databook.md#graph-11>) {2}                     | `podcat:Companies`    | The ATT pod's required member entry — carries her given name (required by `ContactInfoShape`, the template's `pod:memberShape`), plus an optional organization name and email          | [view](example/graphs/images/graph-11.png) |
| 12 | [Bob Johnson.databook.md](<example/pod-spaces/Alice Walker (default)/Bob Johnson/Bob Johnson.databook.md#graph-12>) {16}                     | `podcat:Others`       | Alice's 1:1 graph with Bob; social network with Bob as member  | [view](example/graphs/images/graph-12.png)|
| 13 | [Boston.databook.md](<example/pod-spaces/Alice Walker (default)/Boston/Boston.databook.md#graph-13>) {7}               | `podcat:Home`, `podcat:Former` | The Boston pod's required member entry — carries her given name (required by `ContactInfoShape`, the template's `pod:memberShape`)          | [view](example/graphs/images/graph-13.png) |
| 14  | [Boston Hub Society.databook.md](<example/pod-spaces/Alice Walker (default)/Boston Hub Society/Boston Hub Society.databook.md#graph-14>) {1}                     | `bhscat:BostonHubSociety` | BHS directory profile: name, employer, addresses, phones, emails, plus her directory answers — `dp:memberSince`, `dp:sponsoredBy` (a `mention:PersonMention`, name only), two `dp:industry` values, a `dp:jobFunction` of "Computer and Mathematical" on the Occupation Role she bears, schooling (each school a name-only `mention:OrganizationMention`), career history, family (her `dp:spousePartner` mention linked to `:Dave`), hometown and goals — and her hobbies | [view](example/graphs/images/graph-14.png)|
| 15 | [Drivers License.databook.md](<example/pod-spaces/Alice Walker (default)/Drivers License/Drivers License.databook.md#graph-15>) {9} | `podcat:DriversLicense`      | The Drivers License pod's required member entry — carries her given name (required by `ContactInfoShape`, the template's `pod:memberShape`) | [view](example/graphs/images/graph-15.png) |
| 16 | [Google.databook.md](<example/pod-spaces/Alice Walker (default)/Google/Google.databook.md#graph-16>) {3}               | `podcat:Companies`    | The Google pod's required member entry — carries her given name (required by `ContactInfoShape`, the template's `pod:memberShape`), plus an optional organization name and email          | [view](example/graphs/images/graph-16.png) |
| 18 | [Paradise.databook.md](<example/pod-spaces/Alice Walker (default)/Paradise/Paradise.databook.md#graph-18>) {8}           | `podcat:Home` | The Paradise pod's required member entry — carries her given name (required by `ContactInfoShape`, the template's `pod:memberShape`) | [view](example/graphs/images/graph-18.png) |
| 19 | [Passport.databook.md](<example/pod-spaces/Alice Walker (default)/Passport/Passport.databook.md#graph-19>) {5}             | `podcat:Passport`    | The Passport pod's required member entry — carries her given name (required by `ContactInfoShape`, the template's `pod:memberShape`) | [view](example/graphs/images/graph-19.png) |
| 20 | [Paula Arnold.databook.md](<example/pod-spaces/Alice Walker (default)/Paula Arnold/Paula Arnold.databook.md#graph-20>) {19}                   | `podcat:ImmediateFamily`    | Acme employee graph; company email; works with Paula           | [view](example/graphs/images/graph-20.png)|
| 21 | [Sophia Walker.databook.md](<example/pod-spaces/Alice Walker (default)/Sophia Walker/Sophia Walker.databook.md#graph-21>) {12}   | `podcat:ImmediateFamily`       | Alice as a family member; family social network with Sophia and Dave                       | [view](example/graphs/images/graph-21.png) |
| 22 | [Things.databook.md](<example/pod-spaces/Alice Walker (default)/Things/Things.databook.md#graph-22>) {11}     | `podcat:Things`  | Wallet (driver's license card `:Alice_DriversLicense_Card` + payment card + health ins. card + SSN card)  | [view](example/graphs/images/graph-22.png) |
| 23 | [SSN.databook.md](<example/pod-spaces/Alice Walker (default)/SSN/SSN.databook.md#graph-23>) {6}                     | `podcat:SSN`      | The SSN pod's required member entry — carries her given name (required by `ContactInfoShape`, the template's `pod:memberShape`) | [view](example/graphs/images/graph-23.png) |
| 24 | [Birth Certificate.databook.md](<example/pod-spaces/Alice Walker (default)/Birth Certificate/Birth Certificate.databook.md#graph-24>) {10} | `podcat:BirthCertificate`        | The Birth Certificate pod's required member entry — carries her given name (required by `ContactInfoShape`, the template's `pod:memberShape`) | [view](example/graphs/images/graph-24.png) |
| 29 | [Fred Flintstone.databook.md](<example/pod-spaces/Alice Walker (default)/Fred Flintstone/Fred Flintstone.databook.md#graph-29>) {17}                     | `podcat:Others`       | Alice's 1:1 graph with Fred; social network with Fred as member; the files `file 1.md` and `file 2.md`  | [view](example/graphs/images/graph-29.png) |
| 30 | [Appointment.databook.md](<example/pod-spaces/Sophia Walker/Appointment/Appointment.databook.md#graph-30>) {15} | `podcat:MedicalAppointment`       | Alice's own self-claimed contact info — the other of this pod's two members, alongside Dave (graph 28)           | [view](example/graphs/images/graph-30.png) |
| 33 | [Medical.databook.md](<example/pod-spaces/Ginger/Medical/Medical.databook.md#graph-33>) {40} | `podcat:PetMedications`     | The Medical pod's required member entry — carries her given name (required by `ContactInfoShape`, the template's `pod:memberShape`), plus an optional organization name and email          | [view](example/graphs/images/graph-33.png) |
| 34 | [Jane Starostina.databook.md](<example/pod-spaces/Sophia Walker/Jane Starostina/Jane Starostina.databook.md#graph-34>) {14} | `podcat:PrimaryCarePhysician`     | The Jane Starostina pod's required member entry — carries her given name (required by `ContactInfoShape`, the template's `pod:memberShape`)          | [view](example/graphs/images/graph-34.png) |
| 35 | [Sophia's Health.databook.md](<example/pod-spaces/Sophia Walker/Sophia's Health/Sophia's Health.databook.md#graph-35>) {13} | `podcat:HealthWellness`     | The Sophia's Health pod's required member entry — carries her given name (required by `ContactInfoShape`, the template's `pod:memberShape`)          | [view](example/graphs/images/graph-35.png) |
| 36 | [Ginger.databook.md](<example/pod-spaces/Alice Walker (default)/Ginger/Ginger.databook.md#graph-36>) {41} | `podcat:Pets`     | The Ginger pod's required member entry — carries her given name (required by `ContactInfoShape`, the template's `pod:memberShape`), plus an optional organization name and email          | [view](example/graphs/images/graph-36.png) |
| 53 | [Acme.databook.md](<example/pod-spaces/Alice Walker (default)/Acme/Acme.databook.md#graph-53>) {35} | `podcat:Work` | The Acme pod's required `member` entry — Alice's given-name stub; the pod's subject, Alice's employer, is carried by its tool graph (graph 94) rather than by this stub | [view](example/graphs/images/graph-53.png) |
| 58 | [Untitled-1.databook.md](<example/pod-spaces/Ginger/Untitled-1/Untitled-1.databook.md#graph-58>) {42} | `podcat:PetCareAndFeeding`     | The Untitled-1 pod's required member entry — carries her given name (required by `ContactInfoShape`, the template's `pod:memberShape`)          | [view](example/graphs/images/graph-58.png) |
| 62 | [RAV4.databook.md](<example/pod-spaces/Alice Walker (default)/RAV4/RAV4.databook.md#graph-62>) {44} | `podcat:Vehicles`     | The RAV4 pod's required member entry — carries her given name (required by `ContactInfoShape`, the template's `pod:memberShape`), plus an optional organization name and email          | [view](example/graphs/images/graph-62.png) |
| 66 | [Kyoto Trip 2027.databook.md](<example/pod-spaces/Alice Walker (default)/Kyoto Trip 2027/Kyoto Trip 2027.databook.md#graph-66>) {47} | `podcat:Trips` | Alice's bare given-name claim, extended with her social network link to Dave — one of the Kyoto Trip pod's two required member entries | [view](example/graphs/images/graph-66.png) |
| 77 | [Citibank.databook.md](<example/pod-spaces/Alice Walker (default)/Citibank/Citibank.databook.md#graph-77>) {4} | `podcat:BankingPayments` | The Citibank pod's second required member entry, claimed by and about Alice — a minimal given-name stub, so `:Self` is a genuine member of the pod alongside `:Citibank_Service` (graph 27), plus her own notes about Citibank as an institution, asserted on `:Citibank` | [view](example/graphs/images/graph-77.png) |
| 78 | [Birth Certificate.databook.md](<example/pod-spaces/Alice Walker (default)/Birth Certificate/Birth Certificate.databook.md#graph-78>) {10} | `podcat:BirthCertificate` | Alice's Texas birth certificate — legal names, maiden name; typed `idoc:BirthCertificate`. The paper certificate carries the record and is its authoritative source; the file `birth-certificate.pdf`, a scan the values were read from by OCR, represents the paper | [view](example/graphs/images/graph-78.png) |
| 79 | [Drivers License.databook.md](<example/pod-spaces/Alice Walker (default)/Drivers License/Drivers License.databook.md#graph-79>) {9} | `podcat:DriversLicense` | California driver's license — legal name, DOB, DL#, expiry, photo; typed `idoc:DriversLicense`. The DMV's credential `ca-dmv-license-credential.json` and the plastic card both carry the record, and the credential, which the values were parsed from, is its authoritative source; the file `drivers-license-front.png`, a photo of the card, represents the card | [view](example/graphs/images/graph-79.png) |
| 80 | [SSN.databook.md](<example/pod-spaces/Alice Walker (default)/SSN/SSN.databook.md#graph-80>) {6} | `podcat:SSN` | Social security number (SSN) | [view](example/graphs/images/graph-80.png) |
| 81 | [Passport.databook.md](<example/pod-spaces/Alice Walker (default)/Passport/Passport.databook.md#graph-81>) {5} | `podcat:Passport` | US passport — legal name, DOB, passport#, issue/expiry, place of birth, gender marker, photo; typed `idoc:Passport` | [view](example/graphs/images/graph-81.png) |
| 82 | [Boston.databook.md](<example/pod-spaces/Alice Walker (default)/Boston/Boston.databook.md#graph-82>) {7} | `podcat:Home`, `podcat:Former` | Previous address — Boston, MA (2020–2025) with temporal interval; typed `residences:Residence` | [view](example/graphs/images/graph-82.png) |
| 83 | [Paradise.databook.md](<example/pod-spaces/Alice Walker (default)/Paradise/Paradise.databook.md#graph-83>) {8} | `podcat:Home` | Current address — Paradise, CA (2025–present); typed `residences:Residence` | [view](example/graphs/images/graph-83.png) |
| 95 | [Arca.databook.md](<example/pod-spaces/Alice Walker (default)/Arca/Arca.databook.md#graph-95>) {50}               | `podcat:Companies`    | The Arca pod's own `:Self` member entry — carries her given name (required by `ContactInfoShape`, the template's `pod:memberShape`)          | [view](example/graphs/images/graph-95.png) |
| 99 | [Hilton.databook.md](<example/pod-spaces/Alice Walker (default)/Hilton/Hilton.databook.md#graph-99>) {52} | `podcat:TravelProvider` | The Hilton pod's required `member` entry, claimed by and about Alice — her given name, satisfying `ContactInfoShape` | [view](example/graphs/images/graph-99.png) |
| 102 | [PRIVO.databook.md](<example/pod-spaces/Alice Walker (default)/PRIVO/PRIVO.databook.md#graph-102>) {53} | `podcat:IdVerification` | The PRIVO pod's own `:Self` member entry — carries her given name (required by `ContactInfoShape`, `pod:memberShape`) | [view](example/graphs/images/graph-102.png) |
| 104 | [Facenook.databook.md](<example/pod-spaces/Alice Walker (default)/Facenook/Facenook.databook.md#graph-104>) {54} | `podcat:Companies` | The Facenook pod's own `:Self` member entry — carries her given name (required by `ContactInfoShape`, `pod:memberShape`) | [view](example/graphs/images/graph-104.png) |
| 107 | [Honda.databook.md](<example/pod-spaces/Paula Arnold/Honda/Honda.databook.md#graph-107>) {55} | `podcat:Vehicles` | The required `member` entry of the Honda pod in Alice's space for Paula — her given name (required by `ContactInfoShape`, the template's `pod:memberShape`) | [view](example/graphs/images/graph-107.png) |
| 109 | [Marcus Bell.databook.md](<example/pod-spaces/Alice Walker (default)/Marcus Bell/Marcus Bell.databook.md#graph-109>) {56} | `podcat:PrimaryCarePhysician` | The Marcus Bell pod's required `member` entry — Alice's given-name stub | [view](example/graphs/images/graph-109.png) |
| 111 | [Ruth Alvarez.databook.md](<example/pod-spaces/Paula Arnold/Ruth Alvarez/Ruth Alvarez.databook.md#graph-111>) {57} | `podcat:PrimaryCarePhysician` | The Ruth Alvarez pod's required `member` entry — Alice's given-name stub | [view](example/graphs/images/graph-111.png) |
| 114 | [Marriage License.databook.md](<example/pod-spaces/Alice Walker (default)/Marriage License/Marriage License.databook.md#graph-114>) {58} | `podcat:MarriageLicense` | The Marriage License pod's required `member` entry — carries her given name (required by `ContactInfoShape`, the template's `pod:memberShape`) | [view](example/graphs/images/graph-114.png) |
| 116 | [Pebbles Flintstone.databook.md](<example/pod-spaces/Alice Walker (default)/Pebbles Flintstone/Pebbles Flintstone.databook.md#graph-116>) {59} | `podcat:Others` | The Pebbles Flintstone pod's required `member` entry — carries her given name (required by `ContactInfoShape`, the template's `pod:memberShape`) and her social network with Pebbles as member | [view](example/graphs/images/graph-116.png) |

The following table lists graphs that are *about* Alice but claimed by others.

| #  | Pod DataBook                                                                         | Category Tag | Key data                             | Diagram |
|--- |:-------------------------------------------------------------------------------------|:-------------|:-------------------------------------|:--------|
| 8  | [Bob Johnson.databook.md](<example/pod-spaces/Alice Walker (default)/Bob Johnson/Bob Johnson.databook.md#graph-08>) {16}                         | `podcat:Others`            | Alice as seen by Bob                 | [view](example/graphs/images/graph-08.png)|
| 76 | [Citibank.databook.md](<example/pod-spaces/Alice Walker (default)/Citibank/Citibank.databook.md#graph-76>) {4} | `podcat:BankingPayments` | Citibank's own claimed record about Alice, transmitted from its PDN node — VISA debit card, linked checking account, and online service account; claimed by `:Citibank`, the organization, not by the `s:ServiceProvider` that carries its membership | [view](example/graphs/images/graph-76.png) |

The following table lists graphs about anyone or anything else in Alice's pods: other people (Sophia, Dave, Paula, Bob, Fred, Jane, Marcy, and Henry), organizations (the Boston Hub Society, the Chestnut Hill Village Association, Acme, and Citibank), services (Arca's backup service, and the PRIVO and Facenook websites), and things (Ginger, her car, her online and utility accounts, and the Kyoto trip). As above, each "Pod DataBook" link jumps to that graph's section inside its owning pod-databook file.

| #  | Pod DataBook                                                                                     | Category Tag | Key data                                                         | Diagram |
|--- |:-------------------------------------------------------------------------------------------------|:-------------|:-----------------------------------------------------------------|:--------|
| 1  | [Boston Hub Society.databook.md](<example/pod-spaces/Alice Walker (default)/Boston Hub Society/Boston Hub Society.databook.md#graph-01>) {1}             | `bhscat:BostonHubSociety` | BHS's member identity in this pod — `:BHS_Service`, the `s:ServiceProvider` that joins as the member, plus the society's own name and self-description on `:BHS`; claimed by BHS, the organization | [view](example/graphs/images/graph-01.png) |
| 2  | [Bob Johnson.databook.md](<example/pod-spaces/Alice Walker (default)/Bob Johnson/Bob Johnson.databook.md#graph-02>) {16}                     | `podcat:Others`       | Bob's self-claimed Bob persona                                 | [view](example/graphs/images/graph-02.png)|
| 3  | [Boston Hub Society.databook.md](<example/pod-spaces/Alice Walker (default)/Boston Hub Society/Boston Hub Society.databook.md#graph-03>) {1}                     | `bhscat:BostonHubSociety` | Bob's BHS member persona (name, email, and the four directory questions he answered; his college a name-only `mention:OrganizationMention`) | [view](example/graphs/images/graph-03.png) |
| 4  | [Bob Johnson.databook.md](<example/pod-spaces/Alice Walker (default)/Bob Johnson/Bob Johnson.databook.md#graph-04>) {16}                 | `podcat:Others`       | Alice's notes about Bob; favorite drink: oat milk cappuccino         | [view](example/graphs/images/graph-04.png) |
| 5  | [Sophia Walker.databook.md](<example/pod-spaces/Alice Walker (default)/Sophia Walker/Sophia Walker.databook.md#graph-05>) {12} | `podcat:ImmediateFamily`       | Dave's own self-claimed family persona — the pod's second `member` entry, alongside Alice's own (graph 21)       | [view](example/graphs/images/graph-05.png)|
| 6  | [Paula Arnold.databook.md](<example/pod-spaces/Alice Walker (default)/Paula Arnold/Paula Arnold.databook.md#graph-06>) {19}           | `podcat:ImmediateFamily`    | Paula as Alice's Acme colleague and her mother (Alice-claimed) — the pod's manually-added tool graph, using the Contact Info template; Alice keeps a separate pod space for Paula | [view](example/graphs/images/graph-06.png)|
| 7  | [Sophia Walker.databook.md](<example/pod-spaces/Alice Walker (default)/Sophia Walker/Sophia Walker.databook.md#graph-07>) {12} | `podcat:ImmediateFamily`       | Sophia as Alice's daughter (Alice-claimed) — the pod's manually-added tool graph, using the Contact Info template           | [view](example/graphs/images/graph-07.png)|
| 17 | [Sophia's Health.databook.md](<example/pod-spaces/Sophia Walker/Sophia's Health/Sophia's Health.databook.md#graph-17>) {13} | `podcat:HealthWellness`     | Sophia's physical characteristics — height (52 in.), blue eyes, brown hair — as recorded by Alice; held by the pod's form tool (Sophia is the pod's subject, not its member)            | [view](example/graphs/images/graph-17.png) |
| 25 | [Jane Starostina.databook.md](<example/pod-spaces/Sophia Walker/Jane Starostina/Jane Starostina.databook.md#graph-25>) {14} | `podcat:PrimaryCarePhysician`       | Alice's record of Dr. Jane Starostina, Sophia Walker's primary care physician, including her medical specialty (Endocrinology)           | [view](example/graphs/images/graph-25.png)|
| 26 | [Appointment.databook.md](<example/pod-spaces/Sophia Walker/Appointment/Appointment.databook.md#graph-26>) {15} | `podcat:MedicalAppointment`       | Alice and Dave's shared claims for Sophia's medical appointment — medications, allergies, insurance, PCP reference; the insurer and pharmacy as name-only `mention:OrganizationMention`s | [view](example/graphs/images/graph-26.png)|
| 27 | [Citibank.databook.md](<example/pod-spaces/Alice Walker (default)/Citibank/Citibank.databook.md#graph-27>) {4} | `podcat:BankingPayments` | The Citibank pod's other required `member` entry — the identity Citibank presents as a member, carried by `:Citibank_Service`, the `s:ServiceProvider` the bank provides, plus the bank's own name, website, and institutional self-description on `:Citibank`; claimed by Citibank, alongside its own claimed record about Alice (graph 76) | [view](example/graphs/images/graph-27.png) |
| 28 | [Appointment.databook.md](<example/pod-spaces/Sophia Walker/Appointment/Appointment.databook.md#graph-28>) {15} | `podcat:MedicalAppointment`       | Dave's own self-claimed persona and contact info — one of this pod's two members, alongside Alice (graph 30)           | [view](example/graphs/images/graph-28.png) |
| 31 | [Fred Flintstone.databook.md](<example/pod-spaces/Alice Walker (default)/Fred Flintstone/Fred Flintstone.databook.md#graph-31>) {17}                     | `podcat:Others`       | Fred's self-claimed Fred persona                                 | [view](example/graphs/images/graph-31.png) |
| 32 | [Medical.databook.md](<example/pod-spaces/Ginger/Medical/Medical.databook.md#graph-32>) {40} | `podcat:PetMedications`       | Alice's record of her cat Ginger's medications — amoxicillin/clavulanate course, ongoing glucosamine/chondroitin supplement           | [view](example/graphs/images/graph-32.png)|
| 37 | [Ginger.databook.md](<example/pod-spaces/Alice Walker (default)/Ginger/Ginger.databook.md#graph-37>) {41} | `podcat:Pets`       | Alice's basic claim identifying Ginger — name, species (Felis catus, NCBITaxon), breed (Mixed Breed (Cat), VBO), birth date, and current body weight — backs the Ginger pod's derived subject `:Ginger` with a real graph, typed `pets:Pet`           | [view](example/graphs/images/graph-37.png)|
| 45 | [Chestnut Hill Village Association.databook.md](<example/pod-spaces/Alice Walker (default)/Chestnut Hill Village Association/Chestnut Hill Village Association.databook.md#graph-45>) {27} | `podcat:Groups` | Marcy's association member profile — her given name and email, claimed by Marcy from her own instance | [view](example/graphs/images/graph-45.png) |
| 57 | [Medical.databook.md](<example/pod-spaces/Ginger/Medical/Medical.databook.md#graph-57>) {40} | `podcat:PetMedications`       | Paula's own given-name claim (required by `ContactInfoShape`) — the pod's second `member` entry after Alice shared it with her, making it a two-member pod — plus an optional organization name and phone           | [view](example/graphs/images/graph-57.png)|
| 59 | [Untitled-1.databook.md](<example/pod-spaces/Ginger/Untitled-1/Untitled-1.databook.md#graph-59>) {42} | `podcat:PetCareAndFeeding`       | Paula's own given-name claim (required by `ContactInfoShape`) — the pod's second `member` entry after Alice shared it with her, making it a two-member pod           | [view](example/graphs/images/graph-59.png)|
| 60 | [Untitled-1.databook.md](<example/pod-spaces/Ginger/Untitled-1/Untitled-1.databook.md#graph-60>) {42} | `podcat:PetCareAndFeeding`       | Alice's day-to-day care and feeding instructions for Ginger — feeding schedule, food, and where he sleeps           | [view](example/graphs/images/graph-60.png)|
| 63 | [RAV4.databook.md](<example/pod-spaces/Alice Walker (default)/RAV4/RAV4.databook.md#graph-63>) {44} | `podcat:Vehicles`       | Alice's basic claim identifying her car — vehicle type (Car), make and model (Toyota RAV4, real Wikidata individuals), model year, VIN, color, body type, fuel type, drive wheel configuration, odometer reading, and engine specification — backs the RAV4 pod's derived subject `:Alice_RAV4` with a real graph, typed `v:Vehicle`           | [view](example/graphs/images/graph-63.png)|
| 68 | [Kyoto Trip 2027.databook.md](<example/pod-spaces/Alice Walker (default)/Kyoto Trip 2027/Kyoto Trip 2027.databook.md#graph-68>) {47} | `podcat:Trips` | Dave's own self-claimed bare given-name persona — the Kyoto Trip pod's second required member entry, making it a two-member pod | [view](example/graphs/images/graph-68.png)|
| 69 | [Kyoto Trip 2027.databook.md](<example/pod-spaces/Alice Walker (default)/Kyoto Trip 2027/Kyoto Trip 2027.databook.md#graph-69>) {47} | `podcat:Trips` | Alice's draft itinerary for the trip, worked out with her Assistant and claimed by her — backs the Kyoto Trip pod's derived subject `:Kyoto_Trip_2027` with a real graph, revised in place turn by turn | [view](example/graphs/images/graph-69.png)|
| 73 | [Google.databook.md](<example/pod-spaces/Alice Walker (default)/Google/Google.databook.md#graph-73>) {3} | `podcat:Companies` | Alice's basic claim about her Google account itself — service name, username (her Gmail address), and password — backs the Google pod's derived subject `:Alice_Google_Account` with a real graph, typed `sa:ServiceAccount` | [view](example/graphs/images/graph-73.png)|
| 74 | [ATT.databook.md](<example/pod-spaces/Alice Walker (default)/ATT/ATT.databook.md#graph-74>) {2} | `podcat:Companies` | Alice's basic claim about her AT&T account itself — service name, username (her mobile phone number), service URI, and password — backs the ATT pod's derived subject `:Alice_ATT_Account` with a real graph, typed `sa:ServiceAccount` | [view](example/graphs/images/graph-74.png)|
| 75 | [Citibank.databook.md](<example/pod-spaces/Alice Walker (default)/Citibank/Citibank.databook.md#graph-75>) {4} | `podcat:BankingPayments` | Alice's own self-asserted claim about her Citibank online service account — username and password as she herself knows them, distinct from Citibank's own record (graph 76) | [view](example/graphs/images/graph-75.png) |
| 84 | [Hilton.databook.md](<example/pod-spaces/Alice Walker (default)/Hilton/Hilton.databook.md#graph-84>) {52} | `podcat:TravelProvider` | Alice's Hilton Honors account — service name, username, service URI, password, and `sa:loyaltyProgramID` (her Hilton Honors membership number, the one example graph exercising that property); the pod's sole tool graph, template-driven since `podcat:TravelProvider` declares a form tool carrying `pod:formShape sashapes:ServiceAccountShape`, so its tool's `formTopic: ":Alice_Hilton_Account"` is what the pod's derived subject resolves to | [view](example/graphs/images/graph-84.png) |
| 91 | [Kyoto Trip 2027.databook.md](<example/pod-spaces/Alice Walker (default)/Kyoto Trip 2027/Kyoto Trip 2027.databook.md#graph-91>) {47} | `podcat:Trips` | Dave's own contribution to the itinerary — a day trip to Fushimi Inari Taisha and a kaiseki dinner reservation in Gion; the second tool graph, reaching the pod's one-per-member cap | [view](example/graphs/images/graph-91.png) |
| 92 | [Boston Hub Society.databook.md](<example/pod-spaces/Alice Walker (default)/Boston Hub Society/Boston Hub Society.databook.md#graph-92>) {1} | `bhscat:BostonHubSociety` | BHS's own organizational profile — its current member count (`o:numMembers` 80) and public website (`o:hasWebsite`) — the pod's template-declared tool graph, claimed by BHS | [view](example/graphs/images/graph-92.png) |
| 94 | [Acme.databook.md](<example/pod-spaces/Alice Walker (default)/Acme/Acme.databook.md#graph-94>) {35} | `podcat:Work` | Acme's own `o:Organization` profile — employee count (`o:numMembers` 2400) and website (`o:hasWebsite`); the pod's tool graph, self-entered by Alice since Acme is not a PDN node | [view](example/graphs/images/graph-94.png)|
| 96 | [Arca.databook.md](<example/pod-spaces/Alice Walker (default)/Arca/Arca.databook.md#graph-96>) {50} | `podcat:Companies` | Arca's backup service as a real pod member — `:Arca_Backup`, typed `s:ArcaBackup`, carrying `s:actsFor :Self` and `s:providedBy :Arca`; claimed by the service itself, since no organization claims on a backup service's behalf | [view](example/graphs/images/graph-96.png) |
| 97 | [Arca.databook.md](<example/pod-spaces/Alice Walker (default)/Arca/Arca.databook.md#graph-97>) {50} | `podcat:Companies` | Alice's basic claim about her Arca account itself — service name, username, service URI, and password — backs the Arca pod's derived subject `:Alice_Arca_Account` with a real graph, typed `sa:ServiceAccount` | [view](example/graphs/images/graph-97.png)|
| 100 | [Chestnut Hill Village Association.databook.md](<example/pod-spaces/Alice Walker (default)/Chestnut Hill Village Association/Chestnut Hill Village Association.databook.md#graph-100>) {27} | `podcat:Groups` | Henry's association member profile — his given name and email, claimed by Henry from his own instance | [view](example/graphs/images/graph-100.png) |
| 101 | [Chestnut Hill Village Association.databook.md](<example/pod-spaces/Alice Walker (default)/Chestnut Hill Village Association/Chestnut Hill Village Association.databook.md#graph-101>) {27} | `podcat:Groups` | The association's own organizational profile — the number of households it covers (`o:numMembers` 64) and its public website (`o:hasWebsite`) — the pod's tool graph, self-entered by Alice since the association runs no PDN node of its own | [view](example/graphs/images/graph-101.png) |
| 103 | [PRIVO.databook.md](<example/pod-spaces/Alice Walker (default)/PRIVO/PRIVO.databook.md#graph-103>) {53} | `podcat:IdVerification` | PRIVO's website as a pod member — `:PRIVO_Site`, typed `s:WebsiteService`, carrying `s:siteDomain "privo.com"`; also an `s:ServiceProvider` carrying `s:providedBy :PRIVO`, since PRIVO supports the Pod Interface natively; claimed by PRIVO Inc.; holds the file `privo-age-credential.json`, the credential PRIVO issued | [view](example/graphs/images/graph-103.png) |
| 105 | [Facenook.databook.md](<example/pod-spaces/Alice Walker (default)/Facenook/Facenook.databook.md#graph-105>) {54} | `podcat:Companies` | Facenook's website, a social network site, as a pod member — `:Facenook_Site`, typed `s:WebsiteService`, carrying `s:siteDomain "facenook.com"`; minted by Alice's app during the presenting flow and claimed by Alice | [view](example/graphs/images/graph-105.png) |
| 106 | [Facenook.databook.md](<example/pod-spaces/Alice Walker (default)/Facenook/Facenook.databook.md#graph-106>) {54} | `podcat:Companies` | Alice's basic claim about her Facenook account itself — service name, username, service URI, and password — backs the Facenook pod's form tool, whose `formTopic: ":Alice_Facenook_Account"` is the pod's derived subject; typed `sa:ServiceAccount`; holds the file `privo-age-credential.json`, Alice's copy of PRIVO's credential | [view](example/graphs/images/graph-106.png) |
| 108 | [Honda.databook.md](<example/pod-spaces/Paula Arnold/Honda/Honda.databook.md#graph-108>) {55} | `podcat:Vehicles` | Alice's record of her mother Paula's car — a 2015 Honda Fit, typed `v:Vehicle`; the pod's form-tool graph, `formTopic: ":Paula_Honda"`, in Alice's pod space for Paula | [view](example/graphs/images/graph-108.png) |
| 110 | [Marcus Bell.databook.md](<example/pod-spaces/Alice Walker (default)/Marcus Bell/Marcus Bell.databook.md#graph-110>) {56} | `podcat:PrimaryCarePhysician` | Alice's record of Dr. Marcus Bell, her own primary care physician — name and specialty (Internal Medicine); the pod's form-tool graph, in her default space | [view](example/graphs/images/graph-110.png) |
| 112 | [Ruth Alvarez.databook.md](<example/pod-spaces/Paula Arnold/Ruth Alvarez/Ruth Alvarez.databook.md#graph-112>) {57} | `podcat:PrimaryCarePhysician` | Alice's record of Dr. Ruth Alvarez, her mother Paula's primary care physician — name and specialty (Geriatrics); the pod's form-tool graph, in her space for Paula | [view](example/graphs/images/graph-112.png) |
| 113 | [Paradise.databook.md](<example/pod-spaces/Alice Walker (default)/Paradise/Paradise.databook.md#graph-113>) {8} | `podcat:Home` | Alice's basic claim about her PG&E utility account — service name, username, service URI, and password, typed `sa:ServiceAccount`; the pod's second form tool, added by hand beside the Residence form `podcat:Home` declares, its `formTopic: ":Alice_PGE_Account"` joining `:Self` in the pod's derived subject | [view](example/graphs/images/graph-113.png) |
| 115 | [Marriage License.databook.md](<example/pod-spaces/Alice Walker (default)/Marriage License/Marriage License.databook.md#graph-115>) {58} | `podcat:MarriageLicense` | Alice and Dave's Texas marriage record — issuing state and county, license number and dates, marriage date, ceremony location, officiant, witnesses (as `mention:PersonMention` nodes, the witnesses linked to `:Paula_Arnold` and `:Bob_Johnson`), recorded date and certificate number, a `marriages:MarriageParty` per spouse; typed `marriages:MarriageRecord`. The certified paper copy carries the record, is its authoritative source, and is located in Alice's vault in the attic of her home, and the file `marriage-certificate.pdf`, a scan, represents it; the pod's form-tool graph, `formTopic: ":Alice_Dave_Marriage"` | [view](example/graphs/images/graph-115.png) |
| 117 | [Pebbles Flintstone.databook.md](<example/pod-spaces/Alice Walker (default)/Pebbles Flintstone/Pebbles Flintstone.databook.md#graph-117>) {59} | `podcat:Others` | Alice's record of Pebbles Flintstone, her friend Fred's daughter — given and family name, and `cco:ont00001858` (*is daughter of*) `:Fred_Flintstone`; the pod's form-tool graph, added by hand, `formTopic: ":Pebbles_Flintstone"` | [view](example/graphs/images/graph-117.png) |

## Diagrams

`helpers/draw.py` generates a Mermaid (`.mmd`) and PNG diagram for a single embedded graph, given its owning pod DataBook file and its id (or id local-name):

```bash
python3 helpers/draw.py "example/pod-spaces/Alice Walker (default)/Citibank/Citibank.databook.md" "graph-76"
python3 helpers/draw.py "example/pod-spaces/Alice Walker (default)/Paradise/Paradise.databook.md" "graph-18"
```

Both output files are always written to `example/graphs/images/` (the script must be run from the repo root), keyed by the graph's own id local-name.

**Dependencies** (one-time setup):
```bash
pip install rdflib pyyaml
npm install -g @mermaid-js/mermaid-cli
```

Each diagram shows the `p:Person` individual (yellow), supporting named individuals (white boxes), class labels (plain text), blank-node designator chains, and literal values (green).

## Validation

Validation requires [Apache Jena](https://jena.apache.org/) (`riot`, `shacl`), plus `pyyaml` and `rdflib` for the `helpers/` scripts (`pip install pyyaml rdflib`). All Turtle extraction happens in-repo, through one fence parser (`databook_graphs.iter_graph_blocks()`): `helpers/validate.py` uses it directly, `helpers/extract-graph.py` isolates a single embedded graph, and `helpers/extract-all.py` concatenates every graph in the example. The [DataBook CLI](https://github.com/kurtcagle/databook) (`databook`; install: `git clone https://github.com/kurtcagle/databook.git && cd databook && npm install && npm install -g .`) is optional — needed only for the Quick check below, never by validation. SHACL shapes are plain Turtle (`.ttl`).

### Quick check — DataBook syntax (optional, requires the DataBook CLI)

Verify that every DataBook file has valid YAML frontmatter and well-formed block annotations:

```bash
find example -name "*.databook.md" -not -path "*/under-development/*" -print0 | sort -z |
while IFS= read -r -d '' f; do
  databook head "$f" -q > /dev/null || echo "FAIL: $f"
done
```

A file that fails here is likely to yield no Turtle when `helpers/validate.py` extracts it either, causing downstream `riot` or SHACL errors that are harder to trace. (Uses `-print0`/`read -d ''` rather than `for f in $(find ...)` — pod DataBook paths under `example/pod-spaces/` routinely contain spaces, e.g. `Health & Wellness`, which word-splitting would otherwise silently break.)

### Running it

Everything is one script, run from the repo root:

```bash
python3 helpers/validate.py
```

It walks every pod-databook under `example/pod-spaces/` (skipping `under-development/`) and validates
**each pod in isolation from every other pod** — no two pods' data ever reach the same
`shacl validate` call. That isolation is the whole point: every graph re-asserts shared individuals
such as `:Self` under the self-containment convention, so merging all pods into one graph would
union facts that were never meant to co-exist and manufacture violations no real query would ever
see. (README's [Named Graph Scoping](README.md#named-graph-scoping-and-graph-specific-membership) makes the same point about
queries.) The shared foundation and application ontologies it merges in are schema, not another
pod's instance data, so merging those in doesn't break the isolation.

Each pod gets two passes.

**1 — the pod pass.** The pod's whole content at once: every one of its embedded graphs' Turtle,
plus the `pod:` triples synthesized from its own `tpod.*` frontmatter
(`databook_graphs.process_pod_databook()`). This is validated against the four general shapes
files — `shacl/pod-shacl.ttl` (the pod model itself: `pod:category` on a template and `pod:categoryTag` on an
instance, each a concept in some scheme, the `pod:TemplatePod`/`pod:SharedPod` split and its `pod:SecretPod` subclass, `pod:creator`/`pod:owner`/`pod:member`/`pod:tool`, and
`pod:CGraph`'s `pod:claimant` and `pod:MemberGraph`'s `pod:subject`), plus `shacl/persona-shacl.ttl`,
`shacl/organization-shacl.ttl` and `shacl/service-shacl.ttl` — merged into one shapes graph with
`owl:imports` stripped. The graph Turtle has to be in this data, not just the frontmatter triples:
`:SharedPodShape` and `:CGraphShape` constrain `pod:creator`/`pod:owner`/`pod:claimant` with
`sh:or ( [sh:class p:Person] [sh:class o:Organization] … )`, and those individuals are typed only
in the graph Turtle.

**2 — the template pass.** Each graph carrying a `shape:` value, checked on its own against the
shape that value names. Driven entirely by data already in each pod-databook's own
`tpod.member[]`/`tpod.tool[].graph[]` entries. Since `pod:shape`'s range is `sh:NodeShape` (`pod.ttl`), the value
*names the shape itself* (e.g. `idocshapes:PassportShape`); the only work left is
locating which physical `*-shacl.ttl` file defines a shape of that name — `pshapes:` shapes are
split across `shacl/persona-shacl.ttl` and `shacl/contactinfo-shacl.ttl` — done via the
`SHAPE_TO_FILE` table in the script. A graph with no `shape:` value needs no per-template
validation and is skipped outright.

Every resolved template shape is additionally scoped at runtime so it can't fire on an individual
outside the one graph being checked: every *other* shape co-located in the same physical shapes file
is deactivated for that call, and — for the one class broad enough to risk an incidental same-type
individual within a single isolated graph, `p:Person` (targeted by `ContactInfoShape`) — the
shape is re-targeted (`sh:targetNode`) at only the *substantive* `p:Person` individual(s) actually
present in the graph (one carrying real content, not just the bare `rdf:type` triple the
self-containment convention re-asserts on every referenced individual). Every other template's shape
already targets a narrow, specific document/account class with no such risk, so it keeps its own
original targeting.

A shapes file whose shapes reach a shape in another file through `sh:node` has that file loaded
beside it, with its own targets deactivated the same way, via the script's `SHAPE_DEPENDENCIES`
table. `other/shacl/mentions-shacl.ttl` is loaded beside every shapes file that takes a mention —
the marriage, education, medical-appointment, directory-profile and Boston Hub Society shapes —
and `other/shacl/education-shacl.ttl` beside the Boston Hub Society shape, which validates each
schooling row through `:EducationRecordShape`.

The two passes use **different base merges**. `pod-category-templates.ttl` is in the template pass's base but
deliberately out of the pod pass's, so `pod-shacl`'s `:PodShape` can't fire on the 128
`ctpl:*TemplatePod` individuals — generic class-level content bound to no real person, and not what
a pod-databook's own validation is about. Both bases are built once per run, not once per pod.

Sample output (abridged):

```
OK       example/pod-spaces/Alice Walker (default)/Google/Google.databook.md [pod]
OK       example/pod-spaces/Alice Walker (default)/Google/Google.databook.md graph-16 [pshapes:ContactInfoShape]
OK       example/pod-spaces/Alice Walker (default)/Google/Google.databook.md graph-73 [sashapes:ServiceAccountShape]
OK       example/pod-spaces/Alice Walker (default)/Passport/Passport.databook.md [pod]
OK       example/pod-spaces/Alice Walker (default)/Passport/Passport.databook.md graph-81 [idocshapes:PassportShape]
...

Pods: 30   Checked: 77   Skipped (no shape): 0   Violations: 0   Unresolved: 0
```

The script exits non-zero if any pod or checked graph reports a violation (or a `shape:` value's
shape has no entry in the `SHAPE_TO_FILE` table), so it doubles as a CI-style gate.

### Merged whole-example dump

Validation never merges the whole example, but a few things legitimately need the union — notably
integrity.md's TTL-1 ("no orphan Persons"), whose reachability question only makes sense across every
pod at once, and loading the example into a triplestore for ad-hoc SPARQL. To produce it:

```bash
python3 helpers/extract-all.py example > /tmp/tpod-data.ttl   # every embedded graph's turtle
python3 helpers/yaml-to-rdf.py . > /tmp/tpod-yaml.ttl         # the pod: triples from every pod's frontmatter
riot --output=turtle /tmp/tpod-data.ttl /tmp/tpod-yaml.ttl > /tmp/tpod-merged.ttl
```

Do **not** run the general SHACL shapes against this merged file — that is exactly the global-merge
mistake described above.
