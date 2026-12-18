# Elepod Ontologies — Illustrative Example

This file continues [README.md](README.md), which describes the Category, Pod, Graph, Persona, Organization, and Service ontologies, and is continued by [app-behavior.md](app-behavior.md), which documents how the Elepod app behaves on top of this data, and [assistant.md](assistant.md), which documents the user's Assistant. It provides an illustrative example — a hypothetical user, Alice Walker — showing how those ontologies are used together, followed by diagram-generation instructions and the full validation pipeline for the example dataset.

## How Alice uses Elepod

Alice has been using the app for some time, creating pods of her own and being invited into others. The Elepod UI lets her find any of them by category tag, user tag or pod name, and open it to see its contents. Depending on her role in a pod, she may be able to edit its contents — including inserting links to other pods — and delete it for every member (see app-behavior.md's [Permissions](app-behavior.md#permissions)). She can also create new pods of her own, and keep the searches she returns to as persistent views (see README's [Tags](README.md#tags) and app-behavior.md's [Persistent Views](app-behavior.md#persistent-views)).

This repo carries each pod as a folder inside a folder for its pod space, holding its pod DataBook at `example/pod-spaces/<Space>/<Name>/<Name>.databook.md`, a `_pod-files` folder (the pod marker) for the files its graphs hold and, in a pod that has attachments, an `_attachment-files` folder for them — all of which is [development scaffolding](pod-databook.md#development-scaffolding) rather than anything a running Elepod produces (see [storage.md](storage.md)). Every mention of "Self" in the following is a reference to the user, Alice.

### Tags and Views

Alice keeps eleven persistent views. A view is scoped to all spaces unless she narrows it to one; the six marked "all spaces" are left that way, and the other five she has narrowed to her default space. Four of the seven category-tag views lean on broader-concept matching (see app-behavior.md's [Finding Pods by Tag](app-behavior.md#finding-pods-by-tag)), as the table's "via" notes show:

| View | Query | Pods it gathers |
|---|---|---|
| Family | category tag `podcat:Family` | Sophia Walker and Paula Arnold (via `podcat:ImmediateFamily`) and Ginger (via `podcat:Pets`) |
| Friends & Others | category tag `podcat:FriendsOthers` | Bob Johnson, Fred Flintstone and Pebbles Flintstone |
| IDs & Legal | category tag `podcat:IDsLegal` | Passport, SSN, Birth Certificate, Drivers License and Marriage License, all via narrower concepts |
| Companies | category tag `podcat:Companies` | Google, ATT, Arca and Facenook directly, and PRIVO via `podcat:IdVerification` |
| Vehicles | category tag `podcat:Vehicles`, all spaces | RAV4, and Honda in her space for Paula |
| Primary Care Physicians | category tag `podcat:PrimaryCarePhysicians`, all spaces | Marcus Bell, Ruth Alvarez, Jane Starostina |
| Groups | category tag `podcat:Groups` | Chestnut Hill Village Association directly, and Boston Hub Society via `bhscat:BostonHubSociety`'s `skos:broadMatch` |
| Sophia | user tag `#Sophia`, all spaces | Sophia Walker, Sophia's Health, Jane Starostina, Appointment, Soccer Carpool |
| Ginger | user tag `#Ginger`, all spaces | Ginger, Medical, Untitled-1 |
| Acme | user tag `#Acme`, all spaces | Acme, Paula Arnold, Priya Shah, Alice Walker, Raj Patel, Lena Ortiz, ScooterZone |
| ScooterZone | user tag `#ScooterZone`, all spaces | RocketScooter, Sam Rivera |

The user-tag views gather what no category can. Sophia's five pods carry five different category tags — `podcat:ImmediateFamily`, `podcat:Health`, `podcat:PrimaryCarePhysicians`, `podcat:MedicalAppointments`, `podcat:SportsEntertainment` — whose nearest common ancestor is the top concept `podcat:Person`, which would gather nearly everything Alice has. The "Acme" view likewise picks out one employer's pods, and the "ScooterZone" view the pods about one of Acme's customers. The Sophia and Acme views are left at all spaces because their pods sit in more than one: the Sophia view's in her default space and her space for Sophia, the Acme view's in her default space and her space for Acme. The ScooterZone view is left at all spaces too, though both of its pods sit in her ScooterZone space.

In the Family, Sophia, Ginger and Acme views, the [*Sophia Walker*](<example/pod-spaces/Alice Walker (default)/Sophia Walker/Sophia Walker.databook.md>), [*Paula Arnold*](<example/pod-spaces/Alice Walker (default)/Paula Arnold/Paula Arnold.databook.md>), [*Ginger*](<example/pod-spaces/Alice Walker (default)/Ginger/Ginger.databook.md>), [*Acme*](<example/pod-spaces/Alice Walker (default)/Acme/Acme.databook.md>) and [*ScooterZone*](<example/pod-spaces/Acme/ScooterZone/ScooterZone.databook.md>) pods each carry a [space link](app-behavior.md#space-links) to the space Alice keeps for that party ("Open space: Sophia Walker" and so on), while the pods already inside those spaces carry none.

The Vehicles and Primary Care Physicians views are left at all spaces for the opposite reason: to put side by side pods a category tag alone cannot tell apart, which is the case for pod spaces that the [next section](#pod-spaces) makes.

#### Three Ways to Tag

How a user tags is their own preference, and the example has one user of each kind. Tags are per-member, so the members of a shared pod can each tag it in their own way:

| User | Tags with | Pods | Their tags | How they find them |
|---|---|---|---|---|
| Alice | both | all of hers | a category tag on every pod, and a user tag on fifteen | the category views above, and her Sophia, Ginger, Acme and ScooterZone views |
| Paula | category tags only | Medical, Untitled-1, Thanksgiving 2027 | the suggested `podcat:PetMedications`, `podcat:PetCareAndFeeding` and `podcat:Holidays`, accepted; no user tag | by category: a Pet Health search in her own space for Ginger finds Medical through `podcat:PetHealth` |
| Dave | user tags only | Sophia Walker, Appointment, Kyoto Trip 2027, Thanksgiving 2027 | `#Sophia`, `#Sophia`, `#Kyoto` and `#Thanksgiving`; every suggested category tag declined, so all four are Custom on his side | by his own words |

Most of Alice's pods carry only a category tag, since that is what gives a pod its template's tools. She adds a user tag where a category falls short — to gather pods that span several branches of the taxonomy, or several of her pod spaces. Paula files everything by category and never types a tag of her own. Dave never opens the taxonomy at all (see [Taking Care of Sophia](#taking-care-of-sophia) and [Planning a Trip with an Agent](#planning-a-trip-with-an-agent)). None of this is stored in the pods here, which record Alice's tags only: Paula's and Dave's live in their own instances.

The diagrams embedded below show what the desktop app displays. A view's header has two lines: the pod space it is scoped to — `Pod space: Alice Walker (default)`, or `Pod space: all` for an all-spaces view, which draws each space as a grey panel holding its pods — and the tags it searches for. The green `#Tag` labels above groups of pods are UI-generated group headers, each naming a broader concept that the pods' own category tags fall under; they are not pods and are not stored in any data. A pod box's green `#tag` lines are its category tags, and its grey `#tag` its user tags.

### Pod Spaces

A category tag says what kind of thing a pod is about, never whose (see README's [Pod Spaces](README.md#pod-spaces)). Alice keeps six pod spaces, her default space and five she created:

| Space | Root | Subject | Pods in it |
|---|---|---|---|
| Alice Walker (default) | `podcat:Person` | `:Self` | 29 pods, [*Sophia Walker*](<example/pod-spaces/Alice Walker (default)/Sophia Walker/Sophia Walker.databook.md>), [*Paula Arnold*](<example/pod-spaces/Alice Walker (default)/Paula Arnold/Paula Arnold.databook.md>), [*Acme*](<example/pod-spaces/Alice Walker (default)/Acme/Acme.databook.md>) and [*Ginger*](<example/pod-spaces/Alice Walker (default)/Ginger/Ginger.databook.md>) included |
| Sophia Walker | `podcat:Person` | `:Sophia_Walker` | Sophia's Health, Jane Starostina, Appointment, Soccer Carpool |
| Paula Arnold | `podcat:Person` | `:Paula_Arnold` | Honda, Ruth Alvarez |
| Acme | `podcat:Organization` | `:Acme` | Alice Walker, Raj Patel, Lena Ortiz, ScooterZone |
| ScooterZone | `podcat:Organization` | `:ScooterZone` | Sam Rivera, RocketScooter |
| Ginger | `podcat:Pet` | `:Ginger` | Medical, Untitled-1 |

Each space Alice created names its subject: the person, organization or pet whose life it holds. Sophia and Paula are people, so their spaces are rooted at `podcat:Person` and reuse the whole Person branch: Alice's space for her mother has its own Things, just as her default space does. Acme and ScooterZone are organizations, so their spaces are rooted at `podcat:Organization`, the only kind of space where an Organization-branch tag such as `podcat:Employees` can be used. Ginger is Alice's cat, so the space for him is rooted at `podcat:Pet`, whose branch holds a pet's Health, Care & Feeding, Care Providers, Records, Things and Travel.

The spaces link to nothing. The [*Sophia Walker*](<example/pod-spaces/Alice Walker (default)/Sophia Walker/Sophia Walker.databook.md>), [*Paula Arnold*](<example/pod-spaces/Alice Walker (default)/Paula Arnold/Paula Arnold.databook.md>), [*Acme*](<example/pod-spaces/Alice Walker (default)/Acme/Acme.databook.md>) and [*Ginger*](<example/pod-spaces/Alice Walker (default)/Ginger/Ginger.databook.md>) pods sit in Alice's default space, and the [*ScooterZone*](<example/pod-spaces/Acme/ScooterZone/ScooterZone.databook.md>) pod in her Acme space (see [Placing Pods in Spaces](#placing-pods-in-spaces) below), and nothing stored connects any of them to the space of the same name.

Two of Alice's views show why spaces are needed: in each, a category tag says what kind of thing a pod is about, and only the space says whose.

- **Vehicles.** Alice keeps a pod for her own car, [*RAV4*](<example/pod-spaces/Alice Walker (default)/RAV4/RAV4.databook.md>), in her default space, and one for her mother's car, [*Honda*](<example/pod-spaces/Paula Arnold/Honda/Honda.databook.md>), in her space for Paula. Both are tagged `podcat:Vehicles` and hold the same Vehicle form, so nothing in the tag or the form says whose car each is. In her default space, a Vehicles search finds only her own; her all-spaces Vehicles view shows both cars, each in the panel of its own space.
- **Primary care physicians.** Alice keeps a pod for her own doctor, [*Marcus Bell*](<example/pod-spaces/Alice Walker (default)/Marcus Bell/Marcus Bell.databook.md>), in her default space; one for her mother's, [*Ruth Alvarez*](<example/pod-spaces/Paula Arnold/Ruth Alvarez/Ruth Alvarez.databook.md>), in her space for Paula; and one for her daughter's, [*Jane Starostina*](<example/pod-spaces/Sophia Walker/Jane Starostina/Jane Starostina.databook.md>), in her space for Sophia. All three are tagged `podcat:PrimaryCarePhysicians`, and each holds the same Primary Care Physician form ([graph 110](<example/pod-spaces/Alice Walker (default)/Marcus Bell/Marcus Bell.databook.md#graph-110>), [graph 112](<example/pod-spaces/Paula Arnold/Ruth Alvarez/Ruth Alvarez.databook.md#graph-112>), [graph 25](<example/pod-spaces/Sophia Walker/Jane Starostina/Jane Starostina.databook.md#graph-25>)), so nothing in the tag or the form says whose doctor each one is. The space does. Her all-spaces Primary Care Physicians view gathers all three, each in the panel of the space it sits in, beneath that space's own `#MedicalProviders` group header.

<p align="center"><img src="example/images/medical.png" alt="Primary care physicians across spaces — Marcus Bell in Alice's default space, Ruth Alvarez in her space for Paula, Jane Starostina in her space for Sophia"></p>

### Placing Pods in Spaces

Alice is free to put any pod in any of her spaces, or every pod in her one default space, and to give a pod category tags, user tags, or no tags at all; the app checks only that a pod's category tags fall beneath its space's root. If she uses the Assistant, it suggests a space and a category tag for each new pod, and how to rearrange the pods she already has, by README's placement rules and the category tags she has given them (assistant.md's [Coaching and Auto-Filing](assistant.md#coaching-and-auto-filing)). This section assumes she has followed those suggestions.

Every one of Alice's pods is placed by README's [test](README.md#placing-pods-in-spaces) and [rules](README.md#the-placement-rules): a pod belongs in the space of the party whose life it is part of, and its category tag says whose. Reading each tag with a space's subject in front of it settles where the pod goes:

- **Relationship pods stay in her default space.** [*Sophia Walker*](<example/pod-spaces/Alice Walker (default)/Sophia Walker/Sophia Walker.databook.md>) and [*Paula Arnold*](<example/pod-spaces/Alice Walker (default)/Paula Arnold/Paula Arnold.databook.md>) are Alice's Immediate Family, [*Ginger*](<example/pod-spaces/Alice Walker (default)/Ginger/Ginger.databook.md>) her Pets and [*Acme*](<example/pod-spaces/Alice Walker (default)/Acme/Acme.databook.md>) her Work, so all four sit in her default space even though Alice also keeps a space for each of those parties. So do [*Bob Johnson*](<example/pod-spaces/Alice Walker (default)/Bob Johnson/Bob Johnson.databook.md>), [*Fred Flintstone*](<example/pod-spaces/Alice Walker (default)/Fred Flintstone/Fred Flintstone.databook.md>) and [*Pebbles Flintstone*](<example/pod-spaces/Alice Walker (default)/Pebbles Flintstone/Pebbles Flintstone.databook.md>), tagged Friends & Others, and [*Priya Shah*](<example/pod-spaces/Alice Walker (default)/Priya Shah/Priya Shah.databook.md>), tagged Colleagues: Alice's working relationship with Priya has outlasted the ScooterZone dealing that introduced them, so it is her own (see [Work](#work)). One level out, [*ScooterZone*](<example/pod-spaces/Acme/ScooterZone/ScooterZone.databook.md>) is the relationship pod of Acme's customer ScooterZone, Inc., tagged Customers, so it sits in her Acme space even though she also keeps a space for ScooterZone.
- **Pods about another party's own life go in that party's space.** [*Sophia's Health*](<example/pod-spaces/Sophia Walker/Sophia's Health/Sophia's Health.databook.md>) holds Sophia's Health, [*Jane Starostina*](<example/pod-spaces/Sophia Walker/Jane Starostina/Jane Starostina.databook.md>) one of her Primary Care Physicians and [*Appointment*](<example/pod-spaces/Sophia Walker/Appointment/Appointment.databook.md>) one of her Medical Appointments, and [*Soccer Carpool*](<example/pod-spaces/Sophia Walker/Soccer Carpool/Soccer Carpool.databook.md>), the carpool to her soccer matches, is part of her Sports & Entertainment. [*Honda*](<example/pod-spaces/Paula Arnold/Honda/Honda.databook.md>) is Paula's Vehicles and [*Ruth Alvarez*](<example/pod-spaces/Paula Arnold/Ruth Alvarez/Ruth Alvarez.databook.md>) one of her Primary Care Physicians. [*Medical*](<example/pod-spaces/Ginger/Medical/Medical.databook.md>) and [*Untitled-1*](<example/pod-spaces/Ginger/Untitled-1/Untitled-1.databook.md>) are Ginger's medical care and his care & feeding. [*Sam Rivera*](<example/pod-spaces/ScooterZone/Sam Rivera/Sam Rivera.databook.md>) is one of ScooterZone's Employees, and [*RocketScooter*](<example/pod-spaces/ScooterZone/RocketScooter/RocketScooter.databook.md>), Acme's project for ScooterZone, is one of ScooterZone's Projects (org): the organization's work with a firm is part of that firm's account. Were Alice to record Sophia's Social Security number, it would join Sophia's pods, tagged `podcat:SSNs` (see [Taking Care of Sophia](#taking-care-of-sophia)).
- **Who a pod is about does not decide.** [*Sophia Walker*](<example/pod-spaces/Alice Walker (default)/Sophia Walker/Sophia Walker.databook.md>) and [*Sophia's Health*](<example/pod-spaces/Sophia Walker/Sophia's Health/Sophia's Health.databook.md>) both have Sophia as their form topic, yet sit in different spaces. [*Marcus Bell*](<example/pod-spaces/Alice Walker (default)/Marcus Bell/Marcus Bell.databook.md>) is about Marcus but is one of Alice's own Primary Care Physicians, so it sits in her default space. And Alice's [*Alice Walker*](<example/pod-spaces/Acme/Alice Walker/Alice Walker.databook.md>) pod, about nobody but herself, is one of Acme's Employees, so it sits in Acme's space.
- **Spaces only for lives Alice helps run.** She has spaces for her daughter, her mother, her cat, her employer and her employer's customer ScooterZone, the five parties whose own affairs she keeps pods about, ScooterZone's because she keeps pods about Acme's dealings with it beyond its relationship pod. Bob, Fred and Pebbles have relationship pods and no space, and need none: that Pebbles is Fred's daughter is no reason for a space for Fred.
- **No untagged pods.** Every one of Alice's forty-four pods carries a category tag, so the rule's case for an untagged pod never arises.

Run through README's [Placement Rules](README.md#the-placement-rules), the pods whose placement the possessive reading alone does not settle — those with more than one party, and those whose matter is a thing rather than a person — come out as follows. Alice is M throughout; "parties" and the "step" in the Matter column are as the Placement Rules define them.

| Pod | Parties | Matter | Tag kind | Principals | Space |
|---|---|---|---|---|---|
| [*Bob Johnson*](<example/pod-spaces/Alice Walker (default)/Bob Johnson/Bob Johnson.databook.md>) | Alice, Bob | their relationship (step 3: no form topic outside the members, relationship tag) | relationship (Friends & Others) | Alice, Bob | default, since Alice is a principal |
| [*Sophia Walker*](<example/pod-spaces/Alice Walker (default)/Sophia Walker/Sophia Walker.databook.md>) | Alice, Dave | Sophia (step 1) | relationship (Immediate Family) | Alice | default |
| [*Sophia's Health*](<example/pod-spaces/Sophia Walker/Sophia's Health/Sophia's Health.databook.md>) | Alice | Sophia | life-aspect (Health) | Sophia | Sophia's: Alice is a steward |
| [*Appointment*](<example/pod-spaces/Sophia Walker/Appointment/Appointment.databook.md>) | Alice, Dave | Sophia, the topic of its form (step 1) | life-aspect (Medical Appointments), describing her own medical life | Sophia, the patient | Sophia's: Alice and Dave are stewards |
| [*Kyoto Trip 2027*](<example/pod-spaces/Alice Walker (default)/Kyoto Trip 2027/Kyoto Trip 2027.databook.md>) | Alice, Dave | the trip (step 1: a form topic outside the members) | life-aspect (Trips) | Alice, Dave, since the user shares the trip with Dave | default, since Alice is a principal |
| [*Thanksgiving 2027*](<example/pod-spaces/Alice Walker (default)/Thanksgiving 2027/Thanksgiving 2027.databook.md>) | Alice, Dave, Paula, Fred | the dinner, an event (step 2: its note and chat say so) | life-aspect (Holidays) | Alice, Dave, its hosts | default |
| [*Soccer Carpool*](<example/pod-spaces/Sophia Walker/Soccer Carpool/Soccer Carpool.databook.md>) | Alice, Dave, Fred, Sophia, Pebbles | the carpool, an arrangement (step 2: its note, calendar and map say so) | life-aspect (Sports & Entertainment) | Sophia and Pebbles, the riders | Sophia's: Alice and Dave are stewards; Alice keeps no space for Pebbles |
| [*Marriage License*](<example/pod-spaces/Alice Walker (default)/Marriage License/Marriage License.databook.md>) | Alice | the marriage of Alice and Dave (step 1) | life-aspect (Marriage License) | Alice, Dave, since the marriage is theirs | default |
| [*Marcus Bell*](<example/pod-spaces/Alice Walker (default)/Marcus Bell/Marcus Bell.databook.md>) | Alice | Marcus, as a provider (step 1) | life-aspect (Primary Care Physicians) | Alice, whom he treats | default |
| [*Ruth Alvarez*](<example/pod-spaces/Paula Arnold/Ruth Alvarez/Ruth Alvarez.databook.md>) | Alice | Ruth, as a provider (step 1) | life-aspect (Primary Care Physicians) | Paula, whom she treats, as the user says | Paula's: Alice is a steward |
| [*Citibank*](<example/pod-spaces/Alice Walker (default)/Citibank/Citibank.databook.md>) | Alice, Citibank | Alice's accounts with the bank (step 4: the form topic is Alice herself, a party) | life-aspect (Banking & Payments) | Alice, Citibank | default, since Alice is a principal |
| [*Alice Walker*](<example/pod-spaces/Acme/Alice Walker/Alice Walker.databook.md>) in Acme's space | Alice | Alice's employment record (step 4) | life-aspect (Employees, from the Organization branch) | Acme, whose life the tag names | Acme's: the Organization-branch tag leaves only Organization-rooted candidates |
| [*Medical*](<example/pod-spaces/Ginger/Medical/Medical.databook.md>) | Alice, Paula | Ginger (step 1) | life-aspect (Medications, under Pet Medical, from the Pet branch) | Ginger, whose life the tag names | Ginger's: the only Pet-rooted space |

A hypothetical pod holding the documents for Sophia's purchase of a car, which Alice co-signs, shows where a stake stops short of being a principal. Alice and Sophia are its two parties, and its matter is the purchase, an arrangement or event (step 2). The car will be Sophia's to drive, own and register, so Sophia is the principal; Alice only backs the deal, which makes her a steward, and the pod goes in Sophia's space. [*Kyoto Trip 2027*](<example/pod-spaces/Alice Walker (default)/Kyoto Trip 2027/Kyoto Trip 2027.databook.md>) and [*Marriage License*](<example/pod-spaces/Alice Walker (default)/Marriage License/Marriage License.databook.md>) differ because Alice shares the trip and the marriage, so she is a principal there and the pod stays in her default space.

Two of these show the matter at work. [*Sophia Walker*](<example/pod-spaces/Alice Walker (default)/Sophia Walker/Sophia Walker.databook.md>) and [*Sophia's Health*](<example/pod-spaces/Sophia Walker/Sophia's Health/Sophia's Health.databook.md>) have the same matter, Sophia, and different principals, because one tag is a relationship and the other names her own life. And [*Kyoto Trip 2027*](<example/pod-spaces/Alice Walker (default)/Kyoto Trip 2027/Kyoto Trip 2027.databook.md>) and a pod holding only the Alice–Dave relationship have the same two parties and different matters: the trip has a form whose topic is the trip. Without that form, the trip pod tagged Trips would still be about the trip, by the third step; untagged, or tagged with a relationship such as Immediate Family, it would be about the two of them. Either way the principals include Alice, so the pod sits in her default space. [*Alice Walker*](<example/pod-spaces/Acme/Alice Walker/Alice Walker.databook.md>) in Acme's space is the one pod about M herself that M is not a principal of: the tag comes from the Organization branch, so its principal is Acme, and Acme's space is the only candidate whose subject is Acme.

The rule places pods, not claims, and Alice uses that latitude once: Paula is also one of Acme's employees. A pod recording that would belong in Acme's space, tagged `podcat:Employees`, but Alice keeps no such pod. She keeps that claim in her [*Paula Arnold*](<example/pod-spaces/Alice Walker (default)/Paula Arnold/Paula Arnold.databook.md>) relationship pod instead, which holds whatever she chooses to keep about Paula, and gathers it with her #Acme user tag. A claim can also be made in more than one pod: the name of Sophia's doctor is in [*Jane Starostina*](<example/pod-spaces/Sophia Walker/Jane Starostina/Jane Starostina.databook.md>) and, copied, in [*Appointment*](<example/pod-spaces/Sophia Walker/Appointment/Appointment.databook.md>).

## Alice's Pods and Spaces

Alice holds forty-four pods in all. Every one carries a category tag, and each sits in one of her pod spaces (see [Pod Spaces](#pod-spaces)). The sections below follow the taxonomy: the top-level categories of its Person, Pet and Organization branches, in the order README lists them, each taking the pods whose category tag falls beneath it, whichever space they sit in. A top-level category that none of Alice's pods falls under says so. [Pods Mentioned](#pods-mentioned) lists the pods in the same order.

### Person Categories

Thirty-five of Alice's pods carry a tag from the Person branch. Twenty-nine sit in her default space, and the other six in her spaces for Sophia and for Paula, which are rooted at `podcat:Person` too.

#### Family

Three pods fall under Family, all in Alice's default space: one for her daughter, one for her mother, and one for her cat.

##### Sophia Walker

To capture her relationship with her daughter, Sophia Walker, Alice created a [*Sophia Walker*](<example/pod-spaces/Alice Walker (default)/Sophia Walker/Sophia Walker.databook.md>) pod, tagged `podcat:ImmediateFamily` and carrying her user tag "Sophia". Its two members are Alice herself ([graph 21](<example/pod-spaces/Alice Walker (default)/Sophia Walker/Sophia Walker.databook.md#graph-21>)) and her husband Dave ([graph 5](<example/pod-spaces/Alice Walker (default)/Sophia Walker/Sophia Walker.databook.md#graph-05>)), who declined the suggested `podcat:ImmediateFamily` when he joined and tagged the pod "Sophia" himself. Alice has not shared the pod with Sophia, so she is not one of its members: Alice selected the pod and tapped **Add Tool**, and from the modal dialog that asks which template the new form's information should follow, she kept the default, *Contact Info* (`pshapes:ContactInfoShape`) — the dialog offers many other choices alongside it, from *Debit Card* to [*Passport*](<example/pod-spaces/Alice Walker (default)/Passport/Passport.databook.md>) to *Trip Itinerary* (see app-behavior.md's [Adding a Tool](app-behavior.md#adding-a-tool)). That added a hand-entered graph about Sophia, held by a form tool on the pod ([graph 7](<example/pod-spaces/Alice Walker (default)/Sophia Walker/Sophia Walker.databook.md#graph-07>)). That manual step is what gives a pod tagged only `podcat:ImmediateFamily` — a category whose template pod declares no tool — a form tool all the same, with Sophia as its derived subject (see integrity.md's YAML-4).

The pod shows each of its three people through both of its members' eyes. Besides his own member entry, Dave has an entry in Alice's member form ([graph 150](<example/pod-spaces/Alice Walker (default)/Sophia Walker/Sophia Walker.databook.md#graph-150>)), and Alice one in his ([graph 149](<example/pod-spaces/Alice Walker (default)/Sophia Walker/Sophia Walker.databook.md#graph-149>)), as Alice and Bob Johnson do in theirs. Dave's own record of Sophia is the form tool's second graph ([graph 148](<example/pod-spaces/Alice Walker (default)/Sophia Walker/Sophia Walker.databook.md#graph-148>)), beside Alice's, the one per member the tool allows. Where their claims meet, they agree, complement each other or conflict, as [Conflict and complementarity](#conflict-and-complementarity) under Health sets out.

The pods about Sophia's own health sit in Alice's space for Sophia, under [Health](#health).

##### Paula Arnold

Alice's mother, Paula Arnold, is also one of the Acme employees Alice works with. Alice's [*Paula Arnold*](<example/pod-spaces/Alice Walker (default)/Paula Arnold/Paula Arnold.databook.md>) pod sits in her default space, tagged `podcat:ImmediateFamily` alone, since family takes precedence over work; the Acme connection is carried by her #Acme user tag and by what the pod's form records, a `podcat:Employees` tag being out of reach of a pod in a Person-rooted space. Alice has not yet shared the pod with Paula, so it is a single-member pod: its one `member` entry is Alice's own claims about herself ([graph 20](<example/pod-spaces/Alice Walker (default)/Paula Arnold/Paula Arnold.databook.md#graph-20>)). Paula, not being a member, cannot have a member entry, so Alice added a form tool about her by hand, choosing Contact Info exactly as she did for Sophia; its graph ([graph 6](<example/pod-spaces/Alice Walker (default)/Paula Arnold/Paula Arnold.databook.md#graph-06>)) records Paula's name and that she is Alice's mother, and makes Paula the pod's derived subject.

The same graph holds Paula's phone number, which Alice copied from Paula's own member entry in the [*Medical*](<example/pod-spaces/Ginger/Medical/Medical.databook.md>) pod about Ginger, which the two of them share ([graph 57](<example/pod-spaces/Ginger/Medical/Medical.databook.md#graph-57>)). The copy is Alice's claim in her record of Paula, and it carries `prov:wasDerivedFrom` naming graph 57, where Paula claimed it. The app copied it without a warning, since the [*Paula Arnold*](<example/pod-spaces/Alice Walker (default)/Paula Arnold/Paula Arnold.databook.md>) pod's only member is Alice, who received the number in [*Medical*](<example/pod-spaces/Ginger/Medical/Medical.databook.md>). Had Alice copied it instead into the [*Boston Hub Society*](<example/pod-spaces/Alice Walker (default)/Boston Hub Society/Boston Hub Society.databook.md>) pod, whose members include Bob, the app would first have told her that Paula shared the number in [*Medical*](<example/pod-spaces/Ginger/Medical/Medical.databook.md>) and that Bob would see it, and copied it only once she confirmed. See app-behavior.md's [Copying Content Between Pods](app-behavior.md#copying-content-between-pods).

Paula's car and her doctor have pods in Alice's space for Paula, under [Vehicles](#vehicles) and [Health](#health).

##### Ginger

Alice also has a cat, Ginger, and three pods about him, all three carrying her user tag #Ginger, which her all-spaces Ginger view searches for. The first is a [*Ginger*](<example/pod-spaces/Alice Walker (default)/Ginger/Ginger.databook.md>) pod for this specific pet, in Alice's default space and tagged `podcat:Pets`, the Person-branch concept for a pet in its owner's life. `podcat:Pets` sits under `podcat:Family` beside `podcat:ImmediateFamily`, so Alice's Family view, and a question to her Assistant about her family, finds Ginger along with Sophia and Paula. The other two belong to Ginger's own life, so Alice keeps them in her pod space for Ginger, rooted at `podcat:Pet` (see [Pet Categories](#pet-categories) below). Tagging it `podcat:Pets` gave it the form tool that concept's template declares, whose graph ([graph 37](<example/pod-spaces/Alice Walker (default)/Ginger/Ginger.databook.md#graph-37>)) records Ginger as a real `pets:Pet` individual rather than a bare label: his name, species (*Felis catus*, an NCBITaxon class IRI), breed (VBO's own "Mixed Breed (Cat)" class), birth date, and current body weight. Its required `member` entry ([graph 36](<example/pod-spaces/Alice Walker (default)/Ginger/Ginger.databook.md#graph-36>)) is the usual given-name stub.

#### Friends & Community

Six pods fall under Friends & Community: three for people Alice knows, tagged Friends & Others, one for a person she works with, tagged Colleagues, and two for groups she belongs to, one tagged Groups and one tagged with an extension concept that maps to Groups.

##### Bob, Fred and Pebbles

Alice knows two people, Bob and Fred. She has created a two-member pod for each, tagged `podcat:FriendsOthers`, sharing one with Bob and the other with Fred. Both turn up in her Friends & Others view; neither turns up in her Family view, since `podcat:FriendsOthers` sits under `podcat:FriendsCommunity`, not under `podcat:Family`.

In her shared [*Bob Johnson*](<example/pod-spaces/Alice Walker (default)/Bob Johnson/Bob Johnson.databook.md>) pod Alice has included some claims about herself ([graph 12](<example/pod-spaces/Alice Walker (default)/Bob Johnson/Bob Johnson.databook.md#graph-12>)), such as her given name "Alice" and her family name "Walker", and, in her entry in Bob's member form, her claim that Bob's favorite drink is an oat milk cappuccino and that she has known him since 2019, Contact Info's Known since field (`acq:knownSince`, here a bare year) ([graph 4](<example/pod-spaces/Alice Walker (default)/Bob Johnson/Bob Johnson.databook.md#graph-04>)). Bob has claimed some contact information about himself ([graph 2](<example/pod-spaces/Alice Walker (default)/Bob Johnson/Bob Johnson.databook.md#graph-02>)), and he claims that Alice's favorite drink is Pepsi ([graph 8](<example/pod-spaces/Alice Walker (default)/Bob Johnson/Bob Johnson.databook.md#graph-08>)). Alice keeps her own view of that in the pod's [meta note](<example/pod-spaces/Alice Walker (default)/Bob Johnson/Bob Johnson.meta.md>), her personal note about the pod, which Bob never sees: Pepsi isn't her favorite, and she has decided not to tell him. It also links to her [*Boston Hub Society*](<example/pod-spaces/Alice Walker (default)/Boston Hub Society/Boston Hub Society.databook.md>) pod, where Bob is a member too, and carries a to-do for her before the next meeting (see [Meta Note Permissions](app-behavior.md#meta-note-permissions) in app-behavior.md).

In her [*Fred Flintstone*](<example/pod-spaces/Alice Walker (default)/Fred Flintstone/Fred Flintstone.databook.md>) pod, Alice's member entry ([graph 29](<example/pod-spaces/Alice Walker (default)/Fred Flintstone/Fred Flintstone.databook.md#graph-29>)) carries her social network with Fred: a `p:namedMember` mention of "Fred Flintstone" that Alice confirmed is `:Fred_Flintstone`, from which the app wrote the network's member part (*has member part*, `BFO_0000115`) for him. Every social network in the example works this way. Fred has claimed his own persona ([graph 31](<example/pod-spaces/Alice Walker (default)/Fred Flintstone/Fred Flintstone.databook.md#graph-31>)). The pod also holds both kinds of file as placeholders: `file 1.md` and `file 2.md`, `sources:Document` individuals asserted in Alice's graph, so Alice claims them and they travel with that graph; and `attachment 1.md` and `attachment 2.md`, attachments that no graph claims and that every member of the pod receives.

In her [*Pebbles Flintstone*](<example/pod-spaces/Alice Walker (default)/Pebbles Flintstone/Pebbles Flintstone.databook.md>) pod, Alice keeps her own relationship with Fred's daughter Pebbles, whom she knows through Fred. Pebbles is Fred's family, not Alice's, so the pod is tagged `podcat:FriendsOthers` like his, never from Family, and it sits beside Fred's [*Fred Flintstone*](<example/pod-spaces/Alice Walker (default)/Fred Flintstone/Fred Flintstone.databook.md>) pod in her default space rather than beneath it: pods do not nest. The tag says only that Pebbles is one of Alice's Friends & Others. That she is Fred's daughter is recorded in the pod's content (see README's [What categories don't do](README.md#pod-categories)): Alice has not shared the pod with Pebbles, who is not a member of it, so Alice added a Contact Info form by hand ([graph 117](<example/pod-spaces/Alice Walker (default)/Pebbles Flintstone/Pebbles Flintstone.databook.md#graph-117>)), whose topic is `:Pebbles_Flintstone` and which records Fred as her relative: a `p:RelativeMention` whose relationship is *is daughter of* (`cco:ont00001858`), naming "Fred Flintstone", which Alice confirmed is `:Fred_Flintstone`. With the match confirmed, the app also wrote the CCO link itself, `:Pebbles_Flintstone` *is daughter of* `:Fred_Flintstone`. Its one member entry ([graph 116](<example/pod-spaces/Alice Walker (default)/Pebbles Flintstone/Pebbles Flintstone.databook.md#graph-116>)) carries Alice's given name and her social network with Pebbles, the record of Alice's own relationship with her. Because `:Fred_Flintstone` is the derived subject of the [*Fred Flintstone*](<example/pod-spaces/Alice Walker (default)/Fred Flintstone/Fred Flintstone.databook.md>) pod, the app shows a [party link](app-behavior.md#party-links) on each pod to the other, "Open pod: Fred Flintstone" and "Open pod: Pebbles Flintstone". Fred needs no space for this: a space is for a life Alice helps run, and Pebbles is part of hers as a friend.

Bob's and Fred's are bare two-member pods, so each pod's name is its member's own rather than shared. Alice named the first "Bob Johnson" on her side, but when she shared it Bob's app did not copy that name — it is Alice's name for *him*. It took the given name from Alice's own member graph ([graph 12](<example/pod-spaces/Alice Walker (default)/Bob Johnson/Bob Johnson.databook.md#graph-12>)) and named the pod "Alice" on Bob's side, and either of them may rename their own copy without touching the other's (see app-behavior.md's [Naming, Renaming, and Sharing](app-behavior.md#naming-renaming-and-sharing)).

Alice syncs both pods with her Apple Contacts address book through a `pod:Contacts` connector on her own copy of each, and Bob and Fred sit in her Apple Contacts group "Christmas List". Each pod therefore carries a hidden module tag in namespace `foundation.mee.applecontacts`, key `group`, value `Christmas List`, which is how the connector can carry a later edit back to the right group (see app-behavior.md's [Apple Contacts](app-behavior.md#apple-contacts)). Neither the tag nor the connector reaches Bob or Fred.

<p align="center"><img src="example/images/friends-others.png" alt="Friends & Others pods"></p>

##### A Colleague Who Moved On

Alice met Priya Shah when Priya was ScooterZone's operations lead on Acme's RocketScooter project. While their working relationship stayed within that one dealing, Priya was one of ScooterZone's people, and her pod sat in Alice's ScooterZone space tagged `podcat:Employees`, as [Sam Rivera](#employees)'s still does. Priya then left ScooterZone for Northwind Labs, and she and Alice kept working together. Their working relationship now spans more than one organizational setting, which by README's [rule](README.md#placing-pods-in-spaces) makes Priya a colleague: the relationship is Alice's own, as a friendship would be. So Alice moved [*Priya Shah*](<example/pod-spaces/Alice Walker (default)/Priya Shah/Priya Shah.databook.md>) to her default space and retagged it `podcat:Colleagues`; Employees, from the Organization branch, cannot sit in a Person-rooted space. She keeps no other pod about Priya, though she could keep one in her ScooterZone space about Priya's time there, and the app would link the two. Her member entry records the connection ([graph 151](<example/pod-spaces/Alice Walker (default)/Priya Shah/Priya Shah.databook.md#graph-151>)), and a form tool she added by hand holds Priya's Contact Info, now with her Northwind Labs email, employer and title ([graph 152](<example/pod-spaces/Alice Walker (default)/Priya Shah/Priya Shah.databook.md#graph-152>)).

##### Boston Hub Society

Alice is a member of the Boston Hub Society, an informal professional networking society. In our example BHS runs a PDN node of its own, allowing it to participate directly in Alice's [*Boston Hub Society*](<example/pod-spaces/Alice Walker (default)/Boston Hub Society/Boston Hub Society.databook.md>) pod alongside Alice and Bob through the service it provides: what joins the pod is `:BHS_Service`, the `s:ServiceProvider` the society provides, carrying `s:providedBy :BHS` (see [Service Ontology](README.md#service-ontology)). The pod has three members. Alice maintains her BHS profile in [graph 14](<example/pod-spaces/Alice Walker (default)/Boston Hub Society/Boston Hub Society.databook.md#graph-14>). Bob, another member, keeps his own profile updated in [graph 3](<example/pod-spaces/Alice Walker (default)/Boston Hub Society/Boston Hub Society.databook.md#graph-03>). BHS contributes the identity it presents in [graph 1](<example/pod-spaces/Alice Walker (default)/Boston Hub Society/Boston Hub Society.databook.md#graph-01>): that graph's subject is `:BHS_Service`, but its claimant is `:BHS`, the organization, since the society is the party really making the claim. BHS also claims the pod's one tool graph — its own organizational profile, recording that the society currently has 80 members and where its website lives ([graph 92](<example/pod-spaces/Alice Walker (default)/Boston Hub Society/Boston Hub Society.databook.md#graph-92>)). That tool's topic is what makes the pod's derived subject `:BHS` alone, rather than the set of all three member subjects (see integrity.md's YAML-4). The template pod for `bhscat:BostonHubSociety` declares that form tool, naming its shape up front — `pod:formShape oshapes:OrganizationShape` — so Alice's pod gained it when she tagged it.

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

##### Chestnut Hill Village Association

The second pod in the same diagram is Alice's neighborhood association — the homeowners on the three streets that make up Chestnut Hill Village. It shares the Groups view with the Boston Hub Society, but carries the core `podcat:Groups` category tag rather than an extension concept, and it is the opposite case in one respect: the association runs no PDN node of its own, so nothing joins the pod on its behalf and Alice enters its profile herself. Its tool's topic — the association as an `o:Organization` in its own right, with the number of households it covers and its public website — is therefore claimed by `:Self` ([graph 101](<example/pod-spaces/Alice Walker (default)/Chestnut Hill Village Association/Chestnut Hill Village Association.databook.md#graph-101>)), whereas BHS claims its own equivalent (graph 92). Alongside Alice's own profile ([graph 9](<example/pod-spaces/Alice Walker (default)/Chestnut Hill Village Association/Chestnut Hill Village Association.databook.md#graph-09>)), two of her neighbors are members who keep their own profiles updated from their own instances of the app: Marcy ([graph 45](<example/pod-spaces/Alice Walker (default)/Chestnut Hill Village Association/Chestnut Hill Village Association.databook.md#graph-45>)) and Henry ([graph 100](<example/pod-spaces/Alice Walker (default)/Chestnut Hill Village Association/Chestnut Hill Village Association.databook.md#graph-100>)). The topic still governs the derived subject, so this pod is about `:CHVA` rather than about its three members (see integrity.md's YAML-4). What the association actually does day to day — its recommended contractors (plumbers, electricians, lawn care and the like), the dates of its annual in-person meeting and its annual spring cleanup event, the name of the current president, and its annual dues — is free text rather than modeled data, and lives in the pod's note (see app-behavior.md's [Note Area](app-behavior.md#note-area)) rather than in any of its graphs — in this repo's scaffolding, the [`Chestnut Hill Village Association.md`](<example/pod-spaces/Alice Walker (default)/Chestnut Hill Village Association/Chestnut Hill Village Association.md>) file beside its DataBook. It and the [*Thanksgiving 2027*](<example/pod-spaces/Alice Walker (default)/Thanksgiving 2027/Thanksgiving 2027.databook.md>) pod's note, which four members edit together (see [Occasions](#occasions)), are the example's two substantial notes. The only other note with content is the [*Fred Flintstone*](<example/pod-spaces/Alice Walker (default)/Fred Flintstone/Fred Flintstone.databook.md>) pod's, a two-item to-do list Alice and Fred keep between them; every other pod here carries its content in graphs alone, and so has no note file.

#### Health

Five pods fall under Health, all of them about care Alice arranges: three for her daughter in her space for Sophia, one for her mother in her space for Paula, and one for herself in her default space.

##### Taking Care of Sophia

Alice spends time taking care of her daughter, so she has assembled some information about Sophia in pods she has not shared, each carrying the same "Sophia" user tag so that her Sophia view gathers them alongside the [*Sophia Walker*](<example/pod-spaces/Alice Walker (default)/Sophia Walker/Sophia Walker.databook.md>) pod. In the [*Sophia's Health*](<example/pod-spaces/Sophia Walker/Sophia's Health/Sophia's Health.databook.md>) pod (`podcat:Health`), Alice keeps a record of Sophia's physical characteristics such as height, eye color, and hair color, held by the pod's form tool ([graph 17](<example/pod-spaces/Sophia Walker/Sophia's Health/Sophia's Health.databook.md#graph-17>)). This is a single-member pod whose subject is Sophia; its required `member` entry is a minimal graph about Alice herself ([graph 35](<example/pod-spaces/Sophia Walker/Sophia's Health/Sophia's Health.databook.md#graph-35>)).

In a [*Jane Starostina*](<example/pod-spaces/Sophia Walker/Jane Starostina/Jane Starostina.databook.md>) pod (`podcat:PrimaryCarePhysicians`), Alice keeps a record of Dr. Jane Starostina, Sophia's primary care physician, held by the pod's form tool ([graph 25](<example/pod-spaces/Sophia Walker/Jane Starostina/Jane Starostina.databook.md#graph-25>)). This is a single-member pod whose subject is Jane; its required `member` entry is again a minimal graph about Alice ([graph 34](<example/pod-spaces/Sophia Walker/Jane Starostina/Jane Starostina.databook.md#graph-34>)).

Alice's husband Dave is involved in taking care of their daughter. The two parents need to arrange medical appointments, and to do so they need to share and synchronize medical information about Sophia: her list of medications, medical history, health insurance policy, contact information, and so on. To work on this as a team, Alice has created an [*Appointment*](<example/pod-spaces/Sophia Walker/Appointment/Appointment.databook.md>) pod (`podcat:MedicalAppointments`) and shared it with Dave; its two members are Alice ([graph 30](<example/pod-spaces/Sophia Walker/Appointment/Appointment.databook.md#graph-30>)) and Dave ([graph 28](<example/pod-spaces/Sophia Walker/Appointment/Appointment.databook.md#graph-28>)). Her `#Sophia` user tag on it is hers alone: Dave received the pod's content, and her category tag as a suggestion, but never the user tag. Dave, who tags only with words of his own, declined `podcat:MedicalAppointments` and tagged the pod `#Sophia` too. The two tags are spelled the same, but each was typed by its own member and lives only in that member's copy. They both use its form, which holds Sophia's care summary and her next appointment ([graph 26](<example/pod-spaces/Sophia Walker/Appointment/Appointment.databook.md#graph-26>)): a `med:CareSummary` with her two medications, her allergy, her history and her insurance, and a `med:Appointment` for her annual checkup. The medications use the same structured `med:Medication` model as Ginger's (see [Pet Health](#pet-health)). The graph includes Sophia's doctor (primary care physician) as a `mention:PersonMention`: the name "Dr. Jane Starostina", and, since Alice confirmed who that is, `:Jane_Starostina`, whose details the app copies from the [*Jane Starostina*](<example/pod-spaces/Sophia Walker/Jane Starostina/Jane Starostina.databook.md>) pod ([graph 25](<example/pod-spaces/Sophia Walker/Jane Starostina/Jane Starostina.databook.md#graph-25>)), and names her as the appointment's provider. The pod also carries a photo of Sophia's insurance card, `sophia-insurance-card.png`, as an attachment: both parents receive it, and neither graph claims it.

Three of these pods — [*Sophia's Health*](<example/pod-spaces/Sophia Walker/Sophia's Health/Sophia's Health.databook.md>), [*Jane Starostina*](<example/pod-spaces/Sophia Walker/Jane Starostina/Jane Starostina.databook.md>) and [*Appointment*](<example/pod-spaces/Sophia Walker/Appointment/Appointment.databook.md>) — belong to Sophia's life rather than to Alice's own, so Alice keeps them in a pod space for Sophia (see [Pod Spaces](#pod-spaces) above). Their tags mean what they would in Alice's own space — health, a primary care physician, a medical appointment — but Sophia's. Dave received the [*Appointment*](<example/pod-spaces/Sophia Walker/Appointment/Appointment.databook.md>) pod with no word of Alice's space, and where it sits on his side is his own choice. Its name, though, is shared: like [*Sophia Walker*](<example/pod-spaces/Alice Walker (default)/Sophia Walker/Sophia Walker.databook.md>), it is a two-member pod whose form tool is about a third party, Sophia, so it is not a bare two-member pod, and its one name is kept in sync on both sides and renamable by either parent (see app-behavior.md's [Naming, Renaming, and Sharing](app-behavior.md#naming-renaming-and-sharing)). Were Alice to record Sophia's Social Security number, it would go there too, in a pod of its own tagged `podcat:SSNs` like her own [*SSN*](<example/pod-spaces/Alice Walker (default)/SSN/SSN.databook.md>) pod: it is Sophia's government record, not Alice's immediate family, so it does not belong in the [*Sophia Walker*](<example/pod-spaces/Alice Walker (default)/Sophia Walker/Sophia Walker.databook.md>) pod, and if Dave should hold it as well, Alice shares the SSN pod with him.

<p align="center"><img src="example/images/sophia-1.png" alt="Sophia's pods, part 1 — Sophia Walker, in Alice's default space"></p>

<a id="conflict-and-complementarity"></a>
**Conflict and complementarity.** Because every person in the *Sophia Walker* pod has a graph claimed by Alice and one claimed by Dave, each of the pod's three forms (Sophia's form tool and Alice's and Dave's member forms) gathers two claimants' values field by field. Each field the two graphs touch falls into one of three cases:

| Case | When | What the form shows |
|---|---|---|
| **Agreement** | Both claimants give the same value | The one value, claimed by both |
| **Complementarity** | Only one claimant fills the field | That claimant's value, with nothing to set against it |
| **Conflict** | Both fill a single-valued field, with different values | Both values side by side, each marked with its claimant |

Neither graph overrides the other: each value stays its own claimant's claim, and a conflict stands until one of them changes their own. A repeatable field, such as Remarks, phones or emails, never conflicts: two claimants' different values there are simply both listed. The pod has one conflict about each of its three people. Every complementary value in it fills a field the other claimant left empty.

**Sophia** — her form tool, Alice's graph [7](<example/pod-spaces/Alice Walker (default)/Sophia Walker/Sophia Walker.databook.md#graph-07>) and Dave's graph [148](<example/pod-spaces/Alice Walker (default)/Sophia Walker/Sophia Walker.databook.md#graph-148>):

| Field | Alice says | Dave says | Case |
|---|---|---|---|
| Given name | Sophia | Sophia | Agreement |
| Family name | Walker | Walker | Agreement |
| Birthdate | 2014-05-12 | 2014-05-21 | **Conflict** |
| Alternate name | — | Soph | Complementarity |
| Remarks | — | Plays defense on her school soccer team | Complementarity |

**Alice** — her member form, her own graph [21](<example/pod-spaces/Alice Walker (default)/Sophia Walker/Sophia Walker.databook.md#graph-21>) and Dave's graph [150](<example/pod-spaces/Alice Walker (default)/Sophia Walker/Sophia Walker.databook.md#graph-150>):

| Field | Alice says | Dave says | Case |
|---|---|---|---|
| Given name | Alice | Alice | Agreement |
| Job title | Software Engineer | Senior Software Engineer | **Conflict** |
| Alternate name | Alice Walker | — | Complementarity |
| Relatives | Sophia Walker, her daughter | — | Complementarity |
| Social network | Sophia Walker, Dave | — | Complementarity |
| Remarks | — | Ring size: 6 | Complementarity |

**Dave** — his member form, his own graph [5](<example/pod-spaces/Alice Walker (default)/Sophia Walker/Sophia Walker.databook.md#graph-05>) and Alice's graph [149](<example/pod-spaces/Alice Walker (default)/Sophia Walker/Sophia Walker.databook.md#graph-149>):

| Field | Dave says | Alice says | Case |
|---|---|---|---|
| Given name | Dave | Dave | Agreement |
| Organization name | Self-Employed | Butte County Office of Education | **Conflict** |
| Remarks | — | Shirt size: L; shoe size: 11 | Complementarity |

In all:

| About | Agreements | Complementary values | Conflicts |
|---|---|---|---|
| Sophia | 2 | 2, both Dave's | 1 — birthdate |
| Alice | 1 | 4: 3 hers, 1 Dave's | 1 — job title |
| Dave | 1 | 1, Alice's | 1 — employer |

<p align="center"><img src="example/images/sophia-2.png" alt="Sophia's pods, part 2 — Soccer Carpool, Sophia's Health, Jane Starostina and Appointment, in Alice's space for Sophia"></p>

##### Primary Care Physicians

Alice keeps a pod for her own primary care physician, [*Marcus Bell*](<example/pod-spaces/Alice Walker (default)/Marcus Bell/Marcus Bell.databook.md>), in her default space, and one for her mother's, [*Ruth Alvarez*](<example/pod-spaces/Paula Arnold/Ruth Alvarez/Ruth Alvarez.databook.md>), in her space for Paula. Like [*Jane Starostina*](<example/pod-spaces/Sophia Walker/Jane Starostina/Jane Starostina.databook.md>), each is tagged `podcat:PrimaryCarePhysicians` and holds the Primary Care Physician form ([graph 110](<example/pod-spaces/Alice Walker (default)/Marcus Bell/Marcus Bell.databook.md#graph-110>), [graph 112](<example/pod-spaces/Paula Arnold/Ruth Alvarez/Ruth Alvarez.databook.md#graph-112>)), and each pod's required `member` entry ([graph 109](<example/pod-spaces/Alice Walker (default)/Marcus Bell/Marcus Bell.databook.md#graph-109>), [graph 111](<example/pod-spaces/Paula Arnold/Ruth Alvarez/Ruth Alvarez.databook.md#graph-111>)) is the usual given-name stub. Only their spaces tell the three doctors' pods apart, which is why her Primary Care Physicians view shows them side by side (see [Pod Spaces](#pod-spaces)).

#### Emergency

##### Emergency Plan

Dave created the Walker household's [*Emergency*](<example/pod-spaces/Alice Walker (default)/Emergency/Emergency.databook.md>) pod (`podcat:Emergency`) and shared it with Alice and with Sophia, who joined from her own instance of the app. Alice keeps it in her default space. Its form's topic is the plan itself, `:Walker_Emergency_Plan`, and each of the three members contributes one graph about it, which the app shows merged as one plan. Dave's part ([graph 129](<example/pod-spaces/Alice Walker (default)/Emergency/Emergency.databook.md#graph-129>)) is the household's: a neighbor to call, two meeting places, an evacuation plan (the house is in Paradise, California, where a wildfire can close the roads), where the gas, water and electric shutoffs are, and his own `emergency:CoveredPerson` entry. Alice's part ([graph 132](<example/pod-spaces/Alice Walker (default)/Emergency/Emergency.databook.md#graph-132>)) adds her own entry and her mother Paula as a contact, and Sophia's ([graph 133](<example/pod-spaces/Alice Walker (default)/Emergency/Emergency.databook.md#graph-133>)) adds Sophia's entry, her allergy and her asthma. Each person states what responders need to know about their own health, so each is the claimant of their own facts. The three `member` entries are the usual given-name stubs: Alice's ([graph 128](<example/pod-spaces/Alice Walker (default)/Emergency/Emergency.databook.md#graph-128>)), Dave's ([graph 130](<example/pod-spaces/Alice Walker (default)/Emergency/Emergency.databook.md#graph-130>)) and Sophia's ([graph 131](<example/pod-spaces/Alice Walker (default)/Emergency/Emergency.databook.md#graph-131>)), which Sophia claims herself.

Paula's phone number is a copy. Paula gave it in her member entry in the [*Medical*](<example/pod-spaces/Ginger/Medical/Medical.databook.md>) pod about Ginger (graph 57), and Alice copied it into the plan; an `rdf:Statement` reifying the copied triple carries `prov:wasDerivedFrom` naming graph 57. Dave and Sophia are members of this pod but not of the [*Medical*](<example/pod-spaces/Ginger/Medical/Medical.databook.md>) pod, so before copying, the app warned Alice that the number would reach them for the first time, and she went ahead. It is the example's one copy made with a warning (app-behavior.md's [Copying Content Between Pods](app-behavior.md#copying-content-between-pods)). If Paula's number changes, the app offers to update every copy.

<p align="center"><img src="example/images/emergency.png" alt="The Walker household's Emergency pod — Dave's, Alice's and Sophia's parts of the plan, and their three member entries"></p>

#### Money

##### Checking Account and Debit Card

Alice has a checking account (and associated debit card) at Citibank. In our example Citibank runs its own node on The Mee Foundation's Personal Data Network (PDN; see [README](README.md#elepod-ontologies)) and participates directly, claiming the [*Citibank*](<example/pod-spaces/Alice Walker (default)/Citibank/Citibank.databook.md>) pod's (`podcat:BankingPayments`) tool content — a debit card, a checking account, and Citibank's own record of Alice's online service account — in [graph 76](<example/pod-spaces/Alice Walker (default)/Citibank/Citibank.databook.md#graph-76>). In the diagram that graph is colored green because the claimant is Citibank, not Alice. Citibank also claims its own member entry, [graph 27](<example/pod-spaces/Alice Walker (default)/Citibank/Citibank.databook.md#graph-27>) — the identity the bank presents as one of the pod's two members, carried by `:Citibank_Service`, the `s:ServiceProvider` it provides — and that graph is green for the same reason. Alice separately self-asserts her own username and password for that same online account in [graph 75](<example/pod-spaces/Alice Walker (default)/Citibank/Citibank.databook.md#graph-75>). Its service URI she copied from Citibank's record in graph 76, which makes it her claim in graph 75. The URI is a literal the account holds directly, with no node of its own, so the origin is recorded on an `rdf:Statement` reifying that triple, carrying `prov:wasDerivedFrom` naming graph 76. The copy stays within the pod, whose members all received the URI, so the app made it without a warning (see app-behavior.md's [Copying Content Between Pods](app-behavior.md#copying-content-between-pods)). Her own required given-name member entry is [graph 77](<example/pod-spaces/Alice Walker (default)/Citibank/Citibank.databook.md#graph-77>), which also carries her own notes about Citibank as an institution.

<p align="center"><img src="example/images/money.png" alt="Financial pods"></p>

#### Home & Belongings

##### Current and Former Homes

Alice lived in Boston until August 2025 and now lives in Paradise, CA. Her [*Paradise*](<example/pod-spaces/Alice Walker (default)/Paradise/Paradise.databook.md>) pod is tagged `podcat:Homes`, and her [*Boston*](<example/pod-spaces/Alice Walker (default)/Boston/Boston.databook.md>) pod `podcat:Homes` and `podcat:Former`, the qualifier that marks a pod as no longer current, so a search for `podcat:Homes` finds both and a search for `podcat:Former` finds only Boston. Boston was tagged `podcat:Homes` while she lived there, and adding that tag gave the pod the `residences:Residence` form tool `podcat:Homes`'s template declares (see app-behavior.md's [Lazy Instantiation](app-behavior.md#lazy-instantiation)). When she moved she added `podcat:Former`, whose template declares no tool; the pod kept its Home tag and the form that came with it. Both pods carry a form tool: each `pod:member` entry ([graph 13](<example/pod-spaces/Alice Walker (default)/Boston/Boston.databook.md#graph-13>), [graph 18](<example/pod-spaces/Alice Walker (default)/Paradise/Paradise.databook.md#graph-18>)) is the usual bare given-name stub, and each tool graph carries the actual `residences:Residence` — Boston's in [graph 82](<example/pod-spaces/Alice Walker (default)/Boston/Boston.databook.md#graph-82>), Paradise's in [graph 83](<example/pod-spaces/Alice Walker (default)/Paradise/Paradise.databook.md#graph-83>).

The [*Paradise*](<example/pod-spaces/Alice Walker (default)/Paradise/Paradise.databook.md>) pod also carries a second form, the example's one pod with more than one. When Alice set up her gas and electric service in Paradise, she kept her PG&E account in the pod for the home it serves rather than in a pod of its own: she selected the pod, tapped **Add Tool**, and picked the Service Account form type, though `podcat:Homes`'s template declares only the Residence form (see app-behavior.md's [Adding a Tool](app-behavior.md#adding-a-tool)). She could instead have given PG&E a pod of its own tagged `podcat:HomeProviders`, whose template supplies the same Service Account form. Its one graph ([graph 113](<example/pod-spaces/Alice Walker (default)/Paradise/Paradise.databook.md#graph-113>)) holds the account — service name, username, service URI and password — typed `sa:ServiceAccount` like her [*Google*](<example/pod-spaces/Alice Walker (default)/Google/Google.databook.md>) and [*ATT*](<example/pod-spaces/Alice Walker (default)/ATT/ATT.databook.md>) accounts. The two forms have different topics, the residence being about Alice herself and the new form about `:Alice_PGE_Account`, so the pod's derived subject is both together.

<p align="center"><img src="example/images/home.png" alt="Home pods"></p>

##### Possessions (Things)

Alice, like everyone, owns (or borrows, or rents) zillions of things. A few of them are described in her [*Things*](<example/pod-spaces/Alice Walker (default)/Things/Things.databook.md>) pod (`podcat:Things`), in [graph 22](<example/pod-spaces/Alice Walker (default)/Things/Things.databook.md#graph-22>), the Possessions form the category declares, which concentrates on cards: a plastic driver's license card, a payment card, a health insurance card, and a Social Security card. Alice also has a wallet, and keeps three of the cards in it. She told her Assistant she had moved her Social Security card from her wallet to a filing cabinet in her bedroom, though she had never mentioned either before. The card's Kept in field is pick-or-create (see app-behavior.md's [How a Field's Value Comes to Exist](app-behavior.md#how-a-fields-value-comes-to-exist)): no place she had named matched "filing cabinet", so the Assistant's plan created `:Alice_Bedroom_FilingCabinet`, a CCO Container, located in a new `:Alice_Bedroom`, a BFO Site, located in `:Alice_Home`, the home her [*Marriage License*](<example/pod-spaces/Alice Walker (default)/Marriage License/Marriage License.databook.md>) pod already records (graph 115, where her vault in the attic is too). Since the move replaced where the card was kept, it was a plan rather than a direct recording. The cabinet's and the bedroom's names and enclosing places are asserted in graph 22, the graph that created them; graph 22 re-asserts only `:Alice_Home`'s bare type. She has a vehicle too — see [Vehicles](#vehicles) below. Everything else she owns is out of scope for this example.

Here are a few lines from [graph 22](<example/pod-spaces/Alice Walker (default)/Things/Things.databook.md#graph-22>):

```turtle
:Self persona:hasWallet :Alice_Wallet ;
    persona:hasPhysicalCard :Alice_HealthInsuranceCard ;   # in wallet
    persona:hasPhysicalCard :Alice_SSNCard ;               # in the bedroom filing cabinet
    persona:hasPhysicalCard :Alice_DriversLicense_Card ;   # in wallet
    persona:hasPhysicalCard :Alice_PaymentCard .           # in wallet

:Alice_DriversLicense_Card rdf:type persona:PhysicalDriversLicense ;
    BFO_0000171 :Alice_Wallet .                            # located in the wallet

:Alice_PaymentCard rdf:type persona:PhysicalPaymentCard ;
    BFO_0000171 :Alice_Wallet .                            # located in the wallet

:Alice_HealthInsuranceCard rdf:type persona:PhysicalHealthInsuranceCard ;
    BFO_0000171 :Alice_Wallet .                            # located in the wallet

:Alice_SSNCard rdf:type persona:PhysicalSocialSecurityCard ;
    BFO_0000171 :Alice_Bedroom_FilingCabinet .             # located in the filing cabinet

:Alice_Bedroom_FilingCabinet rdf:type cco:ont00000020 ;    # Container, created by the move
    ont00001879 [ rdf:type cco:ont00000003 ;               # designated by a Designative Name
                  ont00001765 "Filing cabinet" ] ;
    BFO_0000171 :Alice_Bedroom .                           # located in the bedroom

:Alice_Bedroom rdf:type BFO_0000029 ;                      # Site, created by the move
    ont00001879 [ rdf:type cco:ont00000003 ;
                  ont00001765 "Bedroom" ] ;
    BFO_0000171 :Alice_Home .                              # located in her home (graph 115)
```

#### Vehicles

Alice has a pod for her car, named [*RAV4*](<example/pod-spaces/Alice Walker (default)/RAV4/RAV4.databook.md>) after the car itself and tagged `podcat:Vehicles`. Since `podcat:Vehicles` is a top-level category beneath `podcat:Person`, a search for `podcat:Things` does not find it; a search for `podcat:Person` finds it together with the [*Things*](<example/pod-spaces/Alice Walker (default)/Things/Things.databook.md>) pod. Tagging it `podcat:Vehicles` gave it the form tool that concept's template declares, whose graph ([graph 63](<example/pod-spaces/Alice Walker (default)/RAV4/RAV4.databook.md#graph-63>)) records the car as a real `v:Vehicle` individual rather than a bare label: its vehicle type, make and model (real Wikidata individuals — Toyota and the Toyota RAV4), model year, VIN, color, body type, fuel type, drive wheel configuration, current odometer reading, and engine specification. Its required `member` entry ([graph 62](<example/pod-spaces/Alice Walker (default)/RAV4/RAV4.databook.md#graph-62>)) is the usual given-name stub. When Alice filled in the form, choosing "Toyota" as the make narrowed the model dropdown to Toyota's own vendored models before she picked "Toyota RAV4" (see app-behavior.md's [Form Fields from SHACL Shapes](app-behavior.md#form-fields-from-shacl-shapes)).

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

Paula has a car too, and Alice keeps track of it in a [*Honda*](<example/pod-spaces/Paula Arnold/Honda/Honda.databook.md>) pod in her space for Paula, tagged `podcat:Vehicles` like her own RAV4. Its form tool ([graph 108](<example/pod-spaces/Paula Arnold/Honda/Honda.databook.md#graph-108>)), the one the `podcat:Vehicles` template declares, records Paula's car, a 2015 Honda Fit; its required `member` entry ([graph 107](<example/pod-spaces/Paula Arnold/Honda/Honda.databook.md#graph-107>)) is the usual given-name stub. The two pods carry the same tag and the same form, and what tells the two cars apart is the pod space each sits in: one in Alice's default space, the other in her space for Paula, so a Vehicles search in either space finds only the one, and her all-spaces Vehicles view shows both (see [Pod Spaces](#pod-spaces) above).

<p align="center"><img src="example/images/vehicles.png" alt="Vehicles pods — RAV4 in Alice's default space, Honda in her space for Paula"></p>

#### Work

##### Working for Acme

Alice is an employee of Acme, so she has created an [*Acme*](<example/pod-spaces/Alice Walker (default)/Acme/Acme.databook.md>) pod to represent her employer. It sits in her default space, whose root is `podcat:Person`, so she tagged it `podcat:Work`: Acme is, in her own life, where she works. Her seven Acme-related pods all carry her user tag #Acme, which is how her Acme view gathers them: this one, her [*Paula Arnold*](<example/pod-spaces/Alice Walker (default)/Paula Arnold/Paula Arnold.databook.md>) pod (see [Family](#family)), her [*Priya Shah*](<example/pod-spaces/Alice Walker (default)/Priya Shah/Priya Shah.databook.md>) pod (see [A Colleague Who Moved On](#a-colleague-who-moved-on)), and four in her space for Acme, whose tags come from the Organization branch (see [Organization Categories](#organization-categories)). The [*Acme*](<example/pod-spaces/Alice Walker (default)/Acme/Acme.databook.md>) pod's form tool, whose topic is `:Acme`, holds the company's own profile as Alice records it, entered with the Organization form — its employee count and website ([graph 94](<example/pod-spaces/Alice Walker (default)/Acme/Acme.databook.md#graph-94>)) — while its required `member` entry ([graph 53](<example/pod-spaces/Alice Walker (default)/Acme/Acme.databook.md#graph-53>)) is her usual given-name stub.

<p align="center"><img src="example/images/work.png" alt="Work pods"></p>

#### Education

None of Alice's pods falls under Education.

#### IDs & Legal

Each of Alice's pods for her birth certificate, driver's license and marriage license keeps a record, the set of claims the document makes, apart from the things that carry it: the paper or plastic original, a verifiable credential when the authority issued one, and Alice's scan or photo of the paper. Which of them is authoritative differs from pod to pod (see [Records, Paper Originals, Scans and Credentials](other-ontologies.md#records-paper-originals-scans-and-credentials) in other-ontologies.md).

Alice was born in Texas, and its vital records department issued her a birth certificate on paper, and on paper only. The [*Birth Certificate*](<example/pod-spaces/Alice Walker (default)/Birth Certificate/Birth Certificate.databook.md>) pod's tool graph ([graph 78](<example/pod-spaces/Alice Walker (default)/Birth Certificate/Birth Certificate.databook.md#graph-78>)) therefore names the paper certificate, `:Alice_BirthCertificate_Paper`, as the record's carrier and its `sources:authoritativeSource`. Alice scanned the paper, and the scan, `birth-certificate.pdf`, is a file of that graph: a `sources:Document` asserted there, and so her claim like every other value in it, which pictures the paper rather than carrying the record. The app read her legal and maiden names off the scan by OCR, and the record points to that `sources:Extraction` with `sources:derivedBy`.

She recently moved to Paradise, California, and the California DMV issued her a driver's license twice over: as a signed verifiable credential, `ca-dmv-license-credential.json`, and as the plastic card in her wallet. In the [*Drivers License*](<example/pod-spaces/Alice Walker (default)/Drivers License/Drivers License.databook.md>) pod's tool graph ([graph 79](<example/pod-spaces/Alice Walker (default)/Drivers License/Drivers License.databook.md#graph-79>)) the credential and the card are both carriers of the record, `:Alice_CA_DriversLicense`, and the credential is its authoritative source, since the DMV's signature on it can be checked. The app parsed the record's values from the credential. Alice also photographed the card's front, `drivers-license-front.png`; the photo pictures `:Alice_DriversLicense_Card`, the same card her [*Things*](<example/pod-spaces/Alice Walker (default)/Things/Things.databook.md>) pod records in her wallet (see [Possessions (Things)](#possessions-things) above), and corroborates the credential without deciding anything. Each pod's required `member` entry ([graph 24](<example/pod-spaces/Alice Walker (default)/Birth Certificate/Birth Certificate.databook.md#graph-24>), [graph 15](<example/pod-spaces/Alice Walker (default)/Drivers License/Drivers License.databook.md#graph-15>)) is just her bare given name.

Alice and Dave married in Austin, Texas, under a license the Travis County Clerk issued under Texas law. Alice keeps the certified copy of the license and certificate in a [*Marriage License*](<example/pod-spaces/Alice Walker (default)/Marriage License/Marriage License.databook.md>) pod and has entered what it says into the pod's tool graph ([graph 115](<example/pod-spaces/Alice Walker (default)/Marriage License/Marriage License.databook.md#graph-115>)), a `marriages:MarriageRecord` whose `pod:formTopic` is the marriage itself, `:Alice_Dave_Marriage`. The record names its two spouses through two `marriages:MarriageParty` nodes, each a `mention:PersonMention` carrying the applicant's name as the license gives it, their name before the marriage, and the other details the license recorded for them. Alice confirmed that the two applicants are herself and Dave, so the parties link to `:Self` and `:Dave`; Alice's name before marriage, Margery Alice Arnold, is the maiden name on her birth certificate. It also records the license number and dates, the ceremony location, officiant and witnesses, and the date the county recorded the marriage, and carries a scan of the certificate, `marriage-certificate.pdf`, as a file of the graph, so the scan is Alice's claim like the rest. As with her birth certificate, the certified paper copy is the record's carrier and its authoritative source, and the scan pictures it. Alice keeps the paper in her vault in the attic of her home in Paradise, and the graph says so: the certified copy is located in (`BFO_0000171`) the vault, the vault in the attic, and the attic in the house; Alice typed the record's values in while reading the scan. The officiant and witnesses are `mention:PersonMention` nodes, each carrying the name exactly as the license gives it. Alice confirmed that the two witnesses are her mother and her friend Bob, so their mentions also link to `:Paula_Arnold` and `:Bob_Johnson`; the officiant, Rev. Thomas Okafor, is not someone she keeps track of, so his mention is his name alone. Like the other two, the pod's required `member` entry ([graph 114](<example/pod-spaces/Alice Walker (default)/Marriage License/Marriage License.databook.md#graph-114>)) is just her bare given name.

Alice has a Social Security number (SSN) issued to her by the Social Security Administration, recorded in the [*SSN*](<example/pod-spaces/Alice Walker (default)/SSN/SSN.databook.md>) pod's tool graph ([graph 80](<example/pod-spaces/Alice Walker (default)/SSN/SSN.databook.md#graph-80>)). Similarly, she has a passport issued to her by the US Department of State, recorded in the [*Passport*](<example/pod-spaces/Alice Walker (default)/Passport/Passport.databook.md>) pod's tool graph ([graph 81](<example/pod-spaces/Alice Walker (default)/Passport/Passport.databook.md#graph-81>)). Each pod's required `member` entry ([graph 23](<example/pod-spaces/Alice Walker (default)/SSN/SSN.databook.md#graph-23>), [graph 19](<example/pod-spaces/Alice Walker (default)/Passport/Passport.databook.md#graph-19>)) is just her bare given name. All five pods' category tags, `podcat:SSNs`, `podcat:Passports`, `podcat:BirthCertificates`, `podcat:DriversLicenses` and `podcat:MarriageLicenses`, are narrower than `podcat:IDsLegal`, so Alice's IDs & Legal view finds them without any of them carrying an IDs & Legal tag of its own.

<p align="center"><img src="example/images/ids-legal.png" alt="IDs & Legal pods"></p>

#### Occasions

##### Thanksgiving Dinner

Alice and Dave are hosting Thanksgiving dinner at their home in Paradise on Thursday, November 25, 2027. In early November Alice created a [*Thanksgiving 2027*](<example/pod-spaces/Alice Walker (default)/Thanksgiving 2027/Thanksgiving 2027.databook.md>) pod and tagged it `podcat:Holidays`. Because she and Dave are hosting together, she made Dave an owner of the pod beside herself, the example's one pod with two owners (see app-behavior.md's [Permissions](app-behavior.md#permissions)). She then shared it with her mother Paula and her friend Fred, so its four members are Alice ([graph 134](<example/pod-spaces/Alice Walker (default)/Thanksgiving 2027/Thanksgiving 2027.databook.md#graph-134>)), Dave ([graph 135](<example/pod-spaces/Alice Walker (default)/Thanksgiving 2027/Thanksgiving 2027.databook.md#graph-135>)), Paula ([graph 136](<example/pod-spaces/Alice Walker (default)/Thanksgiving 2027/Thanksgiving 2027.databook.md#graph-136>)) and Fred ([graph 137](<example/pod-spaces/Alice Walker (default)/Thanksgiving 2027/Thanksgiving 2027.databook.md#graph-137>)), each entry the usual given-name stub claimed by its own member. Sophia and Fred's daughter Pebbles are coming to dinner but are not members: the pod is for the grown-ups who are organizing it. Each joining member saw `podcat:Holidays` as a suggestion. Paula accepted it, as she always does, and put the pod in her own default space. Fred accepted it too. Dave declined it and tagged the pod `#Thanksgiving`.

The `podcat:Holidays` template declares no tool, so the pod started with its note alone and carries no form: nothing in it needs structured data. Alice selected the pod, tapped **Add Tool** and added a **Chat**, the example's one chat (see app-behavior.md's [Adding a Tool](app-behavior.md#adding-a-tool) and [Chat Area](app-behavior.md#chat-area)). The grown-ups used it to sort out the menu. Alice asked who could bring what. Fred volunteered his pumpkin pie for dessert, "same as last year", and Paula offered a cheese plate to start. Dave confirmed that he and Alice would do the turkey, brined overnight, and the stuffing. Alice @-mentioned everyone to say arrive at 2:00 for dinner at 4:00, and when Fred asked where to park, she answered that she had put it in the note. The chat lives only in the app; this repo's scaffolding carries no chat content (see pod-databook.md's [Where chat content goes](pod-databook.md#where-chat-content-goes)).

The note is where the plan settles, and all four edit it (see app-behavior.md's [Note Area](app-behavior.md#note-area)). In this repo's scaffolding it is [`Thanksgiving 2027.md`](<example/pod-spaces/Alice Walker (default)/Thanksgiving 2027/Thanksgiving 2027.md>). It gives the date and times, the six guests, who is bringing what, with rolls still unclaimed, and where to park: the driveway, the uphill side of the street, and the church lot at the corner as overflow. Paula added a line at the bottom about getting leftovers containers back. The pod also carries three attachments, which every member receives and no graph claims: Dave's turkey brine recipe and Alice's cornbread stuffing recipe as PDFs, and Fred's photo of last year's pie.

Its matter is the dinner itself, an event, since the note and chat make that plain (step 2 of README's [Placement Rules](README.md#the-placement-rules)), and Alice and Dave, its hosts, are its principals, so it sits in Alice's default space.

<p align="center"><img src="example/images/thanksgiving.png" alt="The Thanksgiving 2027 pod — four members, Alice, Dave, Paula and Fred, coordinating dinner in its note and chat"></p>

#### Travel

##### Planning a Trip with an Agent

Alice is planning a trip with her spouse Dave, with help from her own Assistant. She has created a pod for this specific trip — [*Kyoto Trip 2027*](<example/pod-spaces/Alice Walker (default)/Kyoto Trip 2027/Kyoto Trip 2027.databook.md>), tagged `podcat:Trips`, which gave it the itinerary form tool that concept's template declares. Dave declined the suggested `podcat:Trips` when he joined and tagged the pod `#Kyoto`; the itinerary tool reached him all the same, since a tool is shared content and a tag is not. Its two members are Alice ([graph 66](<example/pod-spaces/Alice Walker (default)/Kyoto Trip 2027/Kyoto Trip 2027.databook.md#graph-66>)) and Dave ([graph 68](<example/pod-spaces/Alice Walker (default)/Kyoto Trip 2027/Kyoto Trip 2027.databook.md#graph-68>)).

The trip itself is backed by one form tool whose topic is `:Kyoto_Trip_2027`, holding two graphs, one per member, each claimed from a different side: Alice's own draft itinerary ([graph 69](<example/pod-spaces/Alice Walker (default)/Kyoto Trip 2027/Kyoto Trip 2027.databook.md#graph-69>)) and Dave's own contribution ([graph 91](<example/pod-spaces/Alice Walker (default)/Kyoto Trip 2027/Kyoto Trip 2027.databook.md#graph-91>)) — reaching `pod:formGraph`'s cap of one graph per member (see README.md's [Tools](README.md#tools) section). It is one of the example's three tools holding graphs from more than one claimant — one topic, two claims about it; the others are the [*Citibank*](<example/pod-spaces/Alice Walker (default)/Citibank/Citibank.databook.md>) pod's, whose graphs 75 and 76 are claimed by Alice and by Citibank, and the [*Emergency*](<example/pod-spaces/Alice Walker (default)/Emergency/Emergency.databook.md>) pod's, whose graphs 129, 132 and 133 are claimed by Dave, Alice and Sophia.

Alice works out her itinerary with her Assistant in the secret Assistant chat. Since Dave can see her entry, the Assistant works in a draft of it, revising the draft turn by turn where only Alice sees it; when she is happy with it she publishes the draft, and it becomes graph 69, written as her (see assistant.md's [Overview](assistant.md#overview), [How a Turn Is Applied](assistant.md#how-a-turn-is-applied) and [Drafts](assistant.md#drafts)). Alice's Assistant is not a member of the [*Kyoto Trip 2027*](<example/pod-spaces/Alice Walker (default)/Kyoto Trip 2027/Kyoto Trip 2027.databook.md>) pod and appears in none of its graphs: graph 69 is Alice's claim, so no `s:Assistant` individual occurs anywhere in the example.

<p align="center"><img src="example/images/travel.png" alt="Travel pods"></p>

##### Travel Providers

Alongside her trips, Alice keeps a pod per travel provider she books with, each tagged `podcat:TravelProviders`; since both that concept and `podcat:Trips` are narrower than `podcat:Travel`, a search for `podcat:Travel` gathers the providers and the trips together. Her [Hilton](<example/pod-spaces/Alice Walker (default)/Hilton/Hilton.databook.md>) pod is the one worked example: a single form tool whose graph ([graph 84](<example/pod-spaces/Alice Walker (default)/Hilton/Hilton.databook.md#graph-84>)) carries her Hilton Honors account — username, password, service URI, and `sa:loyaltyProgramID`, her membership number. `podcat:TravelProviders` declares a form tool carrying `pod:formShape sashapes:ServiceAccountShape`, so that tool is template-driven: [Lazy Instantiation](app-behavior.md#lazy-instantiation) gives the pod the tool from the start and stamps the graph's `pod:shape` straight from that shape. Its required `member` entry ([graph 99](<example/pod-spaces/Alice Walker (default)/Hilton/Hilton.databook.md#graph-99>)) is the usual given-name stub.

The pod carries no user tag, and needs none: `sa:loyaltyProgramID` in its own tool graph is what makes it findable. Asking for every pod where Alice holds a loyalty program is a search for that property, which returns this pod without anyone having had to label it — see [Finding Pods by Property](app-behavior.md#finding-pods-by-property) in app-behavior.md, and [Tags](README.md#tags) for the cases a property search cannot reach.

#### Interests

##### Soccer Carpool

Sophia and Fred's daughter Pebbles go to the same school and play on the same soccer team, whose match is every Wednesday after school. The Walkers and the Flintstones share the driving: Fred picks both girls up from school and takes them to the field, and after the match Alice or Dave drives them home, dropping Pebbles at Fred's on the way. Alice created a [*Soccer Carpool*](<example/pod-spaces/Sophia Walker/Soccer Carpool/Soccer Carpool.databook.md>) pod for the arrangement, tagged it `podcat:SportsEntertainment` and gave it her user tag "Sophia". She made Fred an owner beside herself, one for each family (see app-behavior.md's [Permissions](app-behavior.md#permissions)), and shared the pod with Dave, Fred, Sophia and Pebbles. Pebbles set up an instance of the app on her own phone to join, as Sophia already had. Its five members are Alice ([graph 138](<example/pod-spaces/Sophia Walker/Soccer Carpool/Soccer Carpool.databook.md#graph-138>)), Dave ([graph 139](<example/pod-spaces/Sophia Walker/Soccer Carpool/Soccer Carpool.databook.md#graph-139>)), Fred ([graph 140](<example/pod-spaces/Sophia Walker/Soccer Carpool/Soccer Carpool.databook.md#graph-140>)), Sophia ([graph 141](<example/pod-spaces/Sophia Walker/Soccer Carpool/Soccer Carpool.databook.md#graph-141>)) and Pebbles ([graph 142](<example/pod-spaces/Sophia Walker/Soccer Carpool/Soccer Carpool.databook.md#graph-142>)), each entry the usual given-name stub claimed by its own member.

The `podcat:SportsEntertainment` template declares no tool, so Alice added two by hand (see app-behavior.md's [Adding a Tool](app-behavior.md#adding-a-tool)): a **Calendar**, holding the match as a weekly entry from 4:00 to 5:00, and a **Map**. On the map she set its sharing window to follow the calendar, opening one hour before each entry and closing one hour after it (`pod:windowCalendar`, with a `pod:windowLead` and `pod:windowLag` of `"PT1H"`), so it shows the members' live positions every Wednesday from 3:00 to 6:00 and no one at any other time. These are the example's one calendar and one map. The calendar's entries live only in the app; this repo's scaffolding carries its `pod.tool` entry alone.

Each of the five turned sharing on by adding a **Location** connector (`pod:Location`) to their own copy of the pod, on their own device (see app-behavior.md's [Location](app-behavior.md#location)): Alice could not do it for Sophia, and Fred could not do it for Pebbles. Only Alice's connector is recorded in the pod here, since a connector is the member's own; the others' are in their own instances. Inside a window, each member's connector writes their latest position into the map graph that member claims on the map, so the map holds five: Alice's ([graph 143](<example/pod-spaces/Sophia Walker/Soccer Carpool/Soccer Carpool.databook.md#graph-143>)), Dave's ([graph 144](<example/pod-spaces/Sophia Walker/Soccer Carpool/Soccer Carpool.databook.md#graph-144>)), Fred's ([graph 145](<example/pod-spaces/Sophia Walker/Soccer Carpool/Soccer Carpool.databook.md#graph-145>)), Sophia's ([graph 146](<example/pod-spaces/Sophia Walker/Soccer Carpool/Soccer Carpool.databook.md#graph-146>)) and Pebbles's ([graph 147](<example/pod-spaces/Sophia Walker/Soccer Carpool/Soccer Carpool.databook.md#graph-147>)). Each holds one `pod:livePosition`, a `pod:Position` giving a GeoSPARQL point, the time of the fix and its accuracy in meters, about its own claimant and no one else (integrity.md's TTL-13). The graphs here are a snapshot taken at 3:42 pm on Wednesday, September 15, 2027, inside that day's window. Fred has parked at the field after collecting both girls from school, and Sophia and Pebbles are on the field warming up. It is the third Wednesday, so Alice is driving them home, but she is still at work in Chico, and Dave, whose week it isn't, is at home in Paradise. At 6:00 each connector deletes its member's position, so none of the five holds a record of where the others went (see app-behavior.md's [Map Area](app-behavior.md#map-area)).

The note, [`Soccer Carpool.md`](<example/pod-spaces/Sophia Walker/Soccer Carpool/Soccer Carpool.md>), holds the plan: the field and the match times, Fred's school pickup at 3:15, which Wednesdays Alice drives and which Dave does, and what to do if something changes.

<p align="center"><img src="example/images/soccer-carpool.png" alt="The Soccer Carpool pod — five members from two families, each with their own map graph holding their live position during a match's sharing window"></p>

Its matter is the carpool, an arrangement, since the note, calendar and map make that plain (step 2 of README's [Placement Rules](README.md#the-placement-rules)). Its principals are the two riders, Sophia and Pebbles, whose lives it is part of. Alice and Dave are stewards running the arrangement for their daughter, so the pod sits in Alice's space for Sophia, as [*Appointment*](<example/pod-spaces/Sophia Walker/Appointment/Appointment.databook.md>) does. Alice keeps no space for Pebbles, so Sophia's is the only candidate. Fred, placing his own copy, puts it in a space of his own for Pebbles or in his default space, which is his business; nothing about Alice's space reached him with the invitation.

#### Companies

Five pods fall under Companies: four tagged `podcat:Companies` itself, and one tagged `podcat:IdVerification`, which sits beneath it.

##### Service Providers

Alice has relationships with two companies, Google and AT&T (her cell phone provider). Both are `podcat:Companies` pods carrying a form tool: each `pod:member` entry is the usual bare contact-info stub, and each tool graph carries that company's service account itself — service name, username, and password, plus a service URI for AT&T — typed `sa:ServiceAccount`. Google's username is her Gmail address; AT&T's is her mobile phone number, since AT&T uses the phone number as the login rather than a separate handle.

Alice has a third such relationship, with Arca: she holds a **subscription to the Arca pod backup service**. The [*Arca*](<example/pod-spaces/Alice Walker (default)/Arca/Arca.databook.md>) pod carries the same `podcat:Companies` tag as [*Google*](<example/pod-spaces/Alice Walker (default)/Google/Google.databook.md>) and [*ATT*](<example/pod-spaces/Alice Walker (default)/ATT/ATT.databook.md>), and from the outside it looks like them — a `podcat:Companies` pod whose form tool's graph carries the account she holds with the provider ([graph 97](<example/pod-spaces/Alice Walker (default)/Arca/Arca.databook.md#graph-97>)), typed `sa:ServiceAccount`. What sets it apart is covered in [Backing Up Pods](#backing-up-pods) below.

<p align="center"><img src="example/images/companies.png" alt="Companies pods"></p>

##### Backing Up Pods

Alice has invited Arca's backup service into the [*Arca*](<example/pod-spaces/Alice Walker (default)/Arca/Arca.databook.md>) pod as a member, so that pod is backed up in full. None of her other pods is: each would be backed up only if she invited the service into it as well (see app-behavior.md's [Inviting Backup Services](app-behavior.md#inviting-backup-services)).

What sets the [*Arca*](<example/pod-spaces/Alice Walker (default)/Arca/Arca.databook.md>) pod apart from [*Google*](<example/pod-spaces/Alice Walker (default)/Google/Google.databook.md>) and [*ATT*](<example/pod-spaces/Alice Walker (default)/ATT/ATT.databook.md>) structurally is its second `pod:member` entry. `:Arca_Backup`, the `s:ArcaBackup` service Arca provides, joins the pod as a real member with its own self-claimed graph ([graph 96](<example/pod-spaces/Alice Walker (default)/Arca/Arca.databook.md#graph-96>)), carrying both `s:actsFor :Self` and `s:providedBy :Arca`. Two distinct members — Alice ([graph 95](<example/pod-spaces/Alice Walker (default)/Arca/Arca.databook.md#graph-95>)) and the backup service — make this a two-member pod, where the [*Google*](<example/pod-spaces/Alice Walker (default)/Google/Google.databook.md>) and [*ATT*](<example/pod-spaces/Alice Walker (default)/ATT/ATT.databook.md>) pods each have only Alice.

`s:ArcaBackup` is an `s:AgentService` (see [Service Ontology](README.md#service-ontology)), and it acts for Alice, who invited it: the copy of the pod it preserves is hers. Unlike the `s:ServiceProvider` in the [*Citibank*](<example/pod-spaces/Alice Walker (default)/Citibank/Citibank.databook.md>) and [*Boston Hub Society*](<example/pod-spaces/Alice Walker (default)/Boston Hub Society/Boston Hub Society.databook.md>) pods, which acts for the bank or the society, no organization claims on Arca Backup's behalf: `:Arca` is named only as its `s:providedBy` value, and the service claims its own member graph directly. Alice alone created and owns this pod.

##### Storing and Presenting Credentials

Alice's app also serves as her credential wallet, through the `pod:Browser` connector and the Elepod extension she has installed in her web browser (see [Browser Extension](app-behavior.md#browser-extension) in app-behavior.md). The credential in this example is a W3C verifiable credential.

**Issuing.** Alice visits privo.com, an age-verification provider, which issues her a credential stating that she is over 18. The extension asks whether to store it in Elepod. None of her pods yet has a member whose `s:siteDomain` is `privo.com`, so the app creates [PRIVO](<example/pod-spaces/Alice Walker (default)/PRIVO/PRIVO.databook.md>). The app's classifier is confident about what kind of company PRIVO is, so it gives the pod the category tag `podcat:IdVerification`, and that concept's template gives Alice's copy of it a `pod:Browser` connector. Because `podcat:IdVerification` is narrower than `podcat:Companies`, the pod appears in her Companies view alongside the other company pods. The pod has two members: Alice ([graph 102](<example/pod-spaces/Alice Walker (default)/PRIVO/PRIVO.databook.md#graph-102>)) and `:PRIVO_Site` ([graph 103](<example/pod-spaces/Alice Walker (default)/PRIVO/PRIVO.databook.md#graph-103>)). PRIVO supports the Pod Interface natively, so it joins the pod itself rather than having Alice's app mint a member on its behalf: `:PRIVO_Site` is an `s:WebsiteService` carrying `s:siteDomain "privo.com"`, and also an `s:ServiceProvider` carrying `s:providedBy :PRIVO`, so its member entry is claimed by PRIVO Inc., the organization behind it. The credential is a file, `privo-age-credential.json`, a `sources:Document` asserted in that member graph and so claimed by PRIVO Inc., kept exactly as PRIVO Inc. issued it. PRIVO bound the credential to Alice's own identifier (`did:example:alice-walker`), so only she can present it. `:PRIVO_Site` is a member of this pod and holds the graph the file is in, so it can read it, but could not present it (see [Browser Extension](app-behavior.md#browser-extension)). (In this repo's development scaffolding it sits in the pod's own `_pod-files` folder, and its proof value is a placeholder.)

**Presenting.** Later, Alice signs up at facenook.com, a social network site, which asks for an age credential from any of a set of age-verification providers it trusts, PRIVO among them. No pod has a member for `facenook.com` either, so the app creates [Facenook](<example/pod-spaces/Alice Walker (default)/Facenook/Facenook.databook.md>). This time the classifier isn't confident what kind of company the site is, so it falls back to the broader category tag `podcat:Companies`. Its members are Alice ([graph 104](<example/pod-spaces/Alice Walker (default)/Facenook/Facenook.databook.md#graph-104>)) and `:Facenook_Site` ([graph 105](<example/pod-spaces/Alice Walker (default)/Facenook/Facenook.databook.md#graph-105>)). Unlike PRIVO, facenook.com takes no part in the pod, so Alice's app mints its member itself and Alice claims that entry. The new pod holds no suitable credential, so the app searches every pod for one from a trusted issuer, finds PRIVO's, copies it bit for bit into the [*Facenook*](<example/pod-spaces/Alice Walker (default)/Facenook/Facenook.databook.md>) pod as the same file, asserted in Alice's own tool graph and so claimed by her, and hands it through the extension to facenook.com.

The Facenook pod carries one tool and, in Alice's copy, one connector. The tool is the form tool the Companies template declares, holding Alice's Facenook account ([graph 106](<example/pod-spaces/Alice Walker (default)/Facenook/Facenook.databook.md#graph-106>)), typed `sa:ServiceAccount` like the [*Google*](<example/pod-spaces/Alice Walker (default)/Google/Google.databook.md>), [*ATT*](<example/pod-spaces/Alice Walker (default)/ATT/ATT.databook.md>), and [*Arca*](<example/pod-spaces/Alice Walker (default)/Arca/Arca.databook.md>) accounts. The connector is a `pod:Browser`, which the Companies template does not declare: the app added it to Alice's copy during the presenting flow. The [*PRIVO*](<example/pod-spaces/Alice Walker (default)/PRIVO/PRIVO.databook.md>) pod, by contrast, carries no tool but its note, and in Alice's copy only the `pod:Browser` connector its template declares. Being connectors, neither would reach anyone Alice shared these pods with: the link is to the browser on her own device.

### Pet Categories

Two of Alice's pods carry a tag from the Pet branch, both in her pod space for Ginger, rooted at `podcat:Pet`. They are the other two of her three pods about Ginger; the first, the [*Ginger*](<example/pod-spaces/Alice Walker (default)/Ginger/Ginger.databook.md>) pod itself, is under [Family](#family) in her default space. All three carry her user tag #Ginger, and her all-spaces Ginger view gathers them:

<p align="center"><img src="example/images/pets.png" alt="Pets pods"></p>

#### Pet Health

The first of the two is a [*Medical*](<example/pod-spaces/Ginger/Medical/Medical.databook.md>) pod (`podcat:PetMedications`, under `podcat:PetMedical` and `podcat:PetHealth` in the Pet branch) that Alice created and shared with Paula, who also helps look after Ginger. Its form tool, whose topic is Ginger, holds a record of his medications — a completed course of amoxicillin/clavulanate (brand name Clavamox, from Zoetis) and an ongoing daily glucosamine/chondroitin joint supplement ([tool graph 32](<example/pod-spaces/Ginger/Medical/Medical.databook.md#graph-32>)). It is a `med:MedicationList` whose `med:forPatient` is Ginger: pets and people share the same medical model, so Sophia's medications in the [*Appointment*](<example/pod-spaces/Sophia Walker/Appointment/Appointment.databook.md>) pod are recorded the same way. The pod contains Alice's claims as a pod `member` in [graph 33](<example/pod-spaces/Ginger/Medical/Medical.databook.md#graph-33>) and Paula's claims as a pod `member` in [graph 57](<example/pod-spaces/Ginger/Medical/Medical.databook.md#graph-57>).

When Alice shares [*Medical*](<example/pod-spaces/Ginger/Medical/Medical.databook.md>) with Paula, the invitation carries Alice's category tag `podcat:PetMedications` as a suggestion, which Paula may adopt or decline while joining, once she has chosen a Pet-rooted space of her own for the pod; nothing about Alice's space is sent, and Alice's "Ginger" user tag is never sent either. Paula creates a space of her own for Ginger, rooted at `podcat:Pet`, and chooses it, so her app offers `podcat:PetMedications`; had she chosen her default space, rooted at `podcat:Person`, the suggestion would not have been offered. Paula tags only by category: she accepts `podcat:PetMedications`, and later `podcat:PetCareAndFeeding` on [*Untitled-1*](<example/pod-spaces/Ginger/Untitled-1/Untitled-1.databook.md>), and adds no user tag to either. Because `podcat:PetMedications` is narrower than `podcat:PetHealth`, a search for Pet Health in her space for Ginger then finds the pod. See app-behavior.md's [Joining a Pod](app-behavior.md#joining-a-pod) for the rule.

#### Care & Feeding

The second is a pod tagged `podcat:PetCareAndFeeding` (directly under `podcat:Pet`), which Alice also created and shared with Paula. She never gave it a name, so the app named it [*Untitled-1*](<example/pod-spaces/Ginger/Untitled-1/Untitled-1.databook.md>) (see app-behavior.md's [Naming, Renaming, and Sharing](app-behavior.md#naming-renaming-and-sharing)); its tags and its space say what it is. Its form tool, whose topic is again Ginger, holds Alice's day-to-day care instructions for him: his feeding schedule, his food, and where he sleeps ([tool graph 60](<example/pod-spaces/Ginger/Untitled-1/Untitled-1.databook.md#graph-60>)). The pod contains Alice's claims as a pod `member` in [graph 58](<example/pod-spaces/Ginger/Untitled-1/Untitled-1.databook.md#graph-58>) and Paula's claims as a pod `member` in [graph 59](<example/pod-spaces/Ginger/Untitled-1/Untitled-1.databook.md#graph-59>).

#### Care Providers

None of Alice's pods falls under Care Providers.

#### Records

None of Alice's pods falls under Records.

#### Pet Things

None of Alice's pods falls under Pet Things.

#### Pet Travel

None of Alice's pods falls under Pet Travel.

### Organization Categories

Six of Alice's pods carry a tag from the Organization branch: four in her space for Acme, her employer, and two in her space for ScooterZone, one of Acme's customers. Each space is rooted at `podcat:Organization`, the only kind of space where an Organization-branch tag can be used, and a tag reads as the space subject's own: in the Acme space `podcat:Employees` means Acme's employees, and in the ScooterZone space ScooterZone's. Three of the six are people Alice knows through Acme, and none of them has a pod in her default space.

#### Customers

ScooterZone, Inc. has a pod in the Acme space, [*ScooterZone*](<example/pod-spaces/Acme/ScooterZone/ScooterZone.databook.md>), tagged `podcat:Customers`, since it is one of Acme's customers; it holds ScooterZone's own organization profile ([graph 126](<example/pod-spaces/Acme/ScooterZone/ScooterZone.databook.md#graph-126>)), self-entered by Alice. That pod is ScooterZone's one pod in the Acme space; every other pod about Acme's dealings with ScooterZone goes in a pod space for ScooterZone, rooted at `podcat:Organization` with `:ScooterZone` as its subject. Its required `member` entry is Alice's given-name stub ([graph 125](<example/pod-spaces/Acme/ScooterZone/ScooterZone.databook.md#graph-125>)). Since the [*ScooterZone*](<example/pod-spaces/Acme/ScooterZone/ScooterZone.databook.md>) pod's form topic is the ScooterZone space's subject, the app shows an "Open space: ScooterZone" link beside it, and the ScooterZone space's header links back to it (see app-behavior.md's [Space Links](app-behavior.md#space-links)).

#### Sales & Marketing

[Lena Ortiz](<example/pod-spaces/Acme/Lena Ortiz/Lena Ortiz.databook.md>) is a lead Acme met at a trade show, where Alice talked with her at Acme's booth. Her pod is tagged `podcat:Contacts`, under Sales & Marketing. She works for Northwind Labs, a firm Acme keeps no pod for, so she has a pod of her own rather than being named in her firm's. Having met her, Alice records the connection in her member entry ([graph 121](<example/pod-spaces/Acme/Lena Ortiz/Lena Ortiz.databook.md#graph-121>)), and the pod remains Lena's one pod; her Contact Info is in its form tool ([graph 122](<example/pod-spaces/Acme/Lena Ortiz/Lena Ortiz.databook.md#graph-122>)).

#### Products & Services

None of Alice's pods falls under Products & Services.

#### Partners

None of Alice's pods falls under Partners.

#### Employees

Three pods fall under Employees: Alice's own and Raj Patel's in her Acme space, and Sam Rivera's in her ScooterZone space.

In her Acme space Alice keeps her own [*Alice Walker*](<example/pod-spaces/Acme/Alice Walker/Alice Walker.databook.md>) pod, tagged `podcat:Employees` (shown in light blue), holding her Contact Info claims ([graph 10](<example/pod-spaces/Acme/Alice Walker/Alice Walker.databook.md#graph-10>)) — job title at Acme, work telephone number, work email, etc. — her record of herself as one of Acme's employees.

[Raj Patel](<example/pod-spaces/Acme/Raj Patel/Raj Patel.databook.md>), a coworker, has a pod tagged `podcat:Employees`. Alice works with him and has met him, but only at Acme, so his pod is in the Acme space and he needs no Colleagues pod: Colleagues holds only the people whose working relationship with Alice spans more than one organizational setting. Her member entry records her working relationship with him as a social network link ([graph 119](<example/pod-spaces/Acme/Raj Patel/Raj Patel.databook.md#graph-119>)), and a form tool she added by hand holds his Contact Info: name, work email, department and job title ([graph 120](<example/pod-spaces/Acme/Raj Patel/Raj Patel.databook.md#graph-120>)). His pod and Alice's own are drawn in the Acme space panel of her Acme view, each with its `#Employees` tag:

<p align="center"><img src="example/images/work.png" alt="Work pods — Alice Walker and Raj Patel tagged Employees in Alice's Acme space"></p>

Sam Rivera works for ScooterZone, Inc., one of Acme's customers, and Alice works with Sam on Acme's business. Alice has met Sam and had an exchange with them, so Sam has a pod of their own, [*Sam Rivera*](<example/pod-spaces/ScooterZone/Sam Rivera/Sam Rivera.databook.md>), and it sits in her ScooterZone space, tagged `podcat:Employees`: it reads as ScooterZone's employees, whereas in the Acme space the same tag would make Sam one of Acme's. Her member entry records the connection ([graph 123](<example/pod-spaces/ScooterZone/Sam Rivera/Sam Rivera.databook.md#graph-123>)), and the form tool holds Sam's Contact Info, ScooterZone as employer among it ([graph 124](<example/pod-spaces/ScooterZone/Sam Rivera/Sam Rivera.databook.md#graph-124>)).

#### Consultants

None of Alice's pods falls under Consultants.

#### Advisors

None of Alice's pods falls under Advisors.

#### Board of Directors

None of Alice's pods falls under Board of Directors.

#### KB

None of Alice's pods falls under KB.

#### Projects (org)

Alice's ScooterZone space holds [*RocketScooter*](<example/pod-spaces/ScooterZone/RocketScooter/RocketScooter.databook.md>), Acme's RocketScooter project for ScooterZone, which Alice works on with Sam. It is tagged `podcat:Projects(org)` and reads as one of ScooterZone's projects: the project is Acme's work, but it is part of ScooterZone's account, so it goes in ScooterZone's space and not in Acme's. It is a one-member pod whose member entry holds Alice's given name and her link to Sam as a member of the project team ([graph 127](<example/pod-spaces/ScooterZone/RocketScooter/RocketScooter.databook.md#graph-127>)), and it carries nothing beyond that member entry. Alice tags both pods in her ScooterZone space with the user tag "ScooterZone", and neither with "Acme", so her ScooterZone view gathers the two of them and her Acme view shows the [*ScooterZone*](<example/pod-spaces/Acme/ScooterZone/ScooterZone.databook.md>) pod alone, with its space link.

Her ScooterZone view, widened to every space, shows the two pods in her ScooterZone space, RocketScooter first since its tag sits directly under `podcat:Organization`:

<p align="center"><img src="example/images/scooterzone.png" alt="ScooterZone pods — RocketScooter and Sam Rivera in Alice's ScooterZone space"></p>

#### Programs

None of Alice's pods falls under Programs.

#### Meetings

None of Alice's pods falls under Meetings.

#### Events

None of Alice's pods falls under Events.

#### Suppliers

None of Alice's pods falls under Suppliers.

#### Legal (org)

None of Alice's pods falls under Legal (org).

#### Government (org)

None of Alice's pods falls under Government (org).

#### Finances

None of Alice's pods falls under Finances.

## Pods Mentioned

A summary of all forty-four pods under `example/pod-spaces/`, in the order [Alice's Pods and Spaces](#alices-pods-and-spaces) takes them: by branch, then by the top-level category each pod's category tag falls beneath. User tags and pod spaces are Alice's own and secret to her; a pod with no space noted sits in her default space.

| Branch | Top-Level Category | Name | Pod DataBook | Subject(s) | Category Tag | Space | User Tags | Graphs |
|---|---|---|---|---|---|---|---|---|
| Person | Family | Sophia Walker | [Sophia Walker.databook.md](<example/pod-spaces/Alice Walker (default)/Sophia Walker/Sophia Walker.databook.md>) {12} | Sophia Walker | `podcat:ImmediateFamily` | — | "Sophia" | 5, 7, 21, 148, 149, 150 |
| Person | Family | Paula Arnold | [Paula Arnold.databook.md](<example/pod-spaces/Alice Walker (default)/Paula Arnold/Paula Arnold.databook.md>) {19} | Paula Arnold | `podcat:ImmediateFamily` | — | "Acme" | 6, 20 |
| Person | Family | Ginger | [Ginger.databook.md](<example/pod-spaces/Alice Walker (default)/Ginger/Ginger.databook.md>) {41} | Ginger | `podcat:Pets` | — | "Ginger" | 36, 37 |
| Person | Friends & Community | Bob Johnson | [Bob Johnson.databook.md](<example/pod-spaces/Alice Walker (default)/Bob Johnson/Bob Johnson.databook.md>) {16} | Self, Bob Johnson | `podcat:FriendsOthers` | — | — | 2, 4, 8, 12 |
| Person | Friends & Community | Fred Flintstone | [Fred Flintstone.databook.md](<example/pod-spaces/Alice Walker (default)/Fred Flintstone/Fred Flintstone.databook.md>) {17} | Self, Fred Flintstone | `podcat:FriendsOthers` | — | — | 29, 31 |
| Person | Friends & Community | Pebbles Flintstone | [Pebbles Flintstone.databook.md](<example/pod-spaces/Alice Walker (default)/Pebbles Flintstone/Pebbles Flintstone.databook.md>) {59} | Pebbles Flintstone | `podcat:FriendsOthers` | — | — | 116, 117 |
| Person | Friends & Community | Priya Shah | [Priya Shah.databook.md](<example/pod-spaces/Alice Walker (default)/Priya Shah/Priya Shah.databook.md>) {68} | Priya Shah | `podcat:Colleagues` | — | "Acme" | 151, 152 |
| Person | Friends & Community | Boston Hub Society | [Boston Hub Society.databook.md](<example/pod-spaces/Alice Walker (default)/Boston Hub Society/Boston Hub Society.databook.md>) {1} | BHS | `bhscat:BostonHubSociety` | — | — | 1, 3, 14, 92 |
| Person | Friends & Community | Chestnut Hill Village Association | [Chestnut Hill Village Association.databook.md](<example/pod-spaces/Alice Walker (default)/Chestnut Hill Village Association/Chestnut Hill Village Association.databook.md>) {27} | CHVA | `podcat:Groups` | — | — | 9, 45, 100, 101 |
| Person | Health | Sophia's Health | [Sophia's Health.databook.md](<example/pod-spaces/Sophia Walker/Sophia's Health/Sophia's Health.databook.md>) {13} | Sophia Walker | `podcat:Health` | Sophia Walker | "Sophia" | 17, 35 |
| Person | Health | Jane Starostina | [Jane Starostina.databook.md](<example/pod-spaces/Sophia Walker/Jane Starostina/Jane Starostina.databook.md>) {14} | Jane Starostina | `podcat:PrimaryCarePhysicians` | Sophia Walker | "Sophia" | 25, 34 |
| Person | Health | Appointment | [Appointment.databook.md](<example/pod-spaces/Sophia Walker/Appointment/Appointment.databook.md>) {15} | Sophia Walker | `podcat:MedicalAppointments` | Sophia Walker | "Sophia" | 26, 28, 30 |
| Person | Health | Marcus Bell | [Marcus Bell.databook.md](<example/pod-spaces/Alice Walker (default)/Marcus Bell/Marcus Bell.databook.md>) {56} | Marcus Bell | `podcat:PrimaryCarePhysicians` | — | — | 109, 110 |
| Person | Health | Ruth Alvarez | [Ruth Alvarez.databook.md](<example/pod-spaces/Paula Arnold/Ruth Alvarez/Ruth Alvarez.databook.md>) {57} | Ruth Alvarez | `podcat:PrimaryCarePhysicians` | Paula Arnold | — | 111, 112 |
| Person | Emergency | Emergency | [Emergency.databook.md](<example/pod-spaces/Alice Walker (default)/Emergency/Emergency.databook.md>) {65} | The Walker household's emergency plan | `podcat:Emergency` | — | — | 128, 129, 130, 131, 132, 133 |
| Person | Money | Citibank | [Citibank.databook.md](<example/pod-spaces/Alice Walker (default)/Citibank/Citibank.databook.md>) {4} | Self | `podcat:BankingPayments` | — | — | 27, 75, 76, 77 |
| Person | Home & Belongings | Boston | [Boston.databook.md](<example/pod-spaces/Alice Walker (default)/Boston/Boston.databook.md>) {7} | Self | `podcat:Homes`, `podcat:Former` | — | — | 13, 82 |
| Person | Home & Belongings | Paradise | [Paradise.databook.md](<example/pod-spaces/Alice Walker (default)/Paradise/Paradise.databook.md>) {8} | Self, Alice's PG&E Account | `podcat:Homes` | — | — | 18, 83, 113 |
| Person | Home & Belongings | Things | [Things.databook.md](<example/pod-spaces/Alice Walker (default)/Things/Things.databook.md>) {11} | Self | `podcat:Things` | — | — | 22, 118 |
| Person | Vehicles | RAV4 | [RAV4.databook.md](<example/pod-spaces/Alice Walker (default)/RAV4/RAV4.databook.md>) {44} | Alice's RAV4 | `podcat:Vehicles` | — | — | 62, 63 |
| Person | Vehicles | Honda | [Honda.databook.md](<example/pod-spaces/Paula Arnold/Honda/Honda.databook.md>) {55} | Paula's Honda | `podcat:Vehicles` | Paula Arnold | — | 107, 108 |
| Person | Work | Acme | [Acme.databook.md](<example/pod-spaces/Alice Walker (default)/Acme/Acme.databook.md>) {35} | Acme | `podcat:Work` | — | "Acme" | 53, 94 |
| Person | IDs & Legal | Birth Certificate | [Birth Certificate.databook.md](<example/pod-spaces/Alice Walker (default)/Birth Certificate/Birth Certificate.databook.md>) {10} | Self | `podcat:BirthCertificates` | — | — | 24, 78 |
| Person | IDs & Legal | Drivers License | [Drivers License.databook.md](<example/pod-spaces/Alice Walker (default)/Drivers License/Drivers License.databook.md>) {9} | Self | `podcat:DriversLicenses` | — | — | 15, 79 |
| Person | IDs & Legal | Marriage License | [Marriage License.databook.md](<example/pod-spaces/Alice Walker (default)/Marriage License/Marriage License.databook.md>) {58} | Alice and Dave's marriage | `podcat:MarriageLicenses` | — | — | 114, 115 |
| Person | IDs & Legal | Passport | [Passport.databook.md](<example/pod-spaces/Alice Walker (default)/Passport/Passport.databook.md>) {5} | Self | `podcat:Passports` | — | — | 19, 81 |
| Person | IDs & Legal | SSN | [SSN.databook.md](<example/pod-spaces/Alice Walker (default)/SSN/SSN.databook.md>) {6} | Self | `podcat:SSNs` | — | — | 23, 80 |
| Person | Occasions | Thanksgiving 2027 | [Thanksgiving 2027.databook.md](<example/pod-spaces/Alice Walker (default)/Thanksgiving 2027/Thanksgiving 2027.databook.md>) {66} | Self, Dave, Paula Arnold, Fred Flintstone | `podcat:Holidays` | — | — | 134, 135, 136, 137 |
| Person | Travel | Kyoto Trip 2027 | [Kyoto Trip 2027.databook.md](<example/pod-spaces/Alice Walker (default)/Kyoto Trip 2027/Kyoto Trip 2027.databook.md>) {47} | Kyoto Trip 2027 | `podcat:Trips` | — | — | 66, 68, 69, 91 |
| Person | Travel | Hilton | [Hilton.databook.md](<example/pod-spaces/Alice Walker (default)/Hilton/Hilton.databook.md>) {52} | Alice's Hilton Honors Account | `podcat:TravelProviders` | — | — | 84, 99 |
| Person | Interests | Soccer Carpool | [Soccer Carpool.databook.md](<example/pod-spaces/Sophia Walker/Soccer Carpool/Soccer Carpool.databook.md>) {67} | Self, Dave, Fred Flintstone, Sophia Walker, Pebbles Flintstone | `podcat:SportsEntertainment` | Sophia Walker | "Sophia" | 138, 139, 140, 141, 142, 143, 144, 145, 146, 147 |
| Person | Companies | Google | [Google.databook.md](<example/pod-spaces/Alice Walker (default)/Google/Google.databook.md>) {3} | Alice's Google Account | `podcat:Companies` | — | — | 16, 73 |
| Person | Companies | ATT | [ATT.databook.md](<example/pod-spaces/Alice Walker (default)/ATT/ATT.databook.md>) {2} | Alice's AT&T Account | `podcat:Companies` | — | — | 11, 74 |
| Person | Companies | Arca | [Arca.databook.md](<example/pod-spaces/Alice Walker (default)/Arca/Arca.databook.md>) {50} | Alice's Arca Account | `podcat:Companies` | — | — | 95, 96, 97 |
| Person | Companies | PRIVO | [PRIVO.databook.md](<example/pod-spaces/Alice Walker (default)/PRIVO/PRIVO.databook.md>) {53} | Self, PRIVO's site | `podcat:IdVerification` | — | — | 102, 103 |
| Person | Companies | Facenook | [Facenook.databook.md](<example/pod-spaces/Alice Walker (default)/Facenook/Facenook.databook.md>) {54} | Alice's Facenook Account | `podcat:Companies` | — | — | 104, 105, 106 |
| Pet | Pet Health | Medical | [Medical.databook.md](<example/pod-spaces/Ginger/Medical/Medical.databook.md>) {40} | Ginger | `podcat:PetMedications` | Ginger | "Ginger" | 32, 33, 57 |
| Pet | Care & Feeding | Untitled-1 | [Untitled-1.databook.md](<example/pod-spaces/Ginger/Untitled-1/Untitled-1.databook.md>) {42} | Ginger | `podcat:PetCareAndFeeding` | Ginger | "Ginger" | 58, 59, 60 |
| Organization | Customers | ScooterZone | [ScooterZone.databook.md](<example/pod-spaces/Acme/ScooterZone/ScooterZone.databook.md>) {63} | ScooterZone | `podcat:Customers` | Acme | "Acme" | 125, 126 |
| Organization | Sales & Marketing | Lena Ortiz | [Lena Ortiz.databook.md](<example/pod-spaces/Acme/Lena Ortiz/Lena Ortiz.databook.md>) {61} | Lena Ortiz | `podcat:Contacts` | Acme | "Acme" | 121, 122 |
| Organization | Employees | Alice Walker | [Alice Walker.databook.md](<example/pod-spaces/Acme/Alice Walker/Alice Walker.databook.md>) {18} | Self | `podcat:Employees` | Acme | "Acme" | 10 |
| Organization | Employees | Raj Patel | [Raj Patel.databook.md](<example/pod-spaces/Acme/Raj Patel/Raj Patel.databook.md>) {60} | Raj Patel | `podcat:Employees` | Acme | "Acme" | 119, 120 |
| Organization | Employees | Sam Rivera | [Sam Rivera.databook.md](<example/pod-spaces/ScooterZone/Sam Rivera/Sam Rivera.databook.md>) {62} | Sam Rivera | `podcat:Employees` | ScooterZone | "ScooterZone" | 123, 124 |
| Organization | Projects (org) | RocketScooter | [RocketScooter.databook.md](<example/pod-spaces/ScooterZone/RocketScooter/RocketScooter.databook.md>) {64} | Self | `podcat:Projects(org)` | ScooterZone | "ScooterZone" | 127 |

## Graphs

Every graph in Alice's pods, grouped as [Pods Mentioned](#pods-mentioned) groups the pods: by branch, then by the top-level category of the owning pod's category tag, pod by pod in the same order, and by graph number within a pod. The Pod DataBook link jumps straight to each graph's own `### Graph NN` section inside its owning pod-databook file under `example/pod-spaces/`; see [pod-databook.md](pod-databook.md#body-structure) for that body structure. Claimant is the graph's `pod:claimant`. About is the party its `member` entry is about (`pod:subject`) or, for a graph a form tool holds, the tool's `pod:formTopic`. The Category Tag column gives Alice's own category tag on the owning pod; a pod's tags are per-member, so another member of a shared pod may tag it differently.

### Person-Branch Pods

| Top-Level Category | # | Pod DataBook | Category Tag | Claimant | About | Key data | Diagram |
|---|---|---|---|---|---|---|---|
| Family | 5 | [Sophia Walker.databook.md](<example/pod-spaces/Alice Walker (default)/Sophia Walker/Sophia Walker.databook.md#graph-05>) {12} | `podcat:ImmediateFamily` | `:Dave` | `:Dave` | Dave's own self-claimed family persona — the pod's second `member` entry, alongside Alice's own (graph 21); his employer (Self-Employed) conflicts with Alice's claim in graph 149 | [view](example/graphs/images/graph-05.png) |
| Family | 7 | [Sophia Walker.databook.md](<example/pod-spaces/Alice Walker (default)/Sophia Walker/Sophia Walker.databook.md#graph-07>) {12} | `podcat:ImmediateFamily` | `:Self` | `:Sophia_Walker` | Sophia as Alice's daughter (Alice-claimed) — the pod's manually-added tool graph, using the Contact Info template | [view](example/graphs/images/graph-07.png) |
| Family | 21 | [Sophia Walker.databook.md](<example/pod-spaces/Alice Walker (default)/Sophia Walker/Sophia Walker.databook.md#graph-21>) {12} | `podcat:ImmediateFamily` | `:Self` | `:Self` | Alice as a family member; family social network with Sophia and Dave; her job title (Software Engineer) conflicts with Dave's claim in graph 150 | [view](example/graphs/images/graph-21.png) |
| Family | 148 | [Sophia Walker.databook.md](<example/pod-spaces/Alice Walker (default)/Sophia Walker/Sophia Walker.databook.md#graph-148>) {12} | `podcat:ImmediateFamily` | `:Dave` | `:Sophia_Walker` | Sophia as Dave's daughter (Dave-claimed) — the form tool's second graph, beside Alice's (graph 7); nickname "Soph", a soccer note, and a birth date (2014-05-21) that conflicts with Alice's (2014-05-12) | [view](example/graphs/images/graph-148.png) |
| Family | 149 | [Sophia Walker.databook.md](<example/pod-spaces/Alice Walker (default)/Sophia Walker/Sophia Walker.databook.md#graph-149>) {12} | `podcat:ImmediateFamily` | `:Self` | `:Dave` | Alice's entry in Dave's member form — his given name, a note of his clothing sizes, and an employer (Butte County Office of Education) that conflicts with his own (graph 5, Self-Employed) | [view](example/graphs/images/graph-149.png) |
| Family | 150 | [Sophia Walker.databook.md](<example/pod-spaces/Alice Walker (default)/Sophia Walker/Sophia Walker.databook.md#graph-150>) {12} | `podcat:ImmediateFamily` | `:Dave` | `:Self` | Dave's entry in Alice's member form — her given name, a note of her ring size, and a job title (Senior Software Engineer) that conflicts with her own (graph 21, Software Engineer) | [view](example/graphs/images/graph-150.png) |
| Family | 6 | [Paula Arnold.databook.md](<example/pod-spaces/Alice Walker (default)/Paula Arnold/Paula Arnold.databook.md#graph-06>) {19} | `podcat:ImmediateFamily` | `:Self` | `:Paula_Arnold` | Paula as Alice's Acme colleague and her mother (Alice-claimed) — the pod's manually-added tool graph, using the Contact Info template; her phone number a value copied from her own claim in graph 57 (`prov:wasDerivedFrom`); Alice keeps a separate pod space for Paula | [view](example/graphs/images/graph-06.png) |
| Family | 20 | [Paula Arnold.databook.md](<example/pod-spaces/Alice Walker (default)/Paula Arnold/Paula Arnold.databook.md#graph-20>) {19} | `podcat:ImmediateFamily` | `:Self` | `:Self` | Acme employee graph; company email; works with Paula | [view](example/graphs/images/graph-20.png) |
| Family | 36 | [Ginger.databook.md](<example/pod-spaces/Alice Walker (default)/Ginger/Ginger.databook.md#graph-36>) {41} | `podcat:Pets` | `:Self` | `:Self` | The Ginger pod's required member entry — carries her given name (required by `ContactInfoShape`, the template's `pod:memberShape`), plus an optional organization name and email | [view](example/graphs/images/graph-36.png) |
| Family | 37 | [Ginger.databook.md](<example/pod-spaces/Alice Walker (default)/Ginger/Ginger.databook.md#graph-37>) {41} | `podcat:Pets` | `:Self` | `:Ginger` | Alice's basic claim identifying Ginger — name, species (Felis catus, NCBITaxon), breed (Mixed Breed (Cat), VBO), birth date, and current body weight — backs the Ginger pod's derived subject `:Ginger` with a real graph, typed `pets:Pet` | [view](example/graphs/images/graph-37.png) |
| Friends & Community | 2 | [Bob Johnson.databook.md](<example/pod-spaces/Alice Walker (default)/Bob Johnson/Bob Johnson.databook.md#graph-02>) {16} | `podcat:FriendsOthers` | `:Bob_Johnson` | `:Bob_Johnson` | Bob's self-claimed Bob persona | [view](example/graphs/images/graph-02.png) |
| Friends & Community | 4 | [Bob Johnson.databook.md](<example/pod-spaces/Alice Walker (default)/Bob Johnson/Bob Johnson.databook.md#graph-04>) {16} | `podcat:FriendsOthers` | `:Self` | `:Bob_Johnson` | Alice's notes about Bob; favorite drink: oat milk cappuccino; known since 2019 | [view](example/graphs/images/graph-04.png) |
| Friends & Community | 8 | [Bob Johnson.databook.md](<example/pod-spaces/Alice Walker (default)/Bob Johnson/Bob Johnson.databook.md#graph-08>) {16} | `podcat:FriendsOthers` | `:Bob_Johnson` | `:Self` | Alice as seen by Bob | [view](example/graphs/images/graph-08.png) |
| Friends & Community | 12 | [Bob Johnson.databook.md](<example/pod-spaces/Alice Walker (default)/Bob Johnson/Bob Johnson.databook.md#graph-12>) {16} | `podcat:FriendsOthers` | `:Self` | `:Self` | Alice's 1:1 graph with Bob; social network with Bob as member | [view](example/graphs/images/graph-12.png) |
| Friends & Community | 29 | [Fred Flintstone.databook.md](<example/pod-spaces/Alice Walker (default)/Fred Flintstone/Fred Flintstone.databook.md#graph-29>) {17} | `podcat:FriendsOthers` | `:Self` | `:Self` | Alice's 1:1 graph with Fred; social network with Fred as member; the files `file 1.md` and `file 2.md` | [view](example/graphs/images/graph-29.png) |
| Friends & Community | 31 | [Fred Flintstone.databook.md](<example/pod-spaces/Alice Walker (default)/Fred Flintstone/Fred Flintstone.databook.md#graph-31>) {17} | `podcat:FriendsOthers` | `:Fred_Flintstone` | `:Fred_Flintstone` | Fred's self-claimed Fred persona | [view](example/graphs/images/graph-31.png) |
| Friends & Community | 116 | [Pebbles Flintstone.databook.md](<example/pod-spaces/Alice Walker (default)/Pebbles Flintstone/Pebbles Flintstone.databook.md#graph-116>) {59} | `podcat:FriendsOthers` | `:Self` | `:Self` | The Pebbles Flintstone pod's required `member` entry — carries her given name (required by `ContactInfoShape`, the template's `pod:memberShape`) and her social network with Pebbles as member | [view](example/graphs/images/graph-116.png) |
| Friends & Community | 117 | [Pebbles Flintstone.databook.md](<example/pod-spaces/Alice Walker (default)/Pebbles Flintstone/Pebbles Flintstone.databook.md#graph-117>) {59} | `podcat:FriendsOthers` | `:Self` | `:Pebbles_Flintstone` | Alice's record of Pebbles Flintstone, her friend Fred's daughter — given and family name, and Fred as her relative, a `p:RelativeMention` (*is daughter of*) confirmed as `:Fred_Flintstone`, with the CCO link `cco:ont00001858` the app wrote from it; the pod's form-tool graph, added by hand, `formTopic: ":Pebbles_Flintstone"` | [view](example/graphs/images/graph-117.png) |
| Friends & Community | 151 | [Priya Shah.databook.md](<example/pod-spaces/Alice Walker (default)/Priya Shah/Priya Shah.databook.md#graph-151>) {68} | `podcat:Colleagues` | `:Self` | `:Self` | The Priya Shah pod's required `member` entry — Alice's given name and her social network with Priya, a colleague since their working relationship outlasted the ScooterZone dealing that introduced them | [view](example/graphs/images/graph-151.png) |
| Friends & Community | 152 | [Priya Shah.databook.md](<example/pod-spaces/Alice Walker (default)/Priya Shah/Priya Shah.databook.md#graph-152>) {68} | `podcat:Colleagues` | `:Self` | `:Priya_Shah` | Alice's record of Priya Shah — given and family name, work email, employer (Northwind Labs, which she moved to from ScooterZone) and job title; the pod's hand-added form-tool graph | [view](example/graphs/images/graph-152.png) |
| Friends & Community | 1 | [Boston Hub Society.databook.md](<example/pod-spaces/Alice Walker (default)/Boston Hub Society/Boston Hub Society.databook.md#graph-01>) {1} | `bhscat:BostonHubSociety` | `:BHS` | `:BHS_Service` | BHS's member identity in this pod — `:BHS_Service`, the `s:ServiceProvider` that joins as the member, plus the society's own name and self-description on `:BHS`; claimed by BHS, the organization | [view](example/graphs/images/graph-01.png) |
| Friends & Community | 3 | [Boston Hub Society.databook.md](<example/pod-spaces/Alice Walker (default)/Boston Hub Society/Boston Hub Society.databook.md#graph-03>) {1} | `bhscat:BostonHubSociety` | `:Bob_Johnson` | `:Bob_Johnson` | Bob's BHS member persona (name, email, and the four directory questions he answered; his college a name-only `mention:OrganizationMention`) | [view](example/graphs/images/graph-03.png) |
| Friends & Community | 14 | [Boston Hub Society.databook.md](<example/pod-spaces/Alice Walker (default)/Boston Hub Society/Boston Hub Society.databook.md#graph-14>) {1} | `bhscat:BostonHubSociety` | `:Self` | `:Self` | BHS directory profile: name, employer, addresses, phones, emails, plus her directory answers — `dp:memberSince`, `dp:sponsoredBy` (a `mention:PersonMention`, name only), two `dp:industry` values, a `dp:jobFunction` of "Computer and Mathematical" on the Occupation Role she bears, schooling (each school a name-only `mention:OrganizationMention`), career history, family (her `dp:spousePartner` mention linked to `:Dave`), hometown and goals — and her hobbies | [view](example/graphs/images/graph-14.png) |
| Friends & Community | 92 | [Boston Hub Society.databook.md](<example/pod-spaces/Alice Walker (default)/Boston Hub Society/Boston Hub Society.databook.md#graph-92>) {1} | `bhscat:BostonHubSociety` | `:BHS` | `:BHS` | BHS's own organizational profile — its current member count (`o:numMembers` 80) and public website (`o:hasWebsite`) — the pod's template-declared tool graph, claimed by BHS | [view](example/graphs/images/graph-92.png) |
| Friends & Community | 9 | [Chestnut Hill Village Association.databook.md](<example/pod-spaces/Alice Walker (default)/Chestnut Hill Village Association/Chestnut Hill Village Association.databook.md#graph-09>) {27} | `podcat:Groups` | `:Self` | `:Self` | Alice's Chestnut Hill Village Association profile — the name she goes by with her neighbors, the email the association's mailing list reaches her at, and her association social network, whose members are Marcy and Henry | [view](example/graphs/images/graph-09.png) |
| Friends & Community | 45 | [Chestnut Hill Village Association.databook.md](<example/pod-spaces/Alice Walker (default)/Chestnut Hill Village Association/Chestnut Hill Village Association.databook.md#graph-45>) {27} | `podcat:Groups` | `:Marcy` | `:Marcy` | Marcy's association member profile — her given name and email, claimed by Marcy from her own instance | [view](example/graphs/images/graph-45.png) |
| Friends & Community | 100 | [Chestnut Hill Village Association.databook.md](<example/pod-spaces/Alice Walker (default)/Chestnut Hill Village Association/Chestnut Hill Village Association.databook.md#graph-100>) {27} | `podcat:Groups` | `:Henry` | `:Henry` | Henry's association member profile — his given name and email, claimed by Henry from his own instance | [view](example/graphs/images/graph-100.png) |
| Friends & Community | 101 | [Chestnut Hill Village Association.databook.md](<example/pod-spaces/Alice Walker (default)/Chestnut Hill Village Association/Chestnut Hill Village Association.databook.md#graph-101>) {27} | `podcat:Groups` | `:Self` | `:CHVA` | The association's own organizational profile — the number of households it covers (`o:numMembers` 64) and its public website (`o:hasWebsite`) — the pod's tool graph, self-entered by Alice since the association runs no PDN node of its own | [view](example/graphs/images/graph-101.png) |
| Health | 17 | [Sophia's Health.databook.md](<example/pod-spaces/Sophia Walker/Sophia's Health/Sophia's Health.databook.md#graph-17>) {13} | `podcat:Health` | `:Self` | `:Sophia_Walker` | Sophia's physical characteristics — height (52 in.), blue eyes, brown hair — as recorded by Alice; held by the pod's form tool (Sophia is the pod's subject, not its member) | [view](example/graphs/images/graph-17.png) |
| Health | 35 | [Sophia's Health.databook.md](<example/pod-spaces/Sophia Walker/Sophia's Health/Sophia's Health.databook.md#graph-35>) {13} | `podcat:Health` | `:Self` | `:Self` | The Sophia's Health pod's required member entry — carries her given name (required by `ContactInfoShape`, the template's `pod:memberShape`) | [view](example/graphs/images/graph-35.png) |
| Health | 25 | [Jane Starostina.databook.md](<example/pod-spaces/Sophia Walker/Jane Starostina/Jane Starostina.databook.md#graph-25>) {14} | `podcat:PrimaryCarePhysicians` | `:Self` | `:Jane_Starostina` | Alice's record of Dr. Jane Starostina, Sophia Walker's primary care physician, including her medical specialty (Endocrinology) | [view](example/graphs/images/graph-25.png) |
| Health | 34 | [Jane Starostina.databook.md](<example/pod-spaces/Sophia Walker/Jane Starostina/Jane Starostina.databook.md#graph-34>) {14} | `podcat:PrimaryCarePhysicians` | `:Self` | `:Self` | The Jane Starostina pod's required member entry — carries her given name (required by `ContactInfoShape`, the template's `pod:memberShape`) | [view](example/graphs/images/graph-34.png) |
| Health | 26 | [Appointment.databook.md](<example/pod-spaces/Sophia Walker/Appointment/Appointment.databook.md#graph-26>) {15} | `podcat:MedicalAppointments` | `:Self` | `:Sophia_Walker` | Alice and Dave's shared care summary for Sophia — structured medications, allergy, history note, insurance, PCP reference, the insurer and pharmacy as name-only `mention:OrganizationMention`s — and her next appointment, a `med:Appointment` | [view](example/graphs/images/graph-26.png) |
| Health | 28 | [Appointment.databook.md](<example/pod-spaces/Sophia Walker/Appointment/Appointment.databook.md#graph-28>) {15} | `podcat:MedicalAppointments` | `:Dave` | `:Dave` | Dave's own self-claimed persona and contact info — one of this pod's two members, alongside Alice (graph 30) | [view](example/graphs/images/graph-28.png) |
| Health | 30 | [Appointment.databook.md](<example/pod-spaces/Sophia Walker/Appointment/Appointment.databook.md#graph-30>) {15} | `podcat:MedicalAppointments` | `:Self` | `:Self` | Alice's own self-claimed contact info — the other of this pod's two members, alongside Dave (graph 28) | [view](example/graphs/images/graph-30.png) |
| Health | 109 | [Marcus Bell.databook.md](<example/pod-spaces/Alice Walker (default)/Marcus Bell/Marcus Bell.databook.md#graph-109>) {56} | `podcat:PrimaryCarePhysicians` | `:Self` | `:Self` | The Marcus Bell pod's required `member` entry — Alice's given-name stub | [view](example/graphs/images/graph-109.png) |
| Health | 110 | [Marcus Bell.databook.md](<example/pod-spaces/Alice Walker (default)/Marcus Bell/Marcus Bell.databook.md#graph-110>) {56} | `podcat:PrimaryCarePhysicians` | `:Self` | `:Marcus_Bell` | Alice's record of Dr. Marcus Bell, her own primary care physician — name and specialty (Internal Medicine); the pod's form-tool graph, in her default space | [view](example/graphs/images/graph-110.png) |
| Health | 111 | [Ruth Alvarez.databook.md](<example/pod-spaces/Paula Arnold/Ruth Alvarez/Ruth Alvarez.databook.md#graph-111>) {57} | `podcat:PrimaryCarePhysicians` | `:Self` | `:Self` | The Ruth Alvarez pod's required `member` entry — Alice's given-name stub | [view](example/graphs/images/graph-111.png) |
| Health | 112 | [Ruth Alvarez.databook.md](<example/pod-spaces/Paula Arnold/Ruth Alvarez/Ruth Alvarez.databook.md#graph-112>) {57} | `podcat:PrimaryCarePhysicians` | `:Self` | `:Ruth_Alvarez` | Alice's record of Dr. Ruth Alvarez, her mother Paula's primary care physician — name and specialty (Geriatrics); the pod's form-tool graph, in her space for Paula | [view](example/graphs/images/graph-112.png) |
| Emergency | 128 | [Emergency.databook.md](<example/pod-spaces/Alice Walker (default)/Emergency/Emergency.databook.md#graph-128>) {65} | `podcat:Emergency` | `:Self` | `:Self` | Alice's `member` entry — her given-name stub | [view](example/graphs/images/graph-128.png) |
| Emergency | 129 | [Emergency.databook.md](<example/pod-spaces/Alice Walker (default)/Emergency/Emergency.databook.md#graph-129>) {65} | `podcat:Emergency` | `:Dave` | `:Walker_Emergency_Plan` | Dave's part of the household's plan — neighbor contact, meeting places, evacuation plan, utility shutoffs, and his own `emergency:CoveredPerson` entry | [view](example/graphs/images/graph-129.png) |
| Emergency | 130 | [Emergency.databook.md](<example/pod-spaces/Alice Walker (default)/Emergency/Emergency.databook.md#graph-130>) {65} | `podcat:Emergency` | `:Dave` | `:Dave` | Dave's `member` entry — his given-name stub | [view](example/graphs/images/graph-130.png) |
| Emergency | 131 | [Emergency.databook.md](<example/pod-spaces/Alice Walker (default)/Emergency/Emergency.databook.md#graph-131>) {65} | `podcat:Emergency` | `:Sophia_Walker` | `:Sophia_Walker` | Sophia's `member` entry — her given-name stub, claimed from her own instance | [view](example/graphs/images/graph-131.png) |
| Emergency | 132 | [Emergency.databook.md](<example/pod-spaces/Alice Walker (default)/Emergency/Emergency.databook.md#graph-132>) {65} | `podcat:Emergency` | `:Self` | `:Walker_Emergency_Plan` | Alice's part — her own entry, and Paula as a contact, phone copied from graph 57 after the app's warning (`prov:wasDerivedFrom` on a reifying `rdf:Statement`) | [view](example/graphs/images/graph-132.png) |
| Emergency | 133 | [Emergency.databook.md](<example/pod-spaces/Alice Walker (default)/Emergency/Emergency.databook.md#graph-133>) {65} | `podcat:Emergency` | `:Sophia_Walker` | `:Walker_Emergency_Plan` | Sophia's part — her own entry, with her allergy and asthma | [view](example/graphs/images/graph-133.png) |
| Money | 27 | [Citibank.databook.md](<example/pod-spaces/Alice Walker (default)/Citibank/Citibank.databook.md#graph-27>) {4} | `podcat:BankingPayments` | `:Citibank` | `:Citibank_Service` | The Citibank pod's other required `member` entry — the identity Citibank presents as a member, carried by `:Citibank_Service`, the `s:ServiceProvider` the bank provides, plus the bank's own name, website, and institutional self-description on `:Citibank`; claimed by Citibank, alongside its own claimed record about Alice (graph 76) | [view](example/graphs/images/graph-27.png) |
| Money | 75 | [Citibank.databook.md](<example/pod-spaces/Alice Walker (default)/Citibank/Citibank.databook.md#graph-75>) {4} | `podcat:BankingPayments` | `:Self` | `:Self` | Alice's own self-asserted claim about her Citibank online service account — username and password as she herself knows them, distinct from Citibank's own record (graph 76); its service URI copied from graph 76, the origin recorded on a reified `rdf:Statement` | [view](example/graphs/images/graph-75.png) |
| Money | 76 | [Citibank.databook.md](<example/pod-spaces/Alice Walker (default)/Citibank/Citibank.databook.md#graph-76>) {4} | `podcat:BankingPayments` | `:Citibank` | `:Self` | Citibank's own claimed record about Alice, transmitted from its PDN node — VISA debit card, linked checking account, and online service account; claimed by `:Citibank`, the organization, not by the `s:ServiceProvider` that carries its membership | [view](example/graphs/images/graph-76.png) |
| Money | 77 | [Citibank.databook.md](<example/pod-spaces/Alice Walker (default)/Citibank/Citibank.databook.md#graph-77>) {4} | `podcat:BankingPayments` | `:Self` | `:Self` | The Citibank pod's second required member entry, claimed by and about Alice — a minimal given-name stub, so `:Self` is a genuine member of the pod alongside `:Citibank_Service` (graph 27), plus her own notes about Citibank as an institution, asserted on `:Citibank` | [view](example/graphs/images/graph-77.png) |
| Home & Belongings | 13 | [Boston.databook.md](<example/pod-spaces/Alice Walker (default)/Boston/Boston.databook.md#graph-13>) {7} | `podcat:Homes`, `podcat:Former` | `:Self` | `:Self` | The Boston pod's required member entry — carries her given name (required by `ContactInfoShape`, the template's `pod:memberShape`) | [view](example/graphs/images/graph-13.png) |
| Home & Belongings | 82 | [Boston.databook.md](<example/pod-spaces/Alice Walker (default)/Boston/Boston.databook.md#graph-82>) {7} | `podcat:Homes`, `podcat:Former` | `:Self` | `:Self` | Previous address — Boston, MA (2020–2025) with temporal interval; typed `residences:Residence` | [view](example/graphs/images/graph-82.png) |
| Home & Belongings | 18 | [Paradise.databook.md](<example/pod-spaces/Alice Walker (default)/Paradise/Paradise.databook.md#graph-18>) {8} | `podcat:Homes` | `:Self` | `:Self` | The Paradise pod's required member entry — carries her given name (required by `ContactInfoShape`, the template's `pod:memberShape`) | [view](example/graphs/images/graph-18.png) |
| Home & Belongings | 83 | [Paradise.databook.md](<example/pod-spaces/Alice Walker (default)/Paradise/Paradise.databook.md#graph-83>) {8} | `podcat:Homes` | `:Self` | `:Self` | Current address — Paradise, CA (2025–present); typed `residences:Residence` | [view](example/graphs/images/graph-83.png) |
| Home & Belongings | 113 | [Paradise.databook.md](<example/pod-spaces/Alice Walker (default)/Paradise/Paradise.databook.md#graph-113>) {8} | `podcat:Homes` | `:Self` | `:Alice_PGE_Account` | Alice's basic claim about her PG&E utility account — service name, username, service URI, and password, typed `sa:ServiceAccount`; the pod's second form tool, added by hand beside the Residence form `podcat:Homes` declares, its `formTopic: ":Alice_PGE_Account"` joining `:Self` in the pod's derived subject | [view](example/graphs/images/graph-113.png) |
| Home & Belongings | 22 | [Things.databook.md](<example/pod-spaces/Alice Walker (default)/Things/Things.databook.md#graph-22>) {11} | `podcat:Things` | `:Self` | `:Self` | The Possessions form `podcat:Things` declares — wallet (driver's license card `:Alice_DriversLicense_Card` + payment card + health ins. card), and SSN card in a bedroom filing cabinet in `:Alice_Home` | [view](example/graphs/images/graph-22.png) |
| Home & Belongings | 118 | [Things.databook.md](<example/pod-spaces/Alice Walker (default)/Things/Things.databook.md#graph-118>) {11} | `podcat:Things` | `:Self` | `:Self` | The Things pod's required member entry — carries her given name (required by `ContactInfoShape`, the template's `pod:memberShape`) | [view](example/graphs/images/graph-118.png) |
| Vehicles | 62 | [RAV4.databook.md](<example/pod-spaces/Alice Walker (default)/RAV4/RAV4.databook.md#graph-62>) {44} | `podcat:Vehicles` | `:Self` | `:Self` | The RAV4 pod's required member entry — carries her given name (required by `ContactInfoShape`, the template's `pod:memberShape`), plus an optional organization name and email | [view](example/graphs/images/graph-62.png) |
| Vehicles | 63 | [RAV4.databook.md](<example/pod-spaces/Alice Walker (default)/RAV4/RAV4.databook.md#graph-63>) {44} | `podcat:Vehicles` | `:Self` | `:Alice_RAV4` | Alice's basic claim identifying her car — vehicle type (Car), make and model (Toyota RAV4, real Wikidata individuals), model year, VIN, color, body type, fuel type, drive wheel configuration, odometer reading, and engine specification — backs the RAV4 pod's derived subject `:Alice_RAV4` with a real graph, typed `v:Vehicle` | [view](example/graphs/images/graph-63.png) |
| Vehicles | 107 | [Honda.databook.md](<example/pod-spaces/Paula Arnold/Honda/Honda.databook.md#graph-107>) {55} | `podcat:Vehicles` | `:Self` | `:Self` | The required `member` entry of the Honda pod in Alice's space for Paula — her given name (required by `ContactInfoShape`, the template's `pod:memberShape`) | [view](example/graphs/images/graph-107.png) |
| Vehicles | 108 | [Honda.databook.md](<example/pod-spaces/Paula Arnold/Honda/Honda.databook.md#graph-108>) {55} | `podcat:Vehicles` | `:Self` | `:Paula_Honda` | Alice's record of her mother Paula's car — a 2015 Honda Fit, typed `v:Vehicle`; the pod's form-tool graph, `formTopic: ":Paula_Honda"`, in Alice's pod space for Paula | [view](example/graphs/images/graph-108.png) |
| Work | 53 | [Acme.databook.md](<example/pod-spaces/Alice Walker (default)/Acme/Acme.databook.md#graph-53>) {35} | `podcat:Work` | `:Self` | `:Self` | The Acme pod's required `member` entry — Alice's given-name stub; the pod's subject, Alice's employer, is carried by its tool graph (graph 94) rather than by this stub | [view](example/graphs/images/graph-53.png) |
| Work | 94 | [Acme.databook.md](<example/pod-spaces/Alice Walker (default)/Acme/Acme.databook.md#graph-94>) {35} | `podcat:Work` | `:Self` | `:Acme` | Acme's own `o:Organization` profile — employee count (`o:numMembers` 2400) and website (`o:hasWebsite`); the pod's tool graph, self-entered by Alice since Acme is not a PDN node | [view](example/graphs/images/graph-94.png) |
| IDs & Legal | 24 | [Birth Certificate.databook.md](<example/pod-spaces/Alice Walker (default)/Birth Certificate/Birth Certificate.databook.md#graph-24>) {10} | `podcat:BirthCertificates` | `:Self` | `:Self` | The Birth Certificate pod's required member entry — carries her given name (required by `ContactInfoShape`, the template's `pod:memberShape`) | [view](example/graphs/images/graph-24.png) |
| IDs & Legal | 78 | [Birth Certificate.databook.md](<example/pod-spaces/Alice Walker (default)/Birth Certificate/Birth Certificate.databook.md#graph-78>) {10} | `podcat:BirthCertificates` | `:Self` | `:Self` | Alice's Texas birth certificate — legal names, maiden name; typed `idoc:BirthCertificate`. The paper certificate carries the record and is its authoritative source; the file `birth-certificate.pdf`, a scan the values were read from by OCR, represents the paper | [view](example/graphs/images/graph-78.png) |
| IDs & Legal | 15 | [Drivers License.databook.md](<example/pod-spaces/Alice Walker (default)/Drivers License/Drivers License.databook.md#graph-15>) {9} | `podcat:DriversLicenses` | `:Self` | `:Self` | The Drivers License pod's required member entry — carries her given name (required by `ContactInfoShape`, the template's `pod:memberShape`) | [view](example/graphs/images/graph-15.png) |
| IDs & Legal | 79 | [Drivers License.databook.md](<example/pod-spaces/Alice Walker (default)/Drivers License/Drivers License.databook.md#graph-79>) {9} | `podcat:DriversLicenses` | `:Self` | `:Self` | California driver's license — legal name, DOB, DL#, expiry, photo; typed `idoc:DriversLicense`. The DMV's credential `ca-dmv-license-credential.json` and the plastic card both carry the record, and the credential, which the values were parsed from, is its authoritative source; the file `drivers-license-front.png`, a photo of the card, represents the card | [view](example/graphs/images/graph-79.png) |
| IDs & Legal | 114 | [Marriage License.databook.md](<example/pod-spaces/Alice Walker (default)/Marriage License/Marriage License.databook.md#graph-114>) {58} | `podcat:MarriageLicenses` | `:Self` | `:Self` | The Marriage License pod's required `member` entry — carries her given name (required by `ContactInfoShape`, the template's `pod:memberShape`) | [view](example/graphs/images/graph-114.png) |
| IDs & Legal | 115 | [Marriage License.databook.md](<example/pod-spaces/Alice Walker (default)/Marriage License/Marriage License.databook.md#graph-115>) {58} | `podcat:MarriageLicenses` | `:Self` | `:Alice_Dave_Marriage` | Alice and Dave's Texas marriage record — issuing state and county, license number and dates, marriage date, ceremony location, officiant, witnesses (as `mention:PersonMention` nodes, the witnesses linked to `:Paula_Arnold` and `:Bob_Johnson`), recorded date and certificate number, a `marriages:MarriageParty` per spouse (each a person mention, linked to `:Self` and `:Dave`); typed `marriages:MarriageRecord`. The certified paper copy carries the record, is its authoritative source, and is located in Alice's vault in the attic of her home, and the file `marriage-certificate.pdf`, a scan, represents it; the pod's form-tool graph, `formTopic: ":Alice_Dave_Marriage"` | [view](example/graphs/images/graph-115.png) |
| IDs & Legal | 19 | [Passport.databook.md](<example/pod-spaces/Alice Walker (default)/Passport/Passport.databook.md#graph-19>) {5} | `podcat:Passports` | `:Self` | `:Self` | The Passport pod's required member entry — carries her given name (required by `ContactInfoShape`, the template's `pod:memberShape`) | [view](example/graphs/images/graph-19.png) |
| IDs & Legal | 81 | [Passport.databook.md](<example/pod-spaces/Alice Walker (default)/Passport/Passport.databook.md#graph-81>) {5} | `podcat:Passports` | `:Self` | `:Self` | US passport — legal name, DOB, passport#, issue/expiry, place of birth, gender marker, photo; typed `idoc:Passport` | [view](example/graphs/images/graph-81.png) |
| IDs & Legal | 23 | [SSN.databook.md](<example/pod-spaces/Alice Walker (default)/SSN/SSN.databook.md#graph-23>) {6} | `podcat:SSNs` | `:Self` | `:Self` | The SSN pod's required member entry — carries her given name (required by `ContactInfoShape`, the template's `pod:memberShape`) | [view](example/graphs/images/graph-23.png) |
| IDs & Legal | 80 | [SSN.databook.md](<example/pod-spaces/Alice Walker (default)/SSN/SSN.databook.md#graph-80>) {6} | `podcat:SSNs` | `:Self` | `:Self` | Social security number (SSN) | [view](example/graphs/images/graph-80.png) |
| Occasions | 134 | [Thanksgiving 2027.databook.md](<example/pod-spaces/Alice Walker (default)/Thanksgiving 2027/Thanksgiving 2027.databook.md#graph-134>) {66} | `podcat:Holidays` | `:Self` | `:Self` | Alice's `member` entry — her given-name stub | [view](example/graphs/images/graph-134.png) |
| Occasions | 135 | [Thanksgiving 2027.databook.md](<example/pod-spaces/Alice Walker (default)/Thanksgiving 2027/Thanksgiving 2027.databook.md#graph-135>) {66} | `podcat:Holidays` | `:Dave` | `:Dave` | Dave's `member` entry — his given-name stub; Dave is the pod's second owner | [view](example/graphs/images/graph-135.png) |
| Occasions | 136 | [Thanksgiving 2027.databook.md](<example/pod-spaces/Alice Walker (default)/Thanksgiving 2027/Thanksgiving 2027.databook.md#graph-136>) {66} | `podcat:Holidays` | `:Paula_Arnold` | `:Paula_Arnold` | Paula's `member` entry — her given-name stub, claimed from her own instance | [view](example/graphs/images/graph-136.png) |
| Occasions | 137 | [Thanksgiving 2027.databook.md](<example/pod-spaces/Alice Walker (default)/Thanksgiving 2027/Thanksgiving 2027.databook.md#graph-137>) {66} | `podcat:Holidays` | `:Fred_Flintstone` | `:Fred_Flintstone` | Fred's `member` entry — his given-name stub, claimed from his own instance | [view](example/graphs/images/graph-137.png) |
| Travel | 66 | [Kyoto Trip 2027.databook.md](<example/pod-spaces/Alice Walker (default)/Kyoto Trip 2027/Kyoto Trip 2027.databook.md#graph-66>) {47} | `podcat:Trips` | `:Self` | `:Self` | Alice's bare given-name claim, extended with her social network link to Dave — one of the Kyoto Trip pod's two required member entries | [view](example/graphs/images/graph-66.png) |
| Travel | 68 | [Kyoto Trip 2027.databook.md](<example/pod-spaces/Alice Walker (default)/Kyoto Trip 2027/Kyoto Trip 2027.databook.md#graph-68>) {47} | `podcat:Trips` | `:Dave` | `:Dave` | Dave's own self-claimed bare given-name persona — the Kyoto Trip pod's second required member entry, making it a two-member pod | [view](example/graphs/images/graph-68.png) |
| Travel | 69 | [Kyoto Trip 2027.databook.md](<example/pod-spaces/Alice Walker (default)/Kyoto Trip 2027/Kyoto Trip 2027.databook.md#graph-69>) {47} | `podcat:Trips` | `:Self` | `:Kyoto_Trip_2027` | Alice's draft itinerary for the trip, worked out with her Assistant and claimed by her — backs the Kyoto Trip pod's derived subject `:Kyoto_Trip_2027` with a real graph, revised in place turn by turn | [view](example/graphs/images/graph-69.png) |
| Travel | 91 | [Kyoto Trip 2027.databook.md](<example/pod-spaces/Alice Walker (default)/Kyoto Trip 2027/Kyoto Trip 2027.databook.md#graph-91>) {47} | `podcat:Trips` | `:Dave` | `:Kyoto_Trip_2027` | Dave's own contribution to the itinerary — a day trip to Fushimi Inari Taisha and a kaiseki dinner reservation in Gion; the second tool graph, reaching the pod's one-per-member cap | [view](example/graphs/images/graph-91.png) |
| Travel | 84 | [Hilton.databook.md](<example/pod-spaces/Alice Walker (default)/Hilton/Hilton.databook.md#graph-84>) {52} | `podcat:TravelProviders` | `:Self` | `:Alice_Hilton_Account` | Alice's Hilton Honors account — service name, username, service URI, password, and `sa:loyaltyProgramID` (her Hilton Honors membership number, the one example graph exercising that property); the pod's sole tool graph, template-driven since `podcat:TravelProviders` declares a form tool carrying `pod:formShape sashapes:ServiceAccountShape`, so its tool's `formTopic: ":Alice_Hilton_Account"` is what the pod's derived subject resolves to | [view](example/graphs/images/graph-84.png) |
| Travel | 99 | [Hilton.databook.md](<example/pod-spaces/Alice Walker (default)/Hilton/Hilton.databook.md#graph-99>) {52} | `podcat:TravelProviders` | `:Self` | `:Self` | The Hilton pod's required `member` entry, claimed by and about Alice — her given name, satisfying `ContactInfoShape` | [view](example/graphs/images/graph-99.png) |
| Interests | 138 | [Soccer Carpool.databook.md](<example/pod-spaces/Sophia Walker/Soccer Carpool/Soccer Carpool.databook.md#graph-138>) {67} | `podcat:SportsEntertainment` | `:Self` | `:Self` | Alice's `member` entry — her given-name stub; she created the pod and is one of its two owners | [view](example/graphs/images/graph-138.png) |
| Interests | 139 | [Soccer Carpool.databook.md](<example/pod-spaces/Sophia Walker/Soccer Carpool/Soccer Carpool.databook.md#graph-139>) {67} | `podcat:SportsEntertainment` | `:Dave` | `:Dave` | Dave's `member` entry — his given-name stub, claimed from his own instance | [view](example/graphs/images/graph-139.png) |
| Interests | 140 | [Soccer Carpool.databook.md](<example/pod-spaces/Sophia Walker/Soccer Carpool/Soccer Carpool.databook.md#graph-140>) {67} | `podcat:SportsEntertainment` | `:Fred_Flintstone` | `:Fred_Flintstone` | Fred's `member` entry — his given-name stub, claimed from his own instance; the pod's second owner | [view](example/graphs/images/graph-140.png) |
| Interests | 141 | [Soccer Carpool.databook.md](<example/pod-spaces/Sophia Walker/Soccer Carpool/Soccer Carpool.databook.md#graph-141>) {67} | `podcat:SportsEntertainment` | `:Sophia_Walker` | `:Sophia_Walker` | Sophia's `member` entry — her given-name stub, claimed from her own instance | [view](example/graphs/images/graph-141.png) |
| Interests | 142 | [Soccer Carpool.databook.md](<example/pod-spaces/Sophia Walker/Soccer Carpool/Soccer Carpool.databook.md#graph-142>) {67} | `podcat:SportsEntertainment` | `:Pebbles_Flintstone` | `:Pebbles_Flintstone` | Pebbles's `member` entry — her given-name stub, claimed from her own instance | [view](example/graphs/images/graph-142.png) |
| Interests | 143 | [Soccer Carpool.databook.md](<example/pod-spaces/Sophia Walker/Soccer Carpool/Soccer Carpool.databook.md#graph-143>) {67} | `podcat:SportsEntertainment` | `:Self` | `:Self` | Alice's map graph — her own `pod:livePosition` — a GeoSPARQL point, the time of the fix and its accuracy, written by her `pod:Location` connector, as of 3:42 pm on September 15, 2027 | [view](example/graphs/images/graph-143.png) |
| Interests | 144 | [Soccer Carpool.databook.md](<example/pod-spaces/Sophia Walker/Soccer Carpool/Soccer Carpool.databook.md#graph-144>) {67} | `podcat:SportsEntertainment` | `:Dave` | `:Dave` | Dave's map graph — his own `pod:livePosition` | [view](example/graphs/images/graph-144.png) |
| Interests | 145 | [Soccer Carpool.databook.md](<example/pod-spaces/Sophia Walker/Soccer Carpool/Soccer Carpool.databook.md#graph-145>) {67} | `podcat:SportsEntertainment` | `:Fred_Flintstone` | `:Fred_Flintstone` | Fred's map graph — his own `pod:livePosition` | [view](example/graphs/images/graph-145.png) |
| Interests | 146 | [Soccer Carpool.databook.md](<example/pod-spaces/Sophia Walker/Soccer Carpool/Soccer Carpool.databook.md#graph-146>) {67} | `podcat:SportsEntertainment` | `:Sophia_Walker` | `:Sophia_Walker` | Sophia's map graph — her own `pod:livePosition` | [view](example/graphs/images/graph-146.png) |
| Interests | 147 | [Soccer Carpool.databook.md](<example/pod-spaces/Sophia Walker/Soccer Carpool/Soccer Carpool.databook.md#graph-147>) {67} | `podcat:SportsEntertainment` | `:Pebbles_Flintstone` | `:Pebbles_Flintstone` | Pebbles's map graph — her own `pod:livePosition` | [view](example/graphs/images/graph-147.png) |
| Companies | 16 | [Google.databook.md](<example/pod-spaces/Alice Walker (default)/Google/Google.databook.md#graph-16>) {3} | `podcat:Companies` | `:Self` | `:Self` | The Google pod's required member entry — carries her given name (required by `ContactInfoShape`, the template's `pod:memberShape`), plus an optional organization name and email | [view](example/graphs/images/graph-16.png) |
| Companies | 73 | [Google.databook.md](<example/pod-spaces/Alice Walker (default)/Google/Google.databook.md#graph-73>) {3} | `podcat:Companies` | `:Self` | `:Alice_Google_Account` | Alice's basic claim about her Google account itself — service name, username (her Gmail address), and password — backs the Google pod's derived subject `:Alice_Google_Account` with a real graph, typed `sa:ServiceAccount` | [view](example/graphs/images/graph-73.png) |
| Companies | 11 | [ATT.databook.md](<example/pod-spaces/Alice Walker (default)/ATT/ATT.databook.md#graph-11>) {2} | `podcat:Companies` | `:Self` | `:Self` | The ATT pod's required member entry — carries her given name (required by `ContactInfoShape`, the template's `pod:memberShape`), plus an optional organization name, email and her mobile phone number | [view](example/graphs/images/graph-11.png) |
| Companies | 74 | [ATT.databook.md](<example/pod-spaces/Alice Walker (default)/ATT/ATT.databook.md#graph-74>) {2} | `podcat:Companies` | `:Self` | `:Alice_ATT_Account` | Alice's basic claim about her AT&T account itself — service name, username (her mobile phone number), service URI, and password — backs the ATT pod's derived subject `:Alice_ATT_Account` with a real graph, typed `sa:ServiceAccount` | [view](example/graphs/images/graph-74.png) |
| Companies | 95 | [Arca.databook.md](<example/pod-spaces/Alice Walker (default)/Arca/Arca.databook.md#graph-95>) {50} | `podcat:Companies` | `:Self` | `:Self` | The Arca pod's own `:Self` member entry — carries her given name (required by `ContactInfoShape`, the template's `pod:memberShape`) | [view](example/graphs/images/graph-95.png) |
| Companies | 96 | [Arca.databook.md](<example/pod-spaces/Alice Walker (default)/Arca/Arca.databook.md#graph-96>) {50} | `podcat:Companies` | `:Arca_Backup` | `:Arca_Backup` | Arca's backup service as a real pod member — `:Arca_Backup`, typed `s:ArcaBackup`, carrying `s:actsFor :Self` and `s:providedBy :Arca`; claimed by the service itself, since no organization claims on a backup service's behalf | [view](example/graphs/images/graph-96.png) |
| Companies | 97 | [Arca.databook.md](<example/pod-spaces/Alice Walker (default)/Arca/Arca.databook.md#graph-97>) {50} | `podcat:Companies` | `:Self` | `:Alice_Arca_Account` | Alice's basic claim about her Arca account itself — service name, username, service URI, and password — backs the Arca pod's derived subject `:Alice_Arca_Account` with a real graph, typed `sa:ServiceAccount` | [view](example/graphs/images/graph-97.png) |
| Companies | 102 | [PRIVO.databook.md](<example/pod-spaces/Alice Walker (default)/PRIVO/PRIVO.databook.md#graph-102>) {53} | `podcat:IdVerification` | `:Self` | `:Self` | The PRIVO pod's own `:Self` member entry — carries her given name (required by `ContactInfoShape`, `pod:memberShape`) | [view](example/graphs/images/graph-102.png) |
| Companies | 103 | [PRIVO.databook.md](<example/pod-spaces/Alice Walker (default)/PRIVO/PRIVO.databook.md#graph-103>) {53} | `podcat:IdVerification` | `:PRIVO` | `:PRIVO_Site` | PRIVO's website as a pod member — `:PRIVO_Site`, typed `s:WebsiteService`, carrying `s:siteDomain "privo.com"`; also an `s:ServiceProvider` carrying `s:providedBy :PRIVO`, since PRIVO supports the Pod Interface natively; claimed by PRIVO Inc.; holds the file `privo-age-credential.json`, the credential PRIVO issued | [view](example/graphs/images/graph-103.png) |
| Companies | 104 | [Facenook.databook.md](<example/pod-spaces/Alice Walker (default)/Facenook/Facenook.databook.md#graph-104>) {54} | `podcat:Companies` | `:Self` | `:Self` | The Facenook pod's own `:Self` member entry — carries her given name (required by `ContactInfoShape`, `pod:memberShape`) | [view](example/graphs/images/graph-104.png) |
| Companies | 105 | [Facenook.databook.md](<example/pod-spaces/Alice Walker (default)/Facenook/Facenook.databook.md#graph-105>) {54} | `podcat:Companies` | `:Self` | `:Facenook_Site` | Facenook's website, a social network site, as a pod member — `:Facenook_Site`, typed `s:WebsiteService`, carrying `s:siteDomain "facenook.com"`; minted by Alice's app during the presenting flow and claimed by Alice | [view](example/graphs/images/graph-105.png) |
| Companies | 106 | [Facenook.databook.md](<example/pod-spaces/Alice Walker (default)/Facenook/Facenook.databook.md#graph-106>) {54} | `podcat:Companies` | `:Self` | `:Alice_Facenook_Account` | Alice's basic claim about her Facenook account itself — service name, username, service URI, and password — backs the Facenook pod's form tool, whose `formTopic: ":Alice_Facenook_Account"` is the pod's derived subject; typed `sa:ServiceAccount`; holds the file `privo-age-credential.json`, Alice's copy of PRIVO's credential | [view](example/graphs/images/graph-106.png) |

### Pet-Branch Pods

| Top-Level Category | # | Pod DataBook | Category Tag | Claimant | About | Key data | Diagram |
|---|---|---|---|---|---|---|---|
| Pet Health | 32 | [Medical.databook.md](<example/pod-spaces/Ginger/Medical/Medical.databook.md#graph-32>) {40} | `podcat:PetMedications` | `:Self` | `:Ginger` | Alice's record of her cat Ginger's medications, a `med:MedicationList` — amoxicillin/clavulanate course, ongoing glucosamine/chondroitin supplement | [view](example/graphs/images/graph-32.png) |
| Pet Health | 33 | [Medical.databook.md](<example/pod-spaces/Ginger/Medical/Medical.databook.md#graph-33>) {40} | `podcat:PetMedications` | `:Self` | `:Self` | The Medical pod's required member entry — carries her given name (required by `ContactInfoShape`, the template's `pod:memberShape`), plus an optional organization name and email | [view](example/graphs/images/graph-33.png) |
| Pet Health | 57 | [Medical.databook.md](<example/pod-spaces/Ginger/Medical/Medical.databook.md#graph-57>) {40} | `podcat:PetMedications` | `:Paula_Arnold` | `:Paula_Arnold` | Paula's own given-name claim (required by `ContactInfoShape`) — the pod's second `member` entry after Alice shared it with her, making it a two-member pod — plus an optional organization name and phone | [view](example/graphs/images/graph-57.png) |
| Care & Feeding | 58 | [Untitled-1.databook.md](<example/pod-spaces/Ginger/Untitled-1/Untitled-1.databook.md#graph-58>) {42} | `podcat:PetCareAndFeeding` | `:Self` | `:Self` | The Untitled-1 pod's required member entry — carries her given name (required by `ContactInfoShape`, the template's `pod:memberShape`) | [view](example/graphs/images/graph-58.png) |
| Care & Feeding | 59 | [Untitled-1.databook.md](<example/pod-spaces/Ginger/Untitled-1/Untitled-1.databook.md#graph-59>) {42} | `podcat:PetCareAndFeeding` | `:Paula_Arnold` | `:Paula_Arnold` | Paula's own given-name claim (required by `ContactInfoShape`) — the pod's second `member` entry after Alice shared it with her, making it a two-member pod | [view](example/graphs/images/graph-59.png) |
| Care & Feeding | 60 | [Untitled-1.databook.md](<example/pod-spaces/Ginger/Untitled-1/Untitled-1.databook.md#graph-60>) {42} | `podcat:PetCareAndFeeding` | `:Self` | `:Ginger` | Alice's day-to-day care and feeding instructions for Ginger — feeding schedule, food, and where he sleeps | [view](example/graphs/images/graph-60.png) |

### Organization-Branch Pods

| Top-Level Category | # | Pod DataBook | Category Tag | Claimant | About | Key data | Diagram |
|---|---|---|---|---|---|---|---|
| Customers | 125 | [ScooterZone.databook.md](<example/pod-spaces/Acme/ScooterZone/ScooterZone.databook.md#graph-125>) {63} | `podcat:Customers` | `:Self` | `:Self` | The ScooterZone pod's required `member` entry — Alice's given-name stub; the pod's subject, Acme's customer, is carried by its tool graph (graph 126) | [view](example/graphs/images/graph-125.png) |
| Customers | 126 | [ScooterZone.databook.md](<example/pod-spaces/Acme/ScooterZone/ScooterZone.databook.md#graph-126>) {63} | `podcat:Customers` | `:Self` | `:ScooterZone` | ScooterZone, Inc.'s own `o:Organization` profile — employee count (`o:numMembers` 350) and website (`o:hasWebsite`); the pod's tool graph, self-entered by Alice, whose `formTopic: ":ScooterZone"` is the subject of Alice's ScooterZone space | [view](example/graphs/images/graph-126.png) |
| Sales & Marketing | 121 | [Lena Ortiz.databook.md](<example/pod-spaces/Acme/Lena Ortiz/Lena Ortiz.databook.md#graph-121>) {61} | `podcat:Contacts` | `:Self` | `:Self` | The Lena Ortiz pod's required `member` entry — Alice's given name (required by `ContactInfoShape`) and her social network with Lena as member, whom she met at Acme's trade-show booth | [view](example/graphs/images/graph-121.png) |
| Sales & Marketing | 122 | [Lena Ortiz.databook.md](<example/pod-spaces/Acme/Lena Ortiz/Lena Ortiz.databook.md#graph-122>) {61} | `podcat:Contacts` | `:Self` | `:Lena_Ortiz` | Alice's record of Lena Ortiz, a lead Acme met at a trade show — given and family name, work email, employer (Northwind Labs) and job title; the pod's hand-added form-tool graph, `formTopic: ":Lena_Ortiz"` | [view](example/graphs/images/graph-122.png) |
| Employees | 10 | [Alice Walker.databook.md](<example/pod-spaces/Acme/Alice Walker/Alice Walker.databook.md#graph-10>) {18} | `podcat:Employees` | `:Self` | `:Self` | Contact info — given name, family name, email, phone, employer | [view](example/graphs/images/graph-10.png) |
| Employees | 119 | [Raj Patel.databook.md](<example/pod-spaces/Acme/Raj Patel/Raj Patel.databook.md#graph-119>) {60} | `podcat:Employees` | `:Self` | `:Self` | The Raj Patel pod's required `member` entry — Alice's given name (required by `ContactInfoShape`) and her social network with Raj, her Acme coworker, as member | [view](example/graphs/images/graph-119.png) |
| Employees | 120 | [Raj Patel.databook.md](<example/pod-spaces/Acme/Raj Patel/Raj Patel.databook.md#graph-120>) {60} | `podcat:Employees` | `:Self` | `:Raj_Patel` | Alice's record of Raj Patel, her Acme coworker — given and family name, work email, employer, department and job title; the pod's hand-added form-tool graph, `formTopic: ":Raj_Patel"` | [view](example/graphs/images/graph-120.png) |
| Employees | 123 | [Sam Rivera.databook.md](<example/pod-spaces/ScooterZone/Sam Rivera/Sam Rivera.databook.md#graph-123>) {62} | `podcat:Employees` | `:Self` | `:Self` | The Sam Rivera pod's required `member` entry — Alice's given name (required by `ContactInfoShape`) and her social network with Sam, who works for Acme's customer ScooterZone, Inc., as member; the pod sits in Alice's ScooterZone space | [view](example/graphs/images/graph-123.png) |
| Employees | 124 | [Sam Rivera.databook.md](<example/pod-spaces/ScooterZone/Sam Rivera/Sam Rivera.databook.md#graph-124>) {62} | `podcat:Employees` | `:Self` | `:Sam_Rivera` | Alice's record of Sam Rivera, who works for Acme's customer ScooterZone, Inc. — given and family name, work email, employer and job title; the pod's hand-added form-tool graph, `formTopic: ":Sam_Rivera"` | [view](example/graphs/images/graph-124.png) |
| Projects (org) | 127 | [RocketScooter.databook.md](<example/pod-spaces/ScooterZone/RocketScooter/RocketScooter.databook.md#graph-127>) {64} | `podcat:Projects(org)` | `:Self` | `:Self` | The RocketScooter pod's required `member` entry — Alice's given name (required by `ContactInfoShape`) and her social network with Sam Rivera, who works on Acme's project for ScooterZone with her, as member; the pod sits in Alice's ScooterZone space | [view](example/graphs/images/graph-127.png) |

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

Each diagram shows the `p:Person` individual (yellow), supporting named individuals (white boxes), class labels (plain text), blank-node designator chains, and literal values (green). A value copied from another party's claim has a dashed "copied from" edge to a dashed box naming the graph it came from, that graph's claimant and its pod (`prov:wasDerivedFrom`, see README's [Graphs](README.md#graphs)).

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

A file that fails here is likely to yield no Turtle when `helpers/validate.py` extracts it either, causing downstream `riot` or SHACL errors that are harder to trace. (Uses `-print0`/`read -d ''` rather than `for f in $(find ...)` — pod DataBook paths under `example/pod-spaces/` routinely contain spaces, e.g. `Alice Walker (default)`, which word-splitting would otherwise silently break.)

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
plus the `pod:` triples synthesized from its own `pod.*` frontmatter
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
`pod.member[]`/`pod.tool[].graph[]` entries. Since `pod:shape`'s range is `sh:NodeShape` (`pod.ttl`), the value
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
the marriage, education, medical, directory-profile and Boston Hub Society shapes —
and `other/shacl/education-shacl.ttl` beside the Boston Hub Society shape, which validates each
schooling row through `:EducationRecordShape`.

The two passes use **different base merges**. `pod-category-templates.ttl` is in the template pass's base but
deliberately out of the pod pass's, so `pod-shacl`'s `:PodShape` can't fire on the 134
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

Pods: 43   Checked: 116   Skipped (no shape): 5   Violations: 0   Unresolved: 0
```

The script exits non-zero if any pod or checked graph reports a violation (or a `shape:` value's
shape has no entry in the `SHAPE_TO_FILE` table), so it doubles as a CI-style gate.

### Merged whole-example dump

Validation never merges the whole example, but a few things legitimately need the union — notably
integrity.md's TTL-1 ("no orphan Persons"), whose reachability question only makes sense across every
pod at once, and loading the example into a triplestore for ad-hoc SPARQL. To produce it:

```bash
python3 helpers/extract-all.py example > /tmp/pod-data.ttl   # every embedded graph's turtle
python3 helpers/yaml-to-rdf.py . > /tmp/pod-yaml.ttl         # the pod: triples from every pod's frontmatter
riot --output=turtle /tmp/pod-data.ttl /tmp/pod-yaml.ttl > /tmp/pod-merged.ttl
```

Do **not** run the general SHACL shapes against this merged file — that is exactly the global-merge
mistake described above.
