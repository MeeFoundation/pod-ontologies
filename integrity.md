# Integrity Checks

This file holds the project's integrity checks, split out of [CLAUDE.md](CLAUDE.md) to keep that file smaller. Everything else about the project — the ontologies, file layout, naming conventions, and architectural patterns these checks refer to — is documented in `CLAUDE.md`.

Files inside any directory named `under-development/` (at any depth) are works-in-progress and must be **excluded from all integrity checks** below.

After any change to a graph (its `pod.member` entry or `pod.tool[].graph` entry, or its `### Graph NN` body section) or a pod DataBook, verify the following.

## The four kinds

Checks are grouped by **what the check reads**, and numbered from 1 within each kind. The kind prefix is part of the identifier — `PNG-9`, `TTL-3`, `YAML-6`, `FS-5` — so no two checks ever share a number and the name alone says what a check looks at.

| Kind | Reads | Count |
|---|---|---|
| **PNG-n** | a diagram image — its pixels, or the drawing compared by eye against the data | 11 (+9 sub-checks, 2 of them retired) |
| **TTL-n** | a `.ttl` file, asking about triples; parses with `rdflib` | 13 |
| **YAML-n** | a pod DataBook's YAML frontmatter and Markdown body, as written | 12 |
| **FS-n** | the filesystem, and the documentation prose that refers to it | 7 |

A check that reads two kinds is filed under its **primary** input — the one that makes it the check it is — and says so in its own text. `TTL-2` also reads DataBook YAML; `TTL-9` reads the triples synthesized from it; `YAML-5` also reads folder names.

## Running the checks

Run them **kind by kind**, announcing the kind and then working through its checks in order: PNG-1, PNG-2, … then TTL-1, TTL-2, … and so on. Reporting follows the same shape, so a result reads `TTL-3 PASS` and a failure is located by its kind before its number. Within PNG-1, the sub-checks run in letter order (PNG-1a … PNG-1i).

Not every check is automatable. Every PNG check except PNG-10 and PNG-11 is visual — the script under it prints the correct values for cross-reference rather than comparing the image — as are PNG-2's diagram direction and a few others that say so in their own text. Run the scripts; read the rest.

## Which checks use `rdflib`

A check that asks a question about **triples** parses with `rdflib`: every `TTL-n` check, and no other. Regex over Turtle reads documentation as data — it cannot tell an assertion from the same words inside an `rdfs:comment`, and `pod-category-templates.ttl`'s own `ctpl:UserDefinedTemplatePod` comment cites `?tc pod:category podcat:X` as prose, which the former regexes duly extracted as a category named `X` whose member shape was the sentence fragment `pshapes:ContactInfoShape — a Custom pod has no document type and no`. Harmless only by luck.

Every other kind **must not** use `rdflib`, because it asks about something that is not a graph and that parsing would normalize away. `YAML-9` is the clearest case — it hunts a non-string YAML sub-value, an entry that isn't a mapping, an extra sub-key and a repeated `(namespace, key, value)`, all of which synthesis would coerce, drop, or collapse into a set. `YAML-1` compares an id's zero-padding against its `### Graph NN` heading and `<a id=>` anchor, a serialization fact no graph retains. Converting either would make it strictly weaker.

`rdflib` is already required by `helpers/draw.py` and `helpers/validate.py`, so it adds nothing to install, and parsing every ontology and shapes file in the repo takes about 0.1s.

## Scaffolding checks

Many checks read the filesystem — the folders under `example/pod-spaces/`, the `*.databook.md` files in it, and the PNGs under `example/graphs/images/`. All of that is **development scaffolding**: Elepod persists no data in the user's filesystem at all (see [storage.md](storage.md)), and the on-disk layout exists only so that real pod content can be carried, validated and diagrammed before there is an app to hold it. Every `FS-n` check is a scaffolding check in that sense, along with `YAML-5` and `PNG-1a`: they keep this repo internally consistent and say nothing about how a running Elepod stores anything. The rest test content that survives unchanged whatever the app does.

## Renumbering

These checks were previously numbered in one flat sequence, `Check 1` … `Check 39`, with several numbers retired and left unused. That scheme is gone: identifiers are now kind-prefixed and start at 1 within each kind. The old flat numbers map as follows, and no longer appear anywhere:

Check 10 → `PNG-1` · Check 10a → `PNG-1a` · Check 10b → `PNG-1b` · Check 10c → `PNG-1c` · Check 10d → `PNG-1d` · Check 10e → `PNG-1e` · Check 10g → `PNG-1f` · Check 10h → `PNG-1g` · Check 10i → `PNG-1h` · Check 1 → `PNG-2` · Check 12 → `PNG-3` · Check 13 → `PNG-4` · Check 14 → `PNG-5` · Check 37 → `PNG-6` · Check 38 → `PNG-7` · Check 15 → `PNG-8` · Check 20 → `PNG-9` · Check 33 → `PNG-10` · Check 34 → `PNG-11` · Check 4 → `TTL-1` · Check 16 → `TTL-2` · Check 26 → `TTL-3` · Check 27 → `TTL-4` · Check 28 → `TTL-5` · Check 29 → `TTL-6` · Check 30 → `TTL-7` · Check 39 → `TTL-8` · Check 2 → `YAML-1` · Check 3 → `YAML-2` · Check 9 → `YAML-3` · Check 18 → `YAML-4` · Check 19 → `YAML-5` · Check 21 → `YAML-6` · Check 23 → `YAML-7` · Check 25 → `YAML-8` · Check 36 → `YAML-9` · Check 5 → `FS-1` · Check 6 → `FS-2` · Check 7 → `FS-3` · Check 8 → `FS-4` · Check 11 → `FS-5` · Check 35 → `FS-6`

Retired checks `17`, `22`, `24`, `31`, `32` and sub-check `10f` had already been removed under the old scheme and have no counterpart here. Under the kind-prefixed scheme a retired check keeps its identifier, marked **Retired** in place, so that no other check is renumbered: `PNG-1b` and `PNG-1e` are the two.

## PNG — diagram checks

These read a **PNG**: either its pixels, or the drawing itself compared by eye against the data it depicts. They are the largest group because most of this project's conventions are expressed in a diagram first. Most are visual — the script under each one prints the correct values for cross-reference rather than comparing the image automatically.


**PNG-1 — Example pod diagrams**: Each of the 17 pod diagrams in `example/images/` draws one persistent view as the desktop app would display it: a flat list of pod boxes, plus display-only elements the app generates from the pods' tags. None of those elements is a pod, and none is stored anywhere. The diagrams draw no nesting, and none should ever be added: pods are a flat set. Each pod box corresponds to a pod in `example/pod-spaces/`, the folder `example/pod-spaces/<Name>/` holding its one pod-databook, `<Name>.databook.md`. The box's bold black first line is the pod's name, mirrored in its pod-databook's `title:`. A pod box reads, top to bottom:

1. the pod's name, in bold black;
2. its category tags on one green line, each as `#<prefLabel>`, if it has any (PNG-1f);
3. its user tags as grey `#<tag>` text, if it has any (PNG-1f);
4. its `{NN}` pod number (PNG-1g).

A pod box never names its pod space. In an all-spaces view the space is shown by the space panel the box is drawn inside (PNG-1i), since from the UI's point of view the pod is *in* the space, not labeled with it.

The display-only elements are an italic two-line **view header** at the top left (`Pod space: <space name>`, then `View tags: #<tag>`), grey **space panels** in an all-spaces view, and green **group headers** (PNG-1i). A diagram may also draw a **relationship arrow**: a thin grey curved arrow between two graph shapes, labeled with the reading of the property it stands for (`friends-others.png`'s "daughter of" from Pebbles Flintstone's [117] to Fred Flintstone's [31]). It stands for one triple and must be traceable to it: the arrow starts at the shape of the graph whose content asserts the triple, and ends at a shape of a graph, in another pod, whose `pod:subject` or whose tool's `pod:formTopic` is the triple's object (here graph 117's `:Pebbles_Flintstone cco:ont00001858 :Fred_Flintstone`, ending at graph 31, whose subject is `:Fred_Flintstone`). Like a group header it is not a pod, and it is the diagram's picture of what the app shows as a [party link](app-behavior.md#party-links). Where a diagram and the DataBooks disagree, the DataBooks are authoritative: fix the diagram, unless the data is actually wrong. After any change to `example/pod-spaces/` DataBooks or to the 17 diagrams, verify all of the following:

- **PNG-1a — Every pod box has a pod DataBook**: Every pod box shown in any of the 17 diagrams must have a corresponding pod in `example/pod-spaces/` whose pod-databook's `title:` equals the box's name line verbatim. A green group header, a space panel or the view header is not a pod box and has no DataBook. Report any pod box with no DataBook rather than creating a pod to match it. PNG-10's `DIAGRAM` table records which pods each diagram draws, and its script reports any pod drawn in none, except those its `UNDRAWN_OK` set names: the *Things* pod (pod-11), which no view of Alice's needs, its graph 22 being documented in example.md instead.

- **PNG-1b — Retired.** It required every pod-databook other than an invisible root pod to appear as a box in some branch diagram. Pods do not nest, so there is no root pod and no branch to place a pod under; whether every pod is drawn somewhere is settled by the redraw itself (PNG-1).

- **PNG-1c — A pod box's graph shapes match its DataBook's `member`/`tool` links exactly, both in count and in type**: Shape, not fill, is what distinguishes a `pod:member` graph from a tool's own graph — a square for a tool graph, and for a `member` graph either a circle, when its subject is a human (`p:Person`), or an octagon, when its subject is an `s:Service`. Fill/outline color is a separate, independent fact showing only who claimed that graph — see PNG-8's legend and PNG-10. For the count and field checks below, circles and octagons both count as member shapes: the circle/octagon split is a further fact about *that member's own identity type*, orthogonal to which list the graph is filed in. For every pod box: (1) the total number of shapes attached to it (circles plus squares together) must equal the total number of that pod-databook's own `pod.member` entries plus the graphs nested under all its `pod.tool` entries — no more, no fewer; (2) every circle's own numbered label must correspond to a `pod.member` entry, and every square's own numbered label must correspond to one of a tool's own graphs — never the reverse. A pod's several tools are not distinguished by shape: every tool graph is a square regardless of which tool holds it. A small document icon for a pod file or attachment (e.g. `companies.png`'s "VC" credential icons in the PRIVO and Facenook boxes) is not a graph shape and is excluded from both counts; its fill follows PNG-10's signed-credential rule instead. This is a visual check (no automated image parsing), but the script below prints every pod's own member/tool graph numbers, split by field, for direct cross-reference against whichever diagram box is being checked — e.g. `pets.png`'s "Ginger" box shows one circle (`Self [36]`) and one square (`Ginger [37]`), matching `Ginger.databook.md`'s own one member (graph-36) and one tool graph (graph-37); its "Medical" box shows two circles (`Self [33]`, `Paula [57]`) and one square (`Ginger [32]`), matching `Medical.databook.md`'s two members (graph-33, graph-57) and one tool graph (graph-32). Run:

```python
import re, glob, yaml

def frontmatter(path):
    text = open(path, encoding='utf-8').read()
    m = re.match(r'^---\n(.*?)\n---', text, re.DOTALL)
    return yaml.safe_load(m.group(1)) if m else None

def local_names(entries):
    entries = entries if isinstance(entries, list) else ([entries] if entries else [])
    return [e['id'].rsplit('/', 1)[-1] for e in entries]

for path in sorted(glob.glob('example/pod-spaces/**/*.databook.md', recursive=True)):
    if 'under-development' in path.split('/'):
        continue
    fm = frontmatter(path)
    if not fm or fm.get('type') != 'pod-databook':
        continue
    pod_block = fm.get('pod', {}) or {}
    members = local_names(pod_block.get('member'))
    tools = pod_block.get('tool') or []
    tool_graphs = []
    for tool in (tools if isinstance(tools, list) else [tools]):
        tool_graphs += local_names(tool.get('graph'))
    print(f"{fm.get('title')!r:30} member(circle)={members}  tool(square)={tool_graphs}")
```

- **PNG-1d — Numbered graph circles/squares have matching embedded graphs**: Every numbered graph circle or square (e.g. `[10]`, `[17]`) shown in a diagram must correspond to a `pod.member` entry or a tool's own graph (equivalently, a `### Graph NN` body section) in some pod-databook under `example/pod-spaces/` whose id contains that number (e.g. `(10)`, `(17)`).

- **PNG-1e — Retired.** It matched each diagram's child arrows to folder nesting under `example/pod-spaces/`. Pods do not nest, and in `example/pod-spaces/` no pod folder sits inside another (FS-5), so there are no child links to match. The grey connectors the 17 diagrams draw join a group header to the pods listed under it (PNG-1i); they are display-only and say nothing about nesting.

- **PNG-1f — Green category-tag lines and grey user-tag text match the pod's tags**: Below the name, a pod box shows its own tags, with the hash the UI uses for a tag. The **category tags** share one green line, each written `#<prefLabel>` and separated by a space, in `pod.categoryTag` order, giving each concept's `skos:prefLabel`, from `pod-categories.ttl` or from a category extension's own file under `pod-category-ext/`, with every space inside it removed (README's [Tags](README.md#tags)). Apart from the removed spaces the label must match its concept's `skos:prefLabel` verbatim, case and punctuation included, no more and no fewer words, and never abbreviated: `#Home&Belongings`, never `#Home & Belongings` or `#Home`. A tag written with a space in it is an error, in a box, a group header or a view header alike. The line is shown even when the label equals the pod's own name: `groups.png`'s "Boston Hub Society" box shows `#BostonHubSociety`. No green line is drawn only for a pod with no category tags. The **user tags** follow in grey, each as `#<tag>`, likewise without spaces, one per `pod.userTag` value, and none for a pod with none: `pets.png`'s three boxes each show `#Ginger`, and `work.png`'s three each show `#Acme`. A box shows no implied (broader) tag. The broader concepts appear only as group headers (PNG-1i). This is a visual check. PNG-1i's script prints every pod's green and grey lines for cross-reference: for example, `home.png`'s "Paradise" box shows `#Homes` and its "Boston" box `#Homes #Former`, matching their tags `podcat:Homes` and, for Boston, `podcat:Former` as well, and `travel.png`'s "Kyoto Trip 2027" box shows `#Trips`.

- **PNG-1g — Black curly-brace `{NN}` label matches the pod's own `pod-<NN>` id**: Every pod box ends with a small black `{NN}` label in curly braces: the pod's own number. It sits on its own last line, or at the end of the last tag line (`#Ginger {41}`, `#Groups {27}`). It must equal the number in the pod-databook's own `id: http://www.example.org/elepod/pods/pod-<NN>` (see YAML-3), written without its zero padding. Group headers, space panels and the view header carry no `{NN}`, since they are not pods. Don't confuse this label with the `[NN]` labels on graph shapes (PNG-1d): those are graph numbers in square brackets on a circle, octagon or square, while this is the pod's own number in curly braces on the box itself. This is a visual check (no automated OCR), but the script below, and PNG-1i's, print every pod's actual `pod-<NN>` for cross-reference. For example, `friends-others.png`'s "Bob Johnson" box shows `{16}` and its "Fred Flintstone" box `{17}`; `sophia-1.png`'s "Sophia Walker" box shows `{12}`, `sophia-2.png`'s "Soccer Carpool" `{67}`, "Sophia's Health" `{13}`, "Jane Starostina" `{14}` and "Appointment" `{15}`; `pets.png`'s "Ginger" box shows `{41}`, "Medical" `{40}` and "Untitled-1" `{42}`; and `travel.png`'s "Kyoto Trip 2027" box shows `{47}` and "Hilton" `{52}`. Run:

```python
import glob, re

for path in sorted(glob.glob('example/pod-spaces/**/*.databook.md', recursive=True)):
    if 'under-development' in path.split('/'):
        continue
    text = open(path).read()
    m = re.search(r'^id:\s*http://www\.example\.org/elepod/pods/(pod-\d{2})', text, re.MULTILINE)
    if m:
        print(f'{m.group(1)}  {path}')
```

- **PNG-1h — Fill color matches real data**: Every pod box's **fill** is set by its category type, matching the legend's "Category tags" box. The type comes from the top concepts the pod's `pod:categoryTag` values reach, following `skos:broader` upward, and for a category extension's concept its single `skos:broadMatch` into the core taxonomy first. The fill is tan/Person when the tags reach `podcat:Person`, light blue/Organization when they reach `podcat:Organization`, pale yellow/Pet (`#FFF9BE` in the exported PNG, `#FFF9C4` in the OmniGraffle source, which exports to sRGB) when they reach `podcat:Pet`, and purple/None when the pod carries no category tag. A [qualifier](README.md#qualifier-categories) (a member of `podcat:Qualifiers`, such as `podcat:Former`) reaches no top concept and never sets the fill: a pod tagged only with qualifiers is purple. Every other tag a pod carries falls under its pod space's root (TTL-9), so no pod's tags reach more than one top concept, and there is no fill for that case at all. A pod's **name** is always bold black. These diagrams carry no green-name/black-name distinction, the category tags being shown on their own green line instead (PNG-1f). This is a visual check (no automated pixel/OCR comparison). Use PNG-9's script to compute the correct fill for every pod. For example, `friends-others.png`'s "Bob Johnson" and "Fred Flintstone" are tan (tag `podcat:FriendsOthers`), `work.png`'s "Alice Walker" is light blue (`podcat:Employees`, which reaches `podcat:Organization`, the root of the pod space for Acme it sits in) while its "Acme" is tan (`podcat:Work`), `groups.png`'s "Boston Hub Society" is tan (`bhscat:BostonHubSociety` reaches `podcat:Person` through its `skos:broadMatch` to `podcat:Groups`), and `pets.png`'s "Medical" and "Untitled-1" are pale yellow (`podcat:PetMedications` and `podcat:PetCareAndFeeding` reach `podcat:Pet`, the root of the Ginger space they sit in) while its "Ginger" is tan (`podcat:Pets`, under `podcat:Person`). Every example pod carries a category tag, so no example diagram box is expected to show purple fill.

- **PNG-1i — The view header, space panels and group headers match the pods' spaces and tags**: These elements are display-only, and none of them is a pod. Each diagram carries one view header, space panels only if it is an all-spaces view, and zero or more group headers.

  - **The view header** is italic, at the top left, and has two lines, naming the two things a persistent view stores (app-behavior.md's [Persistent Views](app-behavior.md#persistent-views)). The first, `Pod space: <space name>`, names the pod space the view is scoped to, by its `pod:spaceName`; the default space's is the user's own name, marked `(default)` — `Pod space: Alice Walker (default)` — so it cannot be mistaken for the *Alice Walker* pod, which sits in the Acme space. A view widened to every space reads `Pod space: all`, and only then are space panels drawn, since in a single-space view the view header already names the one space. Every pod box drawn must sit in the named space, unless the view is `all`. The second line, `View tags: #<tag>`, names the view's stored tag query, and every pod box drawn must match it. A pod matches when the tag is one of the pod's user tags (`#Ginger`, `#Sophia`, `#Acme`), when the tag is one of the pod's category tags, or when the tag is a concept one of its category tags reaches upward (`#Travel` matches `#Trips` and `#TravelProviders`; `#Groups` matches `#BostonHubSociety` through its `skos:broadMatch`).
  - **A space panel** appears only in an all-spaces view. It is a large grey rectangle (fill `#EBEBEB`, no border) labeled at its top left, in italic black, `Pod space: <space name>` — `Pod space: Alice Walker (default)` for the default space, marked as in the view header, then `Pod space: Paula Arnold`, `Pod space: Sophia Walker`, `Pod space: Acme`, `Pod space: Ginger`. Everything listed in that space, its group headers included, is drawn inside the panel. Each pod box sits inside the panel of the one space it sits in, and no other, so space panels partition the view, which group headers do not. Panels are stacked top to bottom with a small white gap between them, the default space first, then the others in name order, matching the space picker (app-behavior.md's [Pod Spaces](app-behavior.md#pod-spaces)). A space with no matching pod gets no panel. Inside a panel, the rules below apply exactly as in a single-space view.
  - **A group header** is a green `#<prefLabel>` with grey connectors to the pods listed under it. A pod's headers are, for each of its category tags, the broader concepts that tag reaches, outermost first, down to the tag's immediate broader concept. A pod with several category tags is listed once under each of its tags' header chains, so it can appear more than once in one view, each box identical. Its tags all fall under one root, its pod space's (TTL-9), so every chain starts beneath the same top concept. The top concept (`podcat:Person`, `podcat:Organization` or `podcat:Pet`) is never drawn as a header. A deeper header is drawn indented beneath the one above it: `sophia-2.png`'s `#Health&Wellness`, then `#Medical`, then `#MedicalProviders`, above Jane Starostina, while Appointment, tagged `#MedicalAppointments`, sits directly beneath `#Medical`. A header is never the category tag it is drawn for; that tag is on the box (PNG-1f). A [qualifier](README.md#qualifier-categories) (such as `podcat:Former`) is never a header and adds none: it sits under no concept, so it appears only on the box's green line, and the box is listed only under its other tags' header chains — `home.png`'s Boston box, tagged `#Homes #Former`, is listed under the `#Home&Belongings` header alone, exactly like Paradise, tagged only `#Homes`.
  - **Pods with no header** are those listed for a tag that sits directly under a top concept, or is one, and those which carry no tag. They are listed first, above every group header (inside their space panel, in an all-spaces view): `work.png`'s "Acme" (`#Work`, directly under Person), and `companies.png`'s "Facenook", "Google", "ATT" and "Arca" (`#Companies`, directly under Person).

  A header that stands for no concept the tag it is drawn for reaches, or a header skipped in the chain, is an error. So is a header that duplicates that tag, or a top concept drawn as a header. The script below prints, for every pod and each of its category tags, the header chain, the green category-tag line, its grey user-tags line, and its `{NN}`. Run:

```python
import glob, re, yaml

# Concept CURIE -> prefLabel, and -> the one concept it links upward to (its
# skos:broader, or an extension concept's skos:broadMatch), as in PNG-9.
NAME = r'([A-Za-z]+(?:\\\(org\\\))?)'
pattern = re.compile(
    r'(\w+):' + NAME + r' rdf:type skos:Concept\s*;\s*'
    r'skos:prefLabel "([^"]+)"@en\s*;\s*'
    r'(?:skos:(?:broader|broadMatch) (\w+):' + NAME + r'\s*;\s*)?'
)
unescape = lambda s: s.replace('\\(', '(').replace('\\)', ')')
labels, up = {}, {}
for path in ['pod-categories.ttl'] + sorted(glob.glob('pod-category-ext/*.ttl')):
    for m in pattern.finditer(open(path, encoding='utf-8').read()):
        curie = f'{m.group(1)}:{unescape(m.group(2))}'
        labels[curie] = m.group(3)
        if m.group(4):
            up[curie] = f'{m.group(4)}:{unescape(m.group(5))}'

TOPS = {'podcat:Person', 'podcat:Organization', 'podcat:Pet'}
# Qualifiers (podcat:Qualifiers' members) sit under no concept and draw no
# header of their own; they appear only on the box's green line.
QUAL = set(re.findall(r'skos:member (\w+:\w+)', open('pod-categories.ttl', encoding='utf-8').read()))

def headers(tag):
    """The group headers drawn above a pod: its tag's broader concepts, outermost
    first, stopping short of the top concept. None if the chain never reaches one."""
    chain, seen, c = [], set(), tag
    while c not in TOPS:
        if c in seen or c not in up:
            return None
        seen.add(c)
        c = up[c]
        if c not in TOPS:
            chain.append(labels.get(c, '???'))
    return list(reversed(chain))

def as_list(v):
    return v if isinstance(v, list) else ([v] if v else [])

def tagtext(text):
    """A tag as the UI writes it: a hash, then the text with every space removed."""
    return '#' + re.sub(r'\s+', '', text)

for path in sorted(glob.glob('example/pod-spaces/**/*.databook.md', recursive=True)):
    if 'under-development' in path.split('/'):
        continue
    text = open(path, encoding='utf-8').read()
    m = re.match(r'^---\n(.*?)\n---', text, re.DOTALL)
    fm = yaml.safe_load(m.group(1)) if m else None
    if not fm:
        continue
    pod_block = fm.get('pod', {}) or {}
    num = re.search(r'pod-0*(\d+)$', str(fm.get('id', '')))
    grey = ' '.join(tagtext(t) for t in as_list(pod_block.get('userTag'))) or '-'
    tags = as_list(pod_block.get('categoryTag'))
    # The box's one green line carries every tag; the box itself is drawn once
    # under each tag's header chain, so a multi-tag pod gets one row per tag.
    green = ' '.join(tagtext(labels.get(t, '???')) for t in tags) or '-'
    kinds = [t for t in tags if t not in QUAL]   # a qualifier draws no header
    for tag in kinds or [None]:
        hdr = headers(tag) if tag else []
        if hdr is None:
            print(f'UNRESOLVED: {path} has a category tag that reaches no top concept: {tag}')
            continue
        print(f'{fm.get("title"):35s} headers={" > ".join(tagtext(h) for h in hdr) or "-":40s} '
              f'green={green:26s} grey={grey:10s} {{{num.group(1) if num else "?"}}}')
```

The 17 diagrams are: `example/images/friends-others.png`, `example/images/sophia-1.png`, `example/images/sophia-2.png`, `example/images/work.png`, `example/images/scooterzone.png`, `example/images/companies.png`, `example/images/money.png`, `example/images/emergency.png`, `example/images/ids-legal.png`, `example/images/home.png`, `example/images/vehicles.png`, `example/images/medical.png`, `example/images/groups.png`, `example/images/pets.png`, `example/images/travel.png`, `example/images/thanksgiving.png`, `example/images/soccer-carpool.png`. There is no `health.png`: Sophia's health pods (Sophia's Health, Jane Starostina, Appointment) are drawn in `sophia-2.png`, under the view `#Sophia`. Seven diagrams are all-spaces views: `sophia-1.png` and `sophia-2.png` (`#Sophia`), one view drawn in two parts, and `work.png` (`#Acme`) and `pets.png` (`#Ginger`), each gathering a user tag whose pods sit in more than one space; `scooterzone.png` (`#ScooterZone`), a user-tag view left at all spaces whose two pods both sit in Alice's ScooterZone space; and two chosen because each shows what a category tag alone cannot: `vehicles.png` (`#Vehicles`) draws Alice's *RAV4* in her default space and *Honda*, her mother's car, in her space for Paula — two pods with the same tag, `podcat:Vehicles`, and the same Vehicle form, told apart only by the space panels they are drawn in; and `medical.png` (`#PrimaryCarePhysicians`) draws the three pods tagged Primary Care Physicians, *Marcus Bell* (Alice's own doctor, default space), *Ruth Alvarez* (Paula's, her space for Paula) and *Jane Starostina* (Sophia's, her space for Sophia). A pod may therefore be drawn in more than one diagram. Which pods each diagram draws is recorded in PNG-10's `DIAGRAM` table. A few boxes are worth noting for what they show:

- `companies.png`'s "Arca" (pod-50, `{50}`, graphs `[95]`/`[96]`/`[97]`) is Alice's pod backup provider and the first worked example of a `service:ArcaBackup` pod member. Its two circles are Alice (`[95]`) and the backup service itself (`[96]`, green/Other, claimed by `:Arca_Backup`, an agent service carrying `s:actsFor :Self` alongside its `s:providedBy :Arca`).
- `pets.png`'s "Medical" box (pod-40, graphs `[32]`/`[33]`/`[57]`) holds Ginger's medication content, and its "Untitled-1" box (pod-42, a pod Alice never named, graphs `[58]`/`[59]`/`[60]`) holds his day-to-day care instructions (`podcat:PetCareAndFeeding`).
- `vehicles.png`'s "RAV4" (pod-44, `{44}`, graphs `[62]`/`[63]`) is Alice's car, and its "Honda" (pod-55, `{55}`, graphs `[107]`/`[108]`) her mother Paula's.
- `travel.png`'s "Kyoto Trip 2027" (pod-47, `{47}`, graphs `[66]`/`[68]`/`[69]`/`[91]`) has two member circles ("Self" `[66]`, "Dave" `[68]`) and two tool-graph squares sharing one subject ("Kyoto" `[69]`/`[91]`, claimed by Self and Dave respectively). With one tool graph per member, it is the first worked example to reach `pod:formGraph`'s real upper bound (YAML-8).

**PNG-2 — Diagram ↔ files ↔ example.md coverage**: Every numbered graph circle in any of the 17 pod diagrams (`example/images/`) must have (a) a corresponding embedded graph section — a `pod.member` or `pod.tool[].graph` entry plus its `### Graph NN` body section — inside a pod-databook file under `example/pod-spaces/`, and (b) a row in one of the tables in the **Graphs** section of `example.md`. Conversely, every row in those tables must correspond to an embedded graph that actually exists — and to that alone: a row does **not** need a numbered circle in any diagram. The 17 diagrams are not required to draw every graph; every graph is documented — a row in `example.md`'s **Graphs** section and a PNG in `example/graphs/images/` (FS-2 and FS-3) — whether or not any diagram draws it. If a circle exists in a diagram but has no embedded graph or `example.md` row, report it rather than creating a graph to match: the DataBooks are authoritative (PNG-1).

**PNG-3 — `pod.ttl` matches `images/pod-ontology/pod.png`**: `Pod` carries one property arrow, `attachment` (to a `sources:SourceItem` box, drawn **0..N**, matching `pod:attachment`'s range — `other/sources.ttl`, referenced by name with no `owl:imports` — and its unbounded cardinality: the unclaimed files every member receives). A pod's claimed files are the `sources:SourceItem` individuals asserted in its graphs, which no property links, so no `file` arrow appears in `pod.png` or in `graph.png` (PNG-4). The two classification properties, `pod:category` and `pod:categoryTag`, both range over the classificatory `skos:Concept` (a concept in `podcat:PodCategoryScheme`, pod-categories.ttl, or in a category extension's own scheme); pods do not nest, so there is no tree-position class for either to be confused with. Both record what kind of thing a pod is, and neither needs `owl:imports pod-categories.ttl` (referenced by name only, mirroring `pod:creator`'s identical pattern). No `note` or `chat` arrow is drawn off `Pod`: the pod's note and chat are tools, `pod:Note` and `pod:Chat`, reached by `tool` and drawn in `tool.png` (PNG-7). The diagram does show two arrows off `SecretPod` with no counterpart in `pod.ttl` — a deliberate, accepted exception to 12a/12b below, README.md describing both concepts' intended semantics in its Documentation-only Properties section, and neither ever reified as a triple in any real graph: `metaNote` (to a placeholder box, `(note data object) 1..1` — each member's own secret note about the pod, in the note's format but never sent to another member) and `toolData` (to a placeholder box, `TBD 0..1` — data of the member's own about the pod's tools, not yet defined). `Pod` (abstract, blue) carries the one `attachment` arrow. `Pod` splits into two disjoint kinds (`owl:disjointWith` — a pod is always exactly one, never both): `TemplatePod` (abstract, blue, a reusable class-level template) carries `category` (to a `skos:Concept` box, **0..1** — the one concept the template is for, carried by every template except `ctpl:UserDefinedTemplatePod`, which carries none), `memberShape` (to a `sh:NodeShape` box, 0..N) and `declaresTool` (to a `pod:Tool` box, 0..N); `SharedPod` (concrete, black, an actual pod as every member holds it alike) carries `member` (to a `pod:MemberGraph` box, 1..N, no fixed upper bound), `tool` (to a `pod:Tool` box, **1..N** — every pod carries its note), `creator` (to a `p:Person` box, 1..1) and `owner` (to its own `p:Person` box, 1..N, no fixed upper bound — every arrow in this diagram carries its own target label, so `creator` and `owner` are drawn as two separate `p:Person` boxes rather than sharing one). `SharedPod` has one subclass, `SecretPod` (concrete, black, a member's own copy of the pod, which is how every pod a user holds is typed), drawn below it with a subclass arrow, carrying what that member alone holds: `connector` (to a `pod:Connector` box, 0..N — links to capabilities on the member's own device, never shared), `space` (to a `pod:PodSpace` box, **1..1**, which in turn carries `spaceRoot` (to a `skos:Concept` box, 1..1), `spaceName` (to an `xsd:string` box, 1..1) and `spaceSubject` (to an `xsd:anyURI` box, 0..1) — `pod.ttl`'s Pod Spaces section), and the three tag properties `categoryTag` (to a `skos:Concept` box, **0..N**), `userTag` (to an `xsd:string` box, 0..N) and `moduleTag` (to a `pod:ModuleTag` box, 0..N) — `pod.ttl`'s Pod Tags section — plus the documentation-only `metaNote` and `toolData` above. The three tag arrows and `space` hang off `SecretPod`, never off `Pod` or `SharedPod`: their domain is `pod:SecretPod` deliberately, since none of them is ever sent to another member and a `TemplatePod` seeds no tags. `category` and `categoryTag` hang off different boxes for the same reason: `category` names the one concept a template is for and never appears on a held pod, while `categoryTag` is a member's own classification of a pod, zero or more concepts. The three tags point at different kinds of target because they are different shapes: a category tag is a concept, a user tag is a bare literal, and a module tag is a value node. `ModuleTag` and the `Tool` hierarchy are **not** drawn in this diagram: each has its own, `images/pod-ontology/tag.png` (PNG-6) and `images/pod-ontology/tool.png` (PNG-7). Here they appear only as arrow targets — a `pod:ModuleTag` box off `moduleTag`, and a `pod:Tool` box off both `tool` and `declaresTool` — never as members of the `Pod` hierarchy, which neither has an `rdfs:subClassOf` relation to. There is no `shape` arrow off `SharedPod` or `SecretPod` at all — a pod stores no shape of its own; the `shape` property that does exist has domain `pod:Graph` and is drawn in `graph.png` (PNG-4) (each graph's own `pod:shape`, set from the template that supplied the graph, is the validation authority for that graph; there is no single template of a pod to derive a pod-level shape from, a pod carrying zero or more category tags) — and no pod-level `subject` arrow off either of them — there is no such property (a pod's own subject is derived from its tools' own `pod:formTopic` values, or failing those from `member`'s own `pod:subject` values, rather than stored on the pod itself; those two are real, surviving properties, scoped to `pod:Tool` and `pod:MemberGraph` rather than to a pod — see PNG-4). `TemplatePod` has no subclasses of its own, and no individual is ever typed both `TemplatePod` and `SharedPod` (and so never `SecretPod` either) — every template individual in `pod-category-templates.ttl` is typed solely `TemplatePod`. No arrow points from `Pod`, `TemplatePod`, `SharedPod` or `SecretPod` to any tree-position box at all — pods do not nest, and both classification arrows point to `skos:Concept`. This diagram is the ontology-level (not example-data) picture of `pod:Pod`'s structure — the member-composition hierarchy and its content-linking properties. A single "Key" box in the lower right carries three swatches, in this order — blue "Abstract", black "Concrete and visible", green "Concrete but hidden" — and the class-box colors track them exactly: blue is `pod:abstract true` in `pod.ttl` (`Pod` and `TemplatePod`, and nothing else here) and black is every remaining concrete class. The Key lists exactly the swatches this diagram actually uses — two here, since the one green ("concrete but hidden") class, `ModuleTag`, is drawn in `tag.png` instead. A concrete class may only be green where `pod.ttl` or `README.md` actually says the user never sees it; absent that, it is black. Unlike PNG-1 (example diagrams, where the diagram always wins), this check does not presume which side is authoritative when the two disagree — surface the discrepancy and ask:

- **12a** — the one arrow off `Pod`, `attachment`, has `rdfs:domain pod:Pod` and a `sources:SourceItem` target drawn 0..N (a stale `(file)` placeholder target, or a `file` arrow off `Pod`, is a discrepancy: a graph's files are the source items asserted in it, which no property links and no diagram draws). No other arrow may appear off `Pod` (no `note` or `chat` arrow may appear: both are tools; `metaNote` and `toolData` off `SecretPod` are the accepted exceptions — see above). Every arrow off `TemplatePod` (`category`, `memberShape`, `declaresTool`) has `rdfs:domain pod:TemplatePod`, every arrow off `SharedPod` (`creator`, `owner`, `member`, `tool`) has `rdfs:domain pod:SharedPod`, every arrow off `SecretPod` but `metaNote` and `toolData` (`connector`, `space`, `categoryTag`, `userTag`, `moduleTag`) has `rdfs:domain pod:SecretPod`, and every arrow off `PodSpace` (`spaceRoot`, `spaceName`, `spaceSubject`) has `rdfs:domain pod:PodSpace`. No arrow may appear off the `pod:Tool` or `pod:ModuleTag` target boxes here — those belong to PNG-7 and PNG-6. No `shape` arrow should appear off `SharedPod` or `SecretPod` at all — a pod stores no shape of its own, and `pod:shape`'s domain is `pod:Graph`, so it belongs in `graph.png` (PNG-4) (each graph carries its own; a pod stores none). No pod-level `subject` arrow should appear off either of them — that property doesn't exist (see PNG-3's own note above); `pod:subject` is real, but scoped to `pod:MemberGraph`, not to a pod (see PNG-4). Each arrow's target type in the diagram must match the property's `rdfs:range` — `member`'s is `pod:MemberGraph` and `formGraph`'s is `pod:FormGraph` — deliberately *different* classes, one per list, `tool`'s is `pod:Tool`, `connector`'s is `pod:Connector`, `declaresTool`'s is the union of the two (drawn as a `pod:Tool` box, or as two boxes), `creator`'s and `owner`'s are both `p:Person` (two separate arrows, each with its own target box — what must match is the range, not the box count), `categoryTag`'s is `skos:Concept`, `userTag`'s is `xsd:string` and `moduleTag`'s is `pod:ModuleTag` (three separate arrows, each 0..N — not one shared arrow, since a tag's kind is carried entirely by which property holds it, and no two share a target), `tagNamespace`'s, `tagKey`'s and `tagValue`'s are all `xsd:string` (three separate arrows, each 1..1), `category`'s is `skos:Concept` itself (value is a named category-concept individual, scoped via `skos:inScheme` to `podcat:PodCategoryScheme` or a category extension's own scheme — no class-value punning, since pod-categories.ttl's hierarchy is SKOS, not OWL classes), `memberShape`'s is `sh:NodeShape` (0..N, not 0..1). `formShape` does **not** appear in this diagram at all — its domain is `pod:Tool`, so it is drawn in `tool.png` (PNG-7).
- **12b** — every `pod:` property defined in `pod.ttl` appears as an arrow in the diagram, under the box matching its domain — `Pod`, `TemplatePod`, `SharedPod`, `SecretPod`, `Tool`, `Connector` (or one of its `Form`/`Calendar`/`Canvas`/`Contacts`/`Map`/`Browser`/`Location` subclasses), `Position` or `ModuleTag`, across this diagram and its companions `graph.png`, `tag.png` and `tool.png` (PNG-4, PNG-6, PNG-7), with `pod:livePosition`, which has no domain, drawn into `Position` in `tool.png` (catches new properties added to the ttl but never drawn, or drawn under the wrong box).
- **12c** — the class hierarchy `Pod` → `TemplatePod`/`SharedPod` (the two `owl:disjointWith` one another) and `SharedPod` → `SecretPod` shown in the diagram matches `pod.ttl`'s actual `rdfs:subClassOf` relationships (by class local name, not just position). No class hangs below `SecretPod`: a pod that carries a tool is not a different kind of pod, only one carrying `tool` values. `pod:Tool` takes no part in this hierarchy — it has no `rdfs:subClassOf` relation to `Pod` or to any of its kinds, so no subclass line may connect the two; a `SharedPod` *points at* tools via `pod:tool`, and a `TemplatePod` at declared ones via `pod:declaresTool`, but neither contains them as subclasses. `ModuleTag` likewise takes no part in this hierarchy: it is a value-node class `pod:moduleTag` points at, with no `rdfs:subClassOf` in `pod.ttl`, so no subclass line may connect it to `Pod` or to any of `Pod`'s kinds, and its green fill is a display fact about its instances rather than anything `pod:abstract` records.

**PNG-4 — `pod.ttl`'s graph-DataBook classes match `images/pod-ontology/graph.png`**: `pod:Graph`/`pod:CGraph`/`pod:MemberGraph`/`pod:FormGraph`/`pod:MapGraph` and their `shape`/`claimant`/`subject` annotation properties — the graph-DataBook classification vocabulary, defined in `pod.ttl` since a graph DataBook only ever exists to be linked from a pod — are diagrammed separately from `pod.ttl`'s member-composition hierarchy (PNG-3's `pod.png`), in this dedicated `graph.png`. The diagram shows five class boxes on three levels: `Graph` at the top, `CGraph` beneath it, and `CGraph`'s three leaves `MemberGraph`, `FormGraph` and `MapGraph` side by side. `Graph` shows only `shape` (targeting `sh:NodeShape` 0..N, matching `pod:shape`'s actual `rdfs:range`); `CGraph` (subClassOf `Graph`) shows only `claimant` (targeting `p:Person`/`o:Organization`/`s:Service` 1..1) — no `file` arrow, since a graph's files are the `sources:SourceItem` individuals asserted in its content rather than values of any property; `MemberGraph` (subClassOf `CGraph`) shows only `subject` (targeting `xsd:anyURI` 1..1), while `FormGraph` (subClassOf `CGraph`) shows no property arrow at all — its about-ness is the holding tool's own `formTopic`, drawn in `pod.png`; and `MapGraph` (subClassOf `CGraph`) shows no property arrow either, its live position always being its own claimant's (TTL-13). No `subject`, `about-by` or `topic` arrow appears anywhere — the two about-ness properties are spelled `subject` (on `pod:MemberGraph`) and `formTopic` (on `pod:Tool`) in `pod.ttl`, so a diagram edge labeled with the bare short form is stale and should be relabeled. No leaf subtype boxes appear below `MemberGraph`, `FormGraph` or `MapGraph` — none has subclasses. A "Key" box in the lower right carries two swatches, in this order — blue "Abstract", black "Concrete and visible" — and the class-label colors track them exactly: blue is `pod:abstract true` in `pod.ttl` (`Graph` and `CGraph`), black is every concrete class (`MemberGraph`, `FormGraph`, `MapGraph`). This is the same convention `pod.png` uses (PNG-3), minus its green "Concrete but hidden" swatch, which is correctly absent here since no class in this diagram is one the app hides from the user. This diagram is the ontology-level picture of `pod:Graph`'s structure.

The split between `MemberGraph` and `FormGraph` is the diagram's substantive claim, and it is a PDN-layer one: a `claimant` and a `subject` value always name a party holding a PDN node subject identity, whereas the `formTopic` standing above a `FormGraph` need not and routinely does not (a `pets:Pet`, a `vehicles:Vehicle`, an `identitydocuments:Passport`, a recipe, a poem). That is why the two are separate properties on separate `owl:disjointWith` classes rather than one property with a wider range. After any change to `pod.ttl`'s graph-DataBook terms or to this diagram, verify:

- **13a** — every property arrow shown off `Graph` in the diagram (`shape`) has a corresponding `pod:` property in `pod.ttl` with `rdfs:domain pod:Graph`, and its target type matches the property's `rdfs:range`.
- **13b** — the one arrow off `CGraph` (`claimant`) has `rdfs:domain pod:CGraph`, not `pod:MemberGraph`; its target in the diagram must match its actual `rdfs:range`, a union of `p:Person`/`o:Organization`/`service:Service`. A `file` arrow is a discrepancy: no `pod:file` property exists, a graph's files being the source items asserted in it. No `about-by` arrow should appear — `pod.ttl` defines no such property.
- **13c** — the one arrow off `MemberGraph` (`subject`) has `rdfs:domain pod:MemberGraph`, and its target must match its actual `rdfs:range`, any resource IRI (`xsd:anyURI`), not a Person/Organization union. `FormGraph` carries **no** about-ness arrow of its own: what a tool's graphs are about is the holding tool's single `formTopic`, drawn in `pod.png` (PNG-3) rather than here. `MapGraph` carries none either. No leaf may show another's arrow — the three are `owl:disjointWith`, and `shacl/pod-shacl.ttl`'s `:FormGraphShape` and `:MapGraphShape` each carry an `sh:maxCount 0` on `pod:subject` to enforce it.
- **13d** — every `pod:` property whose domain is one of these four classes, defined in `pod.ttl`, appears in the diagram under the correct box (catches new properties added to the ttl but never drawn, or drawn under the wrong box).
- **13e** — the hierarchy `Graph` → `CGraph` → `MemberGraph`/`FormGraph`/`MapGraph` shown in the diagram matches `pod.ttl`'s actual `rdfs:subClassOf` relationships by class local name, and the three leaves are pairwise `owl:disjointWith`. `Graph` and `CGraph` are both `pod:abstract true`; the three leaves are not.
- **13f** — the class-label colors match `pod.ttl`'s `pod:abstract` annotations: `Graph` and `CGraph` blue (both `pod:abstract true`), `MemberGraph`, `FormGraph` and `MapGraph` black (none carries it). The Key box lists exactly the swatches the diagram actually uses — two here, since nothing in this diagram is hidden from the user; do not paste `pod.png`'s third, green swatch in unless a hidden class is ever added.
- **13g** — no subclasses appear below `MemberGraph`, `FormGraph` or `MapGraph` — `pod.ttl` defines none for any of them. If any appear here or in `pod.ttl`, reconcile them. Check also that `pod:member`'s `rdfs:range` is `pod:MemberGraph`, `pod:formGraph`'s is `pod:FormGraph` and `pod:mapGraph`'s is `pod:MapGraph` (the ranges are what type a real graph, since nothing in a `pod.member` entry or a tool's own graph marks its own kind — see YAML-2).

**PNG-5 — `pod-categories.ttl` matches `images/pod-categories/pod-categories.png`**: This diagram is the picture of `pod-categories.ttl`'s SKOS concept scheme, not an OWL class hierarchy: `podcat:PodCategoryScheme` (a `skos:ConceptScheme` box) carries `hasTopConcept` arrows to `podcat:Person`/`podcat:Organization`/`podcat:Pet`, each a plain `skos:Concept` box (there is no `podcat:Category` class anywhere in the diagram — every box is an individual, not a class), each with representative narrower-concept examples reachable via `broader` arrows drawn concept → concept (Groups/Family/Work → Person; Suppliers/Employees → Organization; Health/Care & Feeding/Records → Pet). There is no `templatePod` arrow anywhere — `pod-categories.ttl` defines no such property; a templated concept's reusable content is found from `pod-category-templates.ttl`'s side instead (see PNG-3), not drawn on this diagram at all. No `Folder`/`CategoryDefined`/`UserDefined` boxes and no `child`/`pod`/`category`/`catType`/`label` arrows should appear anywhere. This diagram does not presume which side is authoritative when the two disagree — surface the discrepancy and ask. After any change to `pod-categories.ttl` or to this diagram, verify:

- **14a** — the only property arrows in the diagram are `hasTopConcept` (off `PodCategoryScheme`, to `Person`/`Organization`/`Pet`) and `broader` (off every other concept, to its own parent concept) — matching `pod-categories.ttl`'s actual `skos:hasTopConcept`/`skos:broader` triples — **plus the category-extension inset described in 14d**, which is the one part of this diagram not drawn from `pod-categories.ttl`. No `templatePod` arrow should appear anywhere — `pod-categories.ttl` defines no such property. No `catType`, `child`, `pod`, `category`, `label`, or `narrower` arrow should appear anywhere either — `pod-categories.ttl` asserts only `broader` (child → parent), never the inverse `narrower`, and defines none of the `Folder`/`CategoryDefined`/`UserDefined` classes such arrows would live on. No `memberShape`/`formShape` arrow should appear either — those are `pod.ttl` properties (see PNG-3), never `pod-categories.ttl` ones. There must be no `Canonical` box and no `copiedFrom` arrow anywhere — `pod-categories.ttl` defines neither.
- **14b** — every `skos:` property actually asserted in `pod-categories.ttl` (`hasTopConcept`, `broader`, `inScheme`, `topConceptOf`, `prefLabel`) appears as an arrow or label in the diagram, under the box matching its domain (catches a new relationship added to the ttl but never drawn). `pod-categories.ttl` defines no `podcat:` property of its own.
- **14c** — the concept structure shown in the diagram — `PodCategoryScheme` → `hasTopConcept` → `Person`/`Organization`/`Pet` → `broader`-linked narrower concepts — matches `pod-categories.ttl`'s actual `skos:hasTopConcept`/`skos:broader` triples (by concept local name, not just position), the 14d inset excepted. There is no class hierarchy to check — `pod-categories.ttl` defines no `owl:Class` other than the ontology header's implicit `owl:Ontology` typing, and no `Folder` hierarchy at all.

- **14d — the category-extension inset** — the diagram carries exactly one illustration of the [category extension](README.md#category-extensions) mechanism, and it is the only content here that does not come from `pod-categories.ttl`. It is **two boxes and two arrows**: an `ExtensionScheme` box (a `skos:ConceptScheme`, its label drawn italic and in parentheses as *(ExtensionScheme)* to mark it as a scheme published outside `pod-categories.ttl`, not a second core scheme) and an `ExtensionConcept` box (a `skos:Concept`), joined by a green `hasTopConcept` arrow scheme → concept, plus a **dashed purple `broadMatch` arrow** from `ExtensionConcept` to one core concept (`Groups`). The dashed line is load-bearing: solid means hierarchy within one scheme, dashed means a mapping between schemes, which is the whole SKOS distinction the mechanism rests on (see TTL-8). The labels must stay **generic placeholders** — never a real publisher's concept such as `bhscat:BostonHubSociety` — since this diagram is embedded in `README.md`, which carries theory only; the worked extension belongs in `example.md`. The two boxes follow the Key's own color rule exactly as the core tree does: `ExtensionScheme` is **blue** (Abstract — a `skos:ConceptScheme` is never shown to a user, which is why `PodCategoryScheme` is blue too), and `ExtensionConcept` is **black** (Visible to user — it is a category a pod is actually tagged with, the peer of `Groups`, which the `broadMatch` arrow points at). Getting these the same color as each other is the easy mistake: it makes a scheme and a concept read as one kind of thing. The Key carries a matching third arrow row, `broadMatch`, alongside `hasTopConcept` and `broader concept`. No other extension box, arrow, or scheme may appear: one inset is an illustration, several would be a second taxonomy.

**PNG-6 — `pod.ttl`'s `pod:ModuleTag` matches `images/pod-ontology/tag.png`**: The module-tag value node has its own diagram rather than sitting inside `pod.png`, since it takes no part in the `Pod` hierarchy at all. `ModuleTag` (concrete but hidden, green) is drawn as a standalone box carrying three arrows — `tagNamespace`, `tagKey` and `tagValue` — each to an `xsd:string` box at `1..1`:

- **37a** — each of the three arrows has `rdfs:domain pod:ModuleTag` and `rdfs:range xsd:string` in `pod.ttl`, and each is required exactly once (`shacl/pod-shacl.ttl`'s `:ModuleTagShape`, `sh:minCount 1`/`sh:maxCount 1`). No fourth arrow appears — `pod.ttl` defines no other property on this class.
- **37b** — `ModuleTag` is drawn green, the "concrete but hidden" swatch: it is concrete (no `pod:abstract` annotation in `pod.ttl`) and the app never displays its values to the user, nor matches them in the user's own tag search (see `pod:moduleTag`'s own comment). It carries no `rdfs:subClassOf`, so no subclass line may connect it to `Pod` or any of `Pod`'s kinds.
- **37c** — no `moduleTag` arrow is drawn *into* `ModuleTag` here; that arrow belongs to `SecretPod` in `pod.png` (PNG-3), which shows `pod:ModuleTag` only as a target box.

**PNG-7 — `pod.ttl`'s `pod:Tool` and `pod:Connector` hierarchies match `images/pod-ontology/tool.png`**: The tool and connector hierarchies have their own diagram for the same reason `tag.png` does — neither `pod:Tool` nor `pod:Connector` has an `rdfs:subClassOf` relation to `pod:Pod`, so neither is part of that hierarchy and both are only pointed at from it. Two hierarchies are drawn side by side: `Tool` (abstract, blue) with its six concrete children `Note`, `Chat`, `Form`, `Calendar`, `Canvas` and `Map` (all black) below it — the shared content tools — and `Connector` (abstract, blue) with its three concrete children `Contacts`, `Browser` and `Location` (black) — the per-member links to a capability on the member's own device. A `Position` box (black) beside them shows what a map graph holds:

- **38a** — **no arrow is drawn off `Tool` or `Connector`.** `pod.ttl` defines no property with `rdfs:domain pod:Tool` or `pod:Connector`: every tool-content property is scoped to the subclass it belongs to, `pod:Form` or `pod:Map`. An arrow drawn off either abstract class would assert of its other children something none of them has a data format for.
- **38b** — all three arrows hang off `Form`, each with `rdfs:domain pod:Form`: `formTopic` to an `xsd:anyURI` box at **1..1** (required exactly once on a live form tool — `shacl/pod-shacl.ttl`'s `:LiveToolShape`, conditioned on the class), `formGraph` to a `pod:FormGraph` box at **1..N**, and `formShape` to a `sh:NodeShape` box at 0..N. OWL/SHACL sets no maximum on `formGraph` — the real upper bound, one graph per pod member each with a distinct claimant, is YAML-8, not something this diagram draws.
- **38c** — four arrows hang off `Map`, each with `rdfs:domain pod:Map`: `mapGraph` to a `pod:MapGraph` box at **0..N**, `windowCalendar` to a `Calendar` box at 0..1, and `windowLead` and `windowLag` each to an `xsd:duration` box at 0..1 (present exactly when `windowCalendar` is — `:LiveToolShape`). `Position` carries three arrows: `geo:asWKT` to a `geo:wktLiteral` box at 1..1, `observedAt` to `xsd:dateTime` at 1..1 and `positionAccuracy` to `xsd:decimal` at 0..1; it is drawn as a subclass of `geo:Geometry`, and a `livePosition` arrow at 0..1 reaches a second `Position` box from a `p:Person` or `s:Service` box, the two kinds of member, since `pod:livePosition` has no `rdfs:domain`. `Note`, `Chat`, `Calendar`, `Canvas`, `Contacts`, `Browser` and `Location` carry no arrows: `pod.ttl` defines no property with any of them as its domain, and they inherit none.
- **38d** — the hierarchies `Tool` → `Note`/`Chat`/`Form`/`Calendar`/`Canvas`/`Map` and `Connector` → `Contacts`/`Browser`/`Location` match `pod.ttl`'s actual `rdfs:subClassOf` relationships by class local name, with no line connecting the two hierarchies. `Tool` and `Connector` are `owl:disjointWith` one another; the leaves within each are not (unlike `pod:MemberGraph`/`pod:FormGraph`, and unlike `pod:TemplatePod`/`pod:SharedPod`).
- **38e** — the class-label colors match `pod.ttl`'s `pod:abstract` annotations: `Tool` and `Connector` blue (`pod:abstract true`), the nine leaves and `Position` black (none carries it). The Key lists exactly the swatches this diagram uses — two here, since nothing in it is the green "concrete but hidden" case.
- **38f** — no `tool`, `connector` or `declaresTool` arrow is drawn *into* `Tool` or `Connector` here; those belong to `pod.png` (PNG-3), which shows `pod:Tool` and `pod:Connector` only as target boxes.

**PNG-8 — `images/representative-pods.png` matches example usage**: This diagram illustrates seven representative pods, drawn in the same pod-box style as the 17 example diagrams (PNG-1): a bold black name, the category tags as a green `#<prefLabel>` line (PNG-1f), and any user tags as grey `#<tag>` text. Unlike them, it is not a persistent view, so it carries no view header and no group headers, and its boxes carry no `{NN}` label, six of the seven being generic rather than real example pods.

Its legend is the same six titled boxes the 17 example diagrams carry, stacked in this order: "UI View", "Pod name", "Category tags", "Claimant", "Other", "Member Forms". The identical block appears in 17 diagrams, so a change to it has to be applied fifteen times by hand, the same fan-out PNG-11 warns about. Box by box:

- **UI View** holds a green `#Heading` with a grey connector, standing for a group header (PNG-1i). This diagram draws none; the box is kept so that all 15 legends stay identical.
- **Pod name** holds the three-line pod-box formula: bold black "Pod name", green "#Category tag(s)", grey "#User tag(s)".
- **Category tags** holds four fill-color swatches, labeled inside each swatch: "Person" (tan), "Org" (light blue), "Pet" (pale yellow) and "None" (purple/lavender), following PNG-1h's rule over the pod's category tags. There is no "Mix" swatch: a pod's tags all fall under its pod space's root (TTL-9), so none reaches more than one top concept. "None" is a pod carrying no `pod:categoryTag`, a display convention and not a class.
- **Claimant** holds two claim-fill swatches, a green "Other" (claimed by someone other than the self) and a dashed "Self" (claimed by the user). Claim fill is a two-state fact; there is no third "Delegate" fill (see PNG-10 and PNG-11).
- **Other** holds a document icon labeled "File", a pod file or attachment drawn in a pod box (filled green when it is a credential signed by its issuer, per PNG-10, and never counted as a graph shape, per PNG-1c), and a square labeled "Other Form", a form graph in a `pod:Form` tool (README's [Terminology](README.md#terminology)).
- **Member Forms** holds a circle labeled "Human" and an octagon labeled "Service", a member graph in the member form about a person or about a service.

`images/folder-mapping.png` is the one exception and keeps a single "key" box of its own. It draws folders rather than pods' graphs, so its key holds just the two folder swatches, "Folder that is a pod (category tag under Person)" and "Folder not associated with a pod" (see PNG-9).

**Shape**, not fill, is what distinguishes a `pod:member` graph from a tool's own graph: a square for a tool's graph, a circle for a member whose `pod:subject` is a `p:Person`, and an octagon for a member whose `pod:subject` is an `s:Service` of any kind. Fill is layered on independently and shows only who claimed that graph, so any shape can carry either fill. Every shape carries an explicit name label (e.g. "Bob", "Self", "BHS") baked into it, which is how a viewer learns who is involved; a pod box does not display its subject, which is derivable from its shapes (see README's Representative Pods section). Pod box borders are uniform: a pod's member count is never stored and is not drawn. The seven boxes, top to bottom:

  - `Medical Appointment`: tan/Person fill, green `#MedicalAppointments`. Two squares "Med. Appt mt.", one green/Other and one white/Self, both about the same topic, showing that a single topic can be claimed more than once: a tool holds one graph per member, capped at the pod's own member count (YAML-8), reached here at two. Plus two circles, "Self" (white) and "Bob" (green). Two members.
  - `Friends`: purple/None fill, no category tag and no user tag, so no tag line at all. Two circles: a green "Fred" and a white "Self" (the pod's required `member` entry, per YAML-6). No squares. Two members.
  - `Employee`: light-blue/Organization fill, green `#Employees` (`podcat:Employees`, which reaches `podcat:Organization`). One white "Self" circle, no squares. One member.
  - `Bob Johnson`: tan/Person fill, green `#Friends&Others`. Four circles, two white/Self and two green/Other, covering all four self/other combinations of `pod:subject` and `pod:claimant`. No squares. Two members.
  - `Boston Hub Society`: tan/Person fill, green `#BostonHubSociety`. The tag is an extension concept (`pod-category-ext/boston-hub-society.ttl`), and the tan fill applies because it reaches `podcat:Person` through its single `skos:broadMatch podcat:Groups`. One green square (BHS's own organization profile, held by a form tool), a white "Self" circle, a green "Bob" circle, and a green **octagon** "BHS" for the member whose `pod:subject` is `:BHS_Service`, an `s:ServiceProvider`, its claim attributed to the organization behind it. Illustrative, not a copy of the real pod-01. Three or more members.
  - `Ginger`: tan/Person fill, green `#Pets`, grey `#Ginger`, the diagram's one user tag. One white/Self square "Ginger" (the form tool's graph about the cat) and one white "Self" circle. One member.
  - `Kyoto Trip 2027`: tan/Person fill, green `#Trips`. The one box drawn from real example data, `pod-47`. Two circles, "Self" (white) and "Dave" (green), and two squares, both labeled "Kyoto" and both about `:Kyoto_Trip_2027`, one per claimant: white/Self (graph-69) and green/Other (graph-91). This is the diagram's worked example of a tool reaching its real upper bound of one graph per member (YAML-8). Two members.

  Each pod box shows no icon of any kind, no folder icon and no separate "note" or "chat" icon (a pod's note and chat are tools, `pod:Note` and `pod:Chat`, drawn in `tool.png` — PNG-7), just the filled box itself. Re-verify each box's circles and squares remain a valid illustration of the properties and cardinalities described in the Pod and Graph Ontology sections of `README.md` after any change to those properties.

**PNG-9 — a pod carries no category tag if and only if it is drawn with the Custom fill**: Every pod drawn in `images/folder-mapping.png`, `representative-pods.png` and the 17 example diagrams (PNG-1h) carries a **fill** set by its category type: tan/Person, light blue/Organization, pale yellow/Pet, or purple/None (Custom), from the top concept its `pod:categoryTag` values reach — always one, its pod space's root (TTL-9). The Custom case is the one this check pins down: a pod is drawn purple **exactly when** its pod-databook carries no `pod.categoryTag` value at all, the Custom category being identified by that absence and nothing else — a [qualifier](README.md#qualifier-categories) not counting, so a pod tagged only with qualifiers is Custom too. A pod carrying any category tag is never purple, and a pod carrying none is never anything else. In `folder-mapping.png` the fill sits on the folder icon itself. That diagram pictures the repo's development scaffolding rather than a pod as the app holds it, which is also why it draws a Pod DataBook file, unlike the 17 example diagrams. It draws `example/pod-spaces/` as a white folder holding the white space folder "Alice Walker (default)", which holds two sibling pod folders, "Bob Johnson" and "Fred Flintstone" (both tag `podcat:FriendsOthers`, so both tan). Fred Flintstone is expanded to show its DataBook, note file, its `_pod-files` folder (the pod marker, holding files A and B) and its `_attachment-files` folder (holding attachments C and D). Only a folder that is a pod carries fill at all: `pod-spaces`, the space folder, `_pod-files` and `_attachment-files` stay white, and the key names that distinction, the tan/white split being exactly the pod/not-a-pod test. Every folder name is black. The diagram carries no Custom or Organization pod, so its key lists the tan swatch, labeled "Folder that is a pod (category tag under Person)", and the white one, "Folder not associated with a pod", which names the pod/not-a-pod test. That is the rule for this diagram's key generally, matching PNG-3's for `pod.png`: the key lists exactly the swatches the drawing actually uses, so a swatch whose case is not drawn comes out rather than standing as an unexercised entry. This is a visual check (no automated pixel/OCR comparison), but the script below computes, for every real pod, its category tags and their labels, its category type, and the fill the rule calls for, for direct cross-reference against whichever diagram box or folder is being checked. It reports `UNRESOLVED` for a tag it cannot follow to `podcat:Person` or `podcat:Organization`, and `MIXED` for a pod whose tags reach both, which TTL-9 also flags. Run:

```python
import glob, re, yaml

# Concept CURIE -> prefLabel, and -> the one concept it links upward to: its
# skos:broader within a scheme, or for a category extension's concept its
# skos:broadMatch into the core taxonomy. Read from pod-categories.ttl and
# every category extension bundle, each concept's block being written
# prefLabel-first.
NAME = r'([A-Za-z]+(?:\\\(org\\\))?)'
pattern = re.compile(
    r'(\w+):' + NAME + r' rdf:type skos:Concept\s*;\s*'
    r'skos:prefLabel "([^"]+)"@en\s*;\s*'
    r'(?:skos:(?:broader|broadMatch) (\w+):' + NAME + r'\s*;\s*)?'
)
unescape = lambda s: s.replace('\\(', '(').replace('\\)', ')')
labels, up = {}, {}
for path in ['pod-categories.ttl'] + sorted(glob.glob('pod-category-ext/*.ttl')):
    for m in pattern.finditer(open(path, encoding='utf-8').read()):
        curie = f'{m.group(1)}:{unescape(m.group(2))}'
        labels[curie] = m.group(3)
        if m.group(4):
            up[curie] = f'{m.group(4)}:{unescape(m.group(5))}'

TOPS = {'podcat:Person': 'Person', 'podcat:Organization': 'Organization', 'podcat:Pet': 'Pet'}
# Qualifiers (podcat:Qualifiers' members) reach no top concept and never count
# as a category: a pod tagged only with qualifiers is Custom.
QUAL = set(re.findall(r'skos:member (\w+:\w+)', open('pod-categories.ttl', encoding='utf-8').read()))

def top_of(curie):
    seen = set()
    while curie not in TOPS:
        if curie in seen or curie not in up:
            return None
        seen.add(curie)
        curie = up[curie]
    return TOPS[curie]

FILL = {'Person': 'tan/Person', 'Organization': 'light-blue/Organization',
        'Pet': 'pale-yellow/Pet', 'Custom': 'purple/None'}

def as_list(v):
    return v if isinstance(v, list) else ([v] if v else [])

for path in sorted(glob.glob('example/pod-spaces/**/*.databook.md', recursive=True)):
    if 'under-development' in path.split('/'):
        continue
    text = open(path, encoding='utf-8').read()
    m = re.match(r'^---\n(.*?)\n---', text, re.DOTALL)
    fm = yaml.safe_load(m.group(1)) if m else None
    if not fm:
        continue
    pod_block = fm.get('pod', {}) or {}
    tags = as_list(pod_block.get('categoryTag'))   # zero or more per pod
    title = fm.get('title')
    kinds = [t for t in tags if t not in QUAL]
    tops = {top_of(t) for t in kinds}
    if None in tops:
        bad = [t for t in kinds if top_of(t) is None]
        print(f'UNRESOLVED: {path} has a category tag that reaches no top concept: {bad}')
        continue
    if len(tops) > 1:
        print(f'MIXED: {path} has tags under more than one top concept: {tags}')
        continue
    kind = tops.pop() if kinds else 'Custom'   # Custom: no category tag but qualifiers, and only then
    shown = ', '.join(tags) or '(none)'
    label = ' '.join('#' + re.sub(r'\s+', '', labels.get(t, '???')) for t in tags) or '-'
    print(f'{title:35s} tags={shown:50s} label={label:40s} fill={FILL[kind]}')
```

If a diagram box's fill doesn't match this script's output for the corresponding pod, update `pod.categoryTag` only if the *data* is actually wrong. Otherwise the box is what needs redrawing. No diagram colors a pod's name: every name is black, the category tags being shown on their own green line (PNG-1f), which the script's `label` column gives.

**PNG-10 — a graph shape's claim-fill color matches its graph's own `claimant`**: PNG-1c settles a pod box's graph *shapes* (a circle per `member` entry, a square per tool graph) and explicitly defers their **fill** to PNG-8's legend, as "a separate, independent fact showing who claimed that graph". PNG-1h then checks only the *pod box*'s own Person/Organization/Custom fill and its name-text color. So the claim-fill of the circles and squares themselves — the one color that encodes `pod:claimant` — was defined but verified nowhere, in any of the 17 diagrams. This check closes that gap. The rule, per PNG-8's legend, is a three-way partition of every drawn graph shape, decided entirely by that graph's own `claimant`:

- **outlined/unfilled (Self)** — `claimant: ":Self"`.
- **green (Other)** — every other claimant: another `p:Person`, an `o:Organization`, or any `service:Service`, whether it is an `s:AgentService` leaf or an `s:ServiceProvider`, and whether the graph is a `member` or a tool graph.

- **Signed credential files** — the one non-graph shape the rule covers. A credential kept as a pod file (a JSON file in the pod's `_pod-files` folder carrying an `issuer`, named by the `sources:fileName` of a source item asserted in one of the pod's graphs) or as an attachment (the same kind of file in `_attachment-files`) is drawn as a small document icon, filled green, since its issuer signed it and a signature is a claim, whichever graph's claimant holds it or whether none does. The script finds each file through the `sources:fileName` values in the DataBook's Turtle and counts one expected green shape per graph that names it, and finds each attachment in `_attachment-files` and counts one per attachment. A copied credential counts in each pod that holds a copy, since each copy is still the issuer's.

Claim fill is therefore a two-state fact — self or not-self — and nothing more. There is no third "Delegate" fill: a service's claims are green like any other non-self party's, and *who* a member is (human vs. service) is carried by the member shape instead, not by its color. That keeps the two facts orthogonal, so a shape's fill can be read without knowing anything about its claimant's type.

The palette values are exact, so this is mechanically checkable by sampling the PNGs directly rather than by eye. Only the two *filled* states can be counted — an unfilled Self shape is the same white as the page background — but that is enough for any single miscolor, since it always moves a shape between buckets and so changes a filled count. The one blind spot is a pair of offsetting errors inside the same diagram — one shape wrongly unfilled and another wrongly filled the same color — which leaves the totals intact; the counts are small enough that such a pair is worth a glance at the diagram when it is edited. (This is exactly how `companies.png`'s `Arca` `[96]` circle was caught: claimed by `:Arca_Backup`, it was drawn unfilled, leaving `companies.png` with 0 green shapes where the data calls for 1.) Legend swatches are excluded by area — a real circle or square is ~96×96px, a swatch far smaller. A region must also be roughly square (its shorter side at least 0.7 of its longer), since two callout lines meeting a pod box's edge can cut a shape-sized triangle out of a grey space panel; such a sliver is at most about 0.6, while graph shapes are 1.0 and file icons about 0.8. Proportion is used rather than how much of its bounding box a region fills, since the text inside a circle brings its fill down to about 0.6, as low as a triangle's. Each diagram is matched to its pods by the script's `DIAGRAM` table, which records, by pod name, the pods each of the 17 diagrams draws; `sophia-1.png` and `sophia-2.png` together draw one set of pods, so they are summed and compared jointly. The table follows the diagrams as drawn: when a diagram is redrawn, update its row. A pod in no row is reported as undrawn. Requires `pip install pillow`. Run:

```python
import re, glob, os, yaml
from collections import Counter
from PIL import Image

PAL = {(220, 250, 221): 'green', (235, 235, 235): 'gray'}
MIN_AREA = 2000   # a real graph shape is ~96x96px; legend swatches are far smaller
MAX_SIDE = 130    # nor larger: a grey space panel (#EBEBEB, PNG-1i) is no graph shape
MIN_ASPECT = 0.7  # and roughly square: shapes are ~96x96, file icons ~52x66 (0.79);
                  # a sliver of space panel cut off by callout lines is far flatter

def frontmatter(path):
    text = open(path, encoding='utf-8').read()
    m = re.match(r'^---\n(.*?)\n---', text, re.DOTALL)
    return (yaml.safe_load(m.group(1)) if m else None), text

def filled_shapes(path):
    """Count connected regions of each exact palette fill, ignoring legend swatches."""
    im = Image.open(path).convert('RGB')
    W, H = im.size
    px = im.load()
    seen = [[False] * H for _ in range(W)]
    counts = Counter()
    for x in range(W):
        for y in range(H):
            if seen[x][y] or PAL.get(px[x, y]) is None:
                continue
            colour = PAL[px[x, y]]
            stack, area, xs, ys = [(x, y)], 0, [x, x], [y, y]
            seen[x][y] = True
            while stack:
                a, b = stack.pop()
                area += 1
                xs = [min(xs[0], a), max(xs[1], a)]
                ys = [min(ys[0], b), max(ys[1], b)]
                for da, db in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    m, n = a + da, b + db
                    if 0 <= m < W and 0 <= n < H and not seen[m][n] and PAL.get(px[m, n]) == colour:
                        seen[m][n] = True
                        stack.append((m, n))
            w, h = xs[1] - xs[0] + 1, ys[1] - ys[0] + 1
            if area >= MIN_AREA and max(w, h) <= MAX_SIDE and min(w, h) / max(w, h) >= MIN_ASPECT:
                counts[colour] += 1
    return counts

# The pods each diagram draws, by pod name (its folder under example/pod-spaces/).
DIAGRAM = {
    'groups':      ['Boston Hub Society', 'Chestnut Hill Village Association'],
    'companies':   ['ATT', 'Arca', 'Facenook', 'Google', 'PRIVO'],
    'money':       ['Citibank'],
    'emergency':   ['Emergency'],
    'ids-legal':   ['Birth Certificate', 'Drivers License', 'Marriage License', 'Passport', 'SSN'],
    'home':        ['Boston', 'Paradise'],
    'pets':        ['Ginger', 'Medical', 'Untitled-1'],
    'vehicles':    ['Honda', 'RAV4'],
    'medical':     ['Jane Starostina', 'Marcus Bell', 'Ruth Alvarez'],
    'travel':      ['Hilton', 'Kyoto Trip 2027'],
    'work':        ['Acme', 'Alice Walker', 'Paula Arnold', 'Priya Shah', 'Raj Patel', 'Lena Ortiz', 'ScooterZone'],
    'scooterzone': ['RocketScooter', 'Sam Rivera'],
    'friends-others': ['Bob Johnson', 'Fred Flintstone', 'Pebbles Flintstone'],
    'sophia':      ['Jane Starostina', 'Appointment', "Sophia's Health", 'Sophia Walker', 'Soccer Carpool'],
    'thanksgiving': ['Thanksgiving 2027'],
    'soccer-carpool': ['Soccer Carpool'],
}
SPLIT = {'sophia': ['sophia-1', 'sophia-2']}  # pod sets drawn across more than one diagram
# Pods no diagram draws, deliberately: no persistent view of Alice's needs them.
# The Things pod's graphs 22 and 118 are documented in example.md's Possessions section.
UNDRAWN_OK = {'Things'}
DRAWN_IN = {}                                 # a pod may be drawn in several diagrams
for d, pods in DIAGRAM.items():
    for pod in pods:
        DRAWN_IN.setdefault(pod, []).append(d)

expected = Counter()
for f in glob.glob('example/pod-spaces/**/*.databook.md', recursive=True):
    if 'under-development' in f.split('/'):
        continue
    fmatter, _ = frontmatter(f)
    if not fmatter:
        continue
    pod = os.path.basename(os.path.dirname(f))
    branches = DRAWN_IN.get(pod)
    if not branches:
        if pod not in UNDRAWN_OK:
            print(f'UNDRAWN {f}: pod {pod!r} is in no row of DIAGRAM')
        continue
    pod_block = fmatter.get('pod', {}) or {}
    # Every graph the pod links: its pod.member entries, plus the graphs nested
    # under each pod.tool. A tool's graphs sit one level deeper than a member
    # entry (the tool states its own formTopic once, above them), so they have
    # to be walked into — they are drawn as squares and carry a claimant of
    # their own exactly as member circles do.
    entries = pod_block.get('member') or []
    entries = list(entries) if isinstance(entries, list) else [entries]
    tools = pod_block.get('tool') or []
    for t in (tools if isinstance(tools, list) else [tools]):
        if not isinstance(t, dict):
            continue
        gs = t.get('graph') or []
        entries += gs if isinstance(gs, list) else [gs]
    for e in entries:
        if not isinstance(e, dict):
            continue
        if e.get('claimant') == ':Self':
            continue                      # unfilled — indistinguishable from background
        for branch in branches:
            expected[(branch, 'green')] += 1
    # A signed credential file is drawn green too: its issuer signed it, whichever
    # graph's claimant holds it. One shape per graph that names it: each
    # sources:fileName in the Turtle sits in exactly one graph's block.
    att_dir = os.path.join(os.path.dirname(f), '_pod-files')
    for name in re.findall(r'sources:fileName\s+"([^"]+)"', open(f, encoding='utf-8').read()):
        try:
            import json
            if json.load(open(os.path.join(att_dir, name), encoding='utf-8')).get('issuer'):
                for branch in branches:
                    expected[(branch, 'green')] += 1
        except (OSError, ValueError, AttributeError):
            pass
    # An attachment is no graph's entry: a signed credential in _attachment-files
    # counts once, whichever pod holds it.
    opt_dir = os.path.join(os.path.dirname(f), '_attachment-files')
    if os.path.isdir(opt_dir):
        for name in sorted(os.listdir(opt_dir)):
            try:
                import json
                if json.load(open(os.path.join(opt_dir, name), encoding='utf-8')).get('issuer'):
                    for branch in branches:
                        expected[(branch, 'green')] += 1
            except (OSError, ValueError, AttributeError):
                pass

violations = 0
for branch in sorted(DIAGRAM):
    pngs = SPLIT.get(branch, [branch])
    actual = Counter()
    missing = [n for n in pngs if not os.path.exists(f'example/images/{n}.png')]
    if missing:
        violations += 1
        print(f'MISSING {", ".join(n + ".png" for n in missing)}: listed in DIAGRAM but not drawn yet')
        continue
    for name in pngs:
        actual += filled_shapes(f'example/images/{name}.png')
    for colour in ('green', 'gray'):
        if actual[colour] != expected[(branch, colour)]:
            violations += 1
            print(f'VIOLATION {"/".join(n + ".png" for n in pngs)}: '
                  f'{actual[colour]} {colour} shape(s) drawn, data calls for '
                  f'{expected[(branch, colour)]}')
print('Every diagram\'s claim-fill colors match their graphs\' own claimants.'
      if violations == 0 else f'{violations} violation(s) found.')
```

If a violation is found, the diagram is the authoritative side for *which pods and shapes exist* (PNG-1), but the DataBook is authoritative for *who claimed a graph* — a `claimant` is a fact about the data, not a drawing choice. So recolor the shape to match its graph's own `claimant` under the three-way rule above. A count that is short by one green usually means a non-`:Self`-claimed shape was left unfilled; a count long by one usually means a `:Self`-claimed shape was filled. The check reports counts rather than naming the offending shape, since matching a specific circle to a specific graph number would require reading the diagram's own `[NN]` labels; with per-diagram counts the candidates are few enough to spot by eye.

**PNG-11 — no diagram still carries the retired "Delegate" legend swatch**: The retired swatch's gray, `#EBEBEB`, is also the fill of the space panels in an all-spaces view (PNG-1i), so this check scans only the legend column, and PNG-10 counts a gray region only when it is the size of a graph shape. The 17 example diagrams plus `images/representative-pods.png` each carry their own copy of the legend, so a change to it has to be applied sixteen times by hand. (`images/folder-mapping.png` is also scanned below, but carries a key of its own, two folder swatches, rather than this legend.) That legend is six titled boxes, "UI View", "Pod name", "Category tags", "Claimant", "Other" and "Member Forms" (see PNG-8 for the full box-by-box contents). The ones that matter here are **Claimant**, holding two claim-fill swatches (green "Other", dashed "Self"), **Other**, holding the "File" document icon and the square "Other Form", and **Member Forms**, holding a circle "Human" and an octagon "Service"; it no longer holds the gray "Delegate" swatch that a third claim-fill state once needed (see PNG-8 and PNG-10 — claim fill is now a two-state self/not-self fact, and a member's identity type is carried by shape instead). A diagram left on the older key is mechanically detectable, because that swatch is the only place a filled `(235, 235, 235)` block of any size appears: the current legend has no gray fill, its grey `#User tag(s)` text and `#Heading` connector being a darker grey and thin, and the incidental `(235, 235, 235)` in these PNGs is antialiasing a few dozen pixels in size, far below the threshold below. This catches the stale-legend case that PNG-10 cannot — PNG-10 compares fills against the DataBooks and so passes happily on a diagram whose *shapes* are all correct but whose *legend* still advertises a retired state. Requires `pip install pillow`. Run:

```python
from PIL import Image
import os

GRAY = (235, 235, 235)      # the retired "Delegate" swatch fill
MIN_AREA = 200              # far above antialiasing, far below a real swatch (~1150px)
LEGEND_X = 1420             # the legend column; a grey space panel left of it is not the swatch

KEYED = ['example/images/' + n + '.png' for n in
         ('friends-others', 'sophia-1', 'sophia-2', 'work', 'companies', 'money', 'emergency', 'ids-legal',
          'home', 'vehicles', 'groups', 'pets', 'travel')] + \
        ['images/representative-pods.png', 'images/folder-mapping.png']

def gray_blocks(path):
    im = Image.open(path).convert('RGB')
    W, H = im.size
    px = im.load()
    seen = [[False] * H for _ in range(W)]
    found = []
    for x in range(W):
        for y in range(H):
            if seen[x][y] or px[x, y] != GRAY or x < LEGEND_X:
                continue
            stack, area, xs, ys = [(x, y)], 0, [], []
            seen[x][y] = True
            while stack:
                a, b = stack.pop()
                area += 1
                xs.append(a)
                ys.append(b)
                for da, db in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    m, n = a + da, b + db
                    if 0 <= m < W and 0 <= n < H and not seen[m][n] and px[m, n] == GRAY:
                        seen[m][n] = True
                        stack.append((m, n))
            if area >= MIN_AREA:
                found.append((area, min(xs), min(ys), max(xs) - min(xs) + 1, max(ys) - min(ys) + 1))
    return found

violations = 0
for path in KEYED:
    if not os.path.exists(path):
        violations += 1
        print(f'VIOLATION {path}: keyed diagram missing from disk')
        continue
    blocks = gray_blocks(path)
    if blocks:
        violations += 1
        where = ', '.join(f'{a}px {w}x{h} at ({x},{y})' for a, x, y, w, h in blocks)
        print(f'VIOLATION {path}: gray {GRAY} region(s) present — {where}')
print('No diagram carries the retired Delegate swatch.' if violations == 0
      else f'{violations} violation(s) found.')
```

If a violation is found, the diagram is still on an older legend and needs it replaced with the current six-box block (PNG-8): drop the gray "Delegate" swatch, and make sure the square swatch sits in the "Other" box labeled "Other Form" while the "Member Forms" box's shape swatches read "Human" (circle) and "Service" (octagon) rather than a single "Member" circle. A gray region far from the legend column is the other possibility — a graph shape still filled with the retired Delegate color, which PNG-10 will also flag as a count mismatch. Note the limit: this detects the *absence* of the retired swatch, not the *presence* of the correct new one, since reading swatch labels and telling a circle from an octagon would need text and shape recognition rather than exact-color sampling. The circle/octagon distinction stays a visual check for the same reason (see PNG-1c).

## TTL — triple checks

These read a `.ttl` file and ask a question about **triples**, so every one parses with `rdflib` rather than regex. See [Which checks use `rdflib`](#which-checks-use-rdflib) above for why that matters and why no other kind may follow suit.


**TTL-1 — No orphan Persons**: Every `persona:Person` individual other than `:Self` must be reachable via `BFO_0000115` (has member part) from a Social Network individual linked to another `persona:Person` via `persona:hasSocialNetwork`. `:Self` is always the root and needs no incoming link. Since graphs are embedded graph sections across every pod-databook under `example/pod-spaces/**`, this check's scope is the merged whole-example dump (example.md's "Merged whole-example dump"), which spans every embedded graph. **Exception**: a `persona:Person` referenced only via a professional/service-designation property (`med:hasPrimaryCarePhysician` and `med:withProvider`) rather than social-network membership is exempt — it represents a service relationship (e.g. a physician), not a social connection, so it has no social network to be reachable from. Example: `:Jane_Starostina`, Sophia Walker's primary care physician — introduced as a `persona:Person` in graph #25 and reached from graph #26 by that property, through the confirmed `mention:PersonMention` it takes. A `persona:Person` that itself carries a professional property is exempt for the same reason — `persona:specialty`, which only the Primary Care Physician form records, is the only one so far. Example: `:Marcus_Bell` and `:Ruth_Alvarez`, Alice's and her mother's primary care physicians, each introduced in a form graph of its own (graphs #110 and #112) that no appointment record yet points at. The exempting properties are listed in `DESIGNATION` and `PROFESSIONAL` in the script below, and those lists are the whole of what keeps the exemption honest: a property minted later and left out of it will surface its subject as an orphan, which is the intended failure rather than a false positive. Run:

```python
import subprocess, sys
import rdflib

EX = rdflib.Namespace('http://www.example.org/elepod#')
PER  = rdflib.URIRef('http://mee.foundation/ontologies/persona#Person')
SN   = rdflib.URIRef('http://mee.foundation/ontologies/persona#hasSocialNetwork')
PART = rdflib.URIRef('http://purl.obolibrary.org/obo/BFO_0000115')

# Professional/service-designation properties: a Person reached ONLY through one
# of these is exempt (see the Exception above). Add to this list when a new such
# property is minted -- that is the whole of what keeps the exemption honest.
DESIGNATION = [
    rdflib.URIRef('http://mee.foundation/ontologies/medical#hasPrimaryCarePhysician'),
    rdflib.URIRef('http://mee.foundation/ontologies/medical#withProvider'),
]
# A designation may name its person through a mention: the person a confirmed
# mention links to is reached by the designation all the same.
MENTION_PERSON = rdflib.URIRef('http://mee.foundation/ontologies/mention#person')
# Professional properties a Person carries itself: a Person that carries one is
# exempt too, being recorded as a professional rather than a social connection.
PROFESSIONAL = [
    rdflib.URIRef('http://mee.foundation/ontologies/persona#specialty'),
]

dump = subprocess.run([sys.executable, 'helpers/extract-all.py'],
                      capture_output=True, text=True, check=True).stdout
g = rdflib.Graph(); g.parse(data=dump, format='turtle')

name    = lambda u: str(u).split('#')[-1]
persons = {s for s in g.subjects(rdflib.RDF.type, PER)}
reached = {m for p in persons for n in g.objects(p, SN) for m in g.objects(n, PART)}
designated = {o for prop in DESIGNATION for o in g.objects(None, prop)}
designated |= {p for m in designated for p in g.objects(m, MENTION_PERSON)}
exempt  = (designated
           | {s for prop in PROFESSIONAL for s in g.subjects(prop, None)})

orphans = sorted(name(p) for p in persons - reached - exempt - {EX.Self})
if orphans:
    print(f"ORPHAN Person(s), in no social network: {', '.join(orphans)}")
    print("  Fix: add each to a Social Network individual via BFO_0000115 in the graph")
    print("  that introduces them, or -- if the reference is a service relationship --")
    print("  add its designation property to DESIGNATION above.")
else:
    print(f"No orphan Persons: {len(persons)} persona:Person individuals, "
          f"{len(exempt)} exempt as professionals.")
```

This is the one check script that uses `rdflib` rather than regex/YAML parsing like the rest: the question is genuine graph reachability over a merged dump whose `BFO_0000115` values are written as multi-object lists, which a regex would read wrong. `rdflib` is already a dependency of `helpers/draw.py` and `helpers/validate.py`, so this adds nothing new to install.

**TTL-2 — IRI roots: `mee.foundation/ontologies` for foundational files, `www.example.org` for example data**: Every foundational ontology and SHACL shapes file — `persona.ttl`, `pod.ttl`, `pod-categories.ttl`, `pod-category-templates.ttl`, `organization.ttl`, `service.ttl`, every `*-shacl.ttl` companion (each living in a `shacl/` subfolder directly below the ontology file it validates — the foundational ones under the repo-root `shacl/`, each `other/*.ttl` peer ontology's own under `other/shacl/`, one recursive glob covers all of them), and every `other/*.ttl` peer ontology (`other/pets.ttl`, `other/vehicles.ttl`, `other/identity-documents.ttl`, globbed the same way) — must declare its `owl:Ontology` IRI under `http://mee.foundation/ontologies/`. There is no separate canonical category/pod DataBook tree to check — the canonical tree's IRI roots are covered by `pod-categories.ttl`/`pod-category-templates.ttl` themselves. Every DataBook under `example/pod-spaces/` (excluding `under-development/`) represents Alice's own example instance data, so both its own `id:` and every `pod.member[]`/`pod.tool[].graph[].id` value it carries must be grounded under `http://www.example.org/` — `https://` is deliberately rejected here, not just accepted alongside it, since every identifier in the example data (pod ids and graph ids alike) was standardized on the plain `http://` scheme for consistency; a stray `https://` is exactly the kind of drift this check exists to catch. Run:

```python
import os, re, glob, yaml
import rdflib

FOUNDATIONAL_TTL = [
    'persona.ttl', 'pod.ttl', 'pod-categories.ttl', 'pod-category-templates.ttl',
    'organization.ttl', 'service.ttl',
] + sorted(glob.glob('**/shacl/*.ttl', recursive=True)) + sorted(glob.glob('other/*.ttl')) \
  + sorted(glob.glob('persona-ext/*.ttl')) + sorted(glob.glob('pod-category-ext/*.ttl'))
# Every *-shacl.ttl companion lives in a shacl/ subfolder directly below the
# ontology file it validates, so the recursive **/shacl/*.ttl glob covers all of
# them, present and future, with no need to list each by name.

errors = 0
for path in FOUNDATIONAL_TTL:
    if not os.path.exists(path):
        continue
    g = rdflib.Graph(); g.parse(path, format='turtle')
    iris = [s for s in g.subjects(rdflib.RDF.type, rdflib.OWL.Ontology)]
    if not iris:
        print(f'NO owl:Ontology IRI FOUND: {path}')
        errors += 1
        continue
    for iri in iris:
        if not str(iri).startswith('http://mee.foundation/ontologies/'):
            print(f'WRONG ROOT (expected mee.foundation): {path} -> {iri}')
            errors += 1

def frontmatter(path):
    text = open(path, encoding='utf-8').read()
    m = re.match(r'^---\n(.*?)\n---', text, re.DOTALL)
    return yaml.safe_load(m.group(1)) if m else None

def as_list(v):
    return [] if v is None else (v if isinstance(v, list) else [v])

def check_pod_tree_id_roots(pattern, expected_prefixes):
    global errors
    for path in sorted(glob.glob(pattern, recursive=True)):
        if 'under-development' in path.split(os.sep):
            continue
        fm = frontmatter(path)
        if not fm:
            continue
        iri = fm.get('id')
        if iri and not any(str(iri).startswith(p) for p in expected_prefixes):
            print(f'WRONG ID ROOT: {path} -> {iri}')
            errors += 1
        pod_block = fm.get('pod') or {}
        entries = [e for e in as_list(pod_block.get('member')) if isinstance(e, dict)]
        for tool in as_list(pod_block.get('tool')):          # a tool's own graph ids
            if isinstance(tool, dict):                # live one level down, in
                entries += [g for g in as_list(tool.get('graph'))  # its own
                            if isinstance(g, dict)]   # graph list.
        for graph in entries:
            tid = graph.get('id')
            if tid and not any(str(tid).startswith(p) for p in expected_prefixes):
                print(f'WRONG GRAPH ID ROOT: {path} -> {tid}')
                errors += 1

check_pod_tree_id_roots('example/pod-spaces/**/*.databook.md', ['http://www.example.org/'])

print('OK — no IRI-root violations found.' if errors == 0 else f'{errors} violation(s) found.')
```

If a violation is found, rename the offending file's `owl:Ontology`/`id:` IRI to the correct root, and update every catalog entry and cross-reference that pointed at the old IRI to match (see FS-1's validation commands, which also hardcode these IRIs).

**TTL-3 — `pod:shape`'s declared shape must resolve to an `rdf:type` actually asserted in the graph's own embedded Turtle body**: `pod:shape` (`pod.ttl`) is a real `owl:AnnotationProperty` (domain `pod:Graph`, range `sh:NodeShape`, cardinality 0..N), synthesized into RDF from each `pod.member[]`/`pod.tool[].graph[].shape` YAML value by `helpers/yaml-to-rdf.py`. But SHACL validation of a templated graph never actually reads this synthesized triple — each per-template shape (e.g. `:PassportShape`) fires purely via its own `sh:targetClass`, matching whatever `rdf:type` is asserted directly in the graph's body (e.g. `:Alice_US_Passport rdf:type identitydocuments:Passport`), completely independent of `shape:`. So nothing else cross-checks that a graph's declared `shape:` shape's own `sh:targetClass` actually names a class asserted on an individual in its own body — a typo'd or stale `shape:` value would go undetected, silently decoupled from what SHACL is actually validating. This is not itself an OWL/SHACL-expressible constraint (same reasoning as YAML-4/YAML-6/YAML-7/YAML-8 — it requires dereferencing the graph's own embedded Turtle content, not just its YAML frontmatter), so it's checked here instead. For every pod-databook under `example/pod-spaces/` (excluding `under-development/`) with a `pod.member[]`/`pod.tool[].graph[].shape` value, resolve that shape CURIE to its own `sh:targetClass` (scanning `shacl/persona-shacl.ttl`/`shacl/contactinfo-shacl.ttl` and every `other/shacl/`, `persona-ext/shacl/`, and `pod-category-ext/shacl/` shapes file for the matching shape — the recursive `**/shacl/*.ttl` glob TTL-2 already describes, and the same scan TTL-4 runs), then verify that same graph's own embedded Turtle body asserts `rdf:type` (directly, on some individual) to that resolved class. **Exempt**: `pshapes:ContactInfoShape` and `bhsshapes:MemberShape` — per `helpers/validate.py`'s own module docstring, these are the broad, class-wide shapes (`sh:targetClass persona:Person`) that `helpers/validate.py` re-targets, at actual validation time, at only the *substantive* `persona:Person` individual(s) present in a graph, precisely because it's legitimate for a `pod:member`-list graph (required to carry this shape unconditionally, per TTL-7) to contain none at all — e.g. graph-01 (`Boston Hub Society.databook.md`, whose member shape is `bhsshapes:MemberShape` rather than `ContactInfoShape` — the exemption covers both for exactly the same reason) is the society's own member stub, typing `:BHS_Service` as `service:ServiceProvider` and `:BHS` as `o:Organization`, never `persona:Person`; graph-27 (`Citibank.databook.md`) is the bank's own member stub, carrying its name, website, and institutional self-description, typing `:Citibank_Service`/`:Citibank` the same way; and graph-96 (`Arca.databook.md`) is a backup service's own member stub, typing `:Arca_Backup` as `service:ArcaBackup` and `:Arca` as `o:Organization` — both correctly, vacuously satisfy `ContactInfoShape` in real SHACL validation with zero `persona:Person` individuals present. Every other shape (e.g. `idocshapes:PassportShape`, `bankingshapes:DebitCardShape`) targets a narrow, specific document/account class that a declaring graph always does instantiate for real (e.g. the real Citibank debit-card graph asserts `rdf:type cco:ent00000051` directly, alongside `banking:DebitCard`), so no other exemption is needed. Run:

```python
import yaml, glob, sys
import rdflib
sys.path.insert(0, 'helpers')
from databook_graphs import as_list, split_frontmatter, extract_graph_block

SH = rdflib.Namespace('http://www.w3.org/ns/shacl#')

def read(path):
    return open(path, encoding='utf-8').read()

# --- shape CURIE -> sh:targetClass, scanned across every file that can define a
# shape under a given prefix. The prefix is the CURIE the *consumer* uses (the
# one pod-category-templates.ttl and the YAML write); a shapes file names its own shapes
# under a bare ':' base, so it cannot supply that prefix itself.
SHAPES_FILES = {
    'pshapes': ['shacl/persona-shacl.ttl', 'shacl/contactinfo-shacl.ttl'],
    'petshapes': ['other/shacl/pets-shacl.ttl'],
    'vehicleshapes': ['other/shacl/vehicles-shacl.ttl'],
    'idocshapes': ['other/shacl/identity-documents-shacl.ttl'],
    'medshapes': ['other/shacl/medical-shacl.ttl'],
    'sashapes': ['other/shacl/service-accounts-shacl.ttl'],
    'bankingshapes': ['other/shacl/banking-shacl.ttl'],
    'residenceshapes': ['other/shacl/residences-shacl.ttl'],
    'itineraryshapes': ['other/shacl/itineraries-shacl.ttl'],
    'oshapes': ['shacl/organization-shacl.ttl'],
    'educationshapes': ['other/shacl/education-shacl.ttl'],
    'marriageshapes': ['other/shacl/marriages-shacl.ttl'],
    'emergencyshapes': ['other/shacl/emergency-shacl.ttl'],
    'dpshapes': ['persona-ext/shacl/directory-profile-shacl.ttl'],
    'bhsshapes': ['pod-category-ext/shacl/boston-hub-society-shacl.ttl'],
}
target_class, target_curie = {}, {}
for prefix, paths in SHAPES_FILES.items():
    for path in paths:
        g = rdflib.Graph(); g.parse(path, format='turtle')
        for s, _, o in g.triples((None, SH.targetClass, None)):
            key = f"{prefix}:{str(s).split('#')[-1]}"
            target_class[key] = o                                  # full IRI, for comparison
            target_curie[key] = g.namespace_manager.normalizeUri(o)  # CURIE, for messages

def load(path):
    fm_text, _, body = split_frontmatter(read(path))
    return yaml.safe_load(fm_text), body

violations = 0
for f in sorted(glob.glob('example/pod-spaces/**/*.databook.md', recursive=True)):
    if 'under-development' in f.split('/'):
        continue
    fm, body = load(f)
    if not fm:
        continue
    pod_block = fm.get('pod') or {}
    graphs = as_list(pod_block.get('member'))
    for tool in as_list(pod_block.get('tool')):
        graphs += as_list(tool.get('graph')) if isinstance(tool, dict) else []
    for g_entry in graphs:
        if not isinstance(g_entry, dict) or not g_entry.get('shape'):
            continue
        gid = g_entry['id']
        types = None   # rdf:type objects asserted in this graph's own block
        for shape in as_list(g_entry['shape']):
            # Broad, vacuously-satisfiable shape exemption — see prose above.
            # Both target persona:Person class-wide, so helpers/validate.py
            # re-targets them at substantive persona:Person individuals only,
            # and a member graph containing none (a society's or bank's own
            # member stub) conforms with nothing to check.
            if shape in ('pshapes:ContactInfoShape', 'bhsshapes:MemberShape'):
                continue
            resolved = target_class.get(shape)
            if resolved is None:
                violations += 1
                print(f"VIOLATION {f}: graph {gid} declares shape {shape!r}, no sh:targetClass found for it")
                continue
            if types is None:
                block = extract_graph_block(body, f"{gid}#graph")
                if block is None:
                    print(f'VIOLATION {f}: no turtle block found for {gid} (declares shape {shape!r})')
                    violations += 1
                    break
                # Each graph is self-contained, so its own block parses alone.
                gg = rdflib.Graph(); gg.parse(data='\n'.join(block), format='turtle')
                types = set(gg.objects(None, rdflib.RDF.type))
            if resolved not in types:
                violations += 1
                print(f"VIOLATION {f}: graph {gid} declares shape {shape!r} (resolves to "
                      f"{target_curie[shape]!r}) but no individual in its own turtle block "
                      f"is asserted rdf:type {target_curie[shape]!r}")
print('All shape-declaring graphs assert a matching rdf:type.'
      if violations == 0 else f'{violations} violation(s) found.')
```

If a violation is found: fix whichever side is wrong — either the `shape:` YAML value (if the graph's own asserted `rdf:type` is correct and `template:` names the wrong shape), or the body's `rdf:type` (if `template:` reflects the intended classification and the body was never updated to match).

**TTL-4 — a `member` graph's `shape:` value, and a declared tool's graph's, must be among the shapes its category tags' templates declare**: TTL-3 only compares a graph's `shape:` value against its own body content — this check goes one level higher, comparing it against what the pod's category tags declare as authoritative. For every pod-databook under `example/pod-spaces/` (excluding `under-development/`), `pod.categoryTag` is read as a list (zero or more values), and each tag is looked up by the reverse lookup `?tc pod:category X` (README's Lazy Instantiation pattern) among the `pod:TemplatePod` individuals of `pod-category-templates.ttl` and every category extension bundle under `pod-category-ext/`. A pod carrying no category tag is looked up instead against `ctpl:UserDefinedTemplatePod`, the one template carrying no `pod:category`, which is what such a pod takes its member baseline from. The templates reached are pooled: every `pod.member`-list graph carrying a `shape:` value must have that value among the union of their `pod:memberShape` values; and, for each tool that is **the declared one** — on a pod at least one of whose templates declares a tool, a tool any of whose graphs carries one of their declared tools' `pod:formShape` values — every graph beneath it carrying a `shape:` value must be among the union of those `pod:formShape` values — direct CURIE-set membership, since `pod:shape`'s range is `sh:NodeShape` (`pod.ttl`), the same range `pod:memberShape`/`pod:formShape` already carry, so no `sh:targetClass` resolution and no named exemptions are needed. Any other tool is one the user added by hand, and is **not** checked against any shape at all: any pod may gain tools no template declared, as many as the user likes, and the user picks each one's shape themselves — from the app's full list of shapes — so no template has authority over it. That covers both a tool on a pod none of whose templates declares one and a further tool beside the declared one (`Paradise.databook.md`'s Service Account form, beside the Residence form `podcat:Homes` declares). A declared tool whose every graph carries a wrong shape is therefore read as hand-added and passes here, but then the declared tool is missing from the pod, which TTL-5 reports. A tag whose concept has no template contributes nothing — a defensive branch, not a live case, since TTL-6 and TTL-8's 39d guarantee every concept has one. This is not itself an OWL/SHACL-expressible constraint (same reasoning as YAML-4/YAML-6/YAML-7/YAML-8/TTL-3 — it requires dereferencing values across the template files, not just pod-databook YAML), so it's checked here instead. Run:

```python
import glob, re, yaml
import rdflib

POD = rdflib.Namespace('http://mee.foundation/ontologies/pod#')

# --- every TemplatePod, core and extension: the member/tool shape CURIEs it
# declares, keyed by its pod:category concept's full IRI (None for
# ctpl:UserDefinedTemplatePod, the one template with no pod:category).
# Each file is parsed on its own, so normalizeUri() renders a shape IRI with
# that file's own @prefix bindings — the CURIEs the YAML carries. rdflib reads
# a declared-tool blank node's pod:formShape directly.
templates, prefixes = {}, {}
for path in ['pod-category-templates.ttl'] + sorted(glob.glob('pod-category-ext/*.ttl')):
    g = rdflib.Graph(); g.parse(path, format='turtle')
    curie = g.namespace_manager.normalizeUri
    prefixes.update({p: str(ns) for p, ns in g.namespaces()})
    for s in g.subjects(rdflib.RDF.type, POD.TemplatePod):
        tools = list(g.objects(s, POD.declaresTool))
        entry = {
            'member': {curie(o) for o in g.objects(s, POD.memberShape)},
            # A declared tool is a blank node carrying pod:formShape; its
            # absence is exactly what says the template declares no tool.
            'tool': {curie(o) for t in tools for o in g.objects(t, POD.formShape)},
            'declares_tool': bool(tools),
        }
        cats = list(g.objects(s, POD.category))
        for cat in cats or [None]:
            templates[str(cat) if cat is not None else None] = entry

def expand(c):
    p, _, local = c.partition(':')
    return prefixes.get(p, p + ':') + local

def frontmatter(path):
    text = open(path, encoding='utf-8').read()
    m = re.match(r'^---\n(.*?)\n---', text, re.DOTALL)
    return yaml.safe_load(m.group(1)) if m else None

def as_list(v):
    return [] if v is None else (v if isinstance(v, list) else [v])

def reached_templates(pod_block):
    # pod.categoryTag is a list, zero or more per pod. Each tag reaches its own
    # template; a pod with no tag at all reaches ctpl:UserDefinedTemplatePod's
    # (keyed None). A tag whose concept has no template contributes nothing.
    tags = as_list(pod_block.get('categoryTag'))
    keys = [expand(c) for c in tags] if tags else [None]
    return [templates[k] for k in keys if k in templates]

violations = 0
for path in sorted(glob.glob('example/pod-spaces/**/*.databook.md', recursive=True)):
    if 'under-development' in path.split('/'):
        continue
    fm = frontmatter(path)
    if not fm:
        continue
    pod_block = fm.get('pod') or {}
    reached = reached_templates(pod_block)
    if not reached:
        continue  # no TemplatePod for any of this pod's tags — nothing to check
    allowed = {
        'member': set().union(*(r['member'] for r in reached)),
        'tool': set().union(*(r['tool'] for r in reached)),
    }
    declares_tool = any(r['declares_tool'] for r in reached)

    def graphs(tool):
        return [g for g in as_list(tool.get('graph')) if isinstance(g, dict)]

    def entries_for(field):
        if field == 'member':
            return [e for e in as_list(pod_block.get('member')) if isinstance(e, dict)]
        # Only the declared tool is checked: the one any of whose graphs carries
        # a declared pod:formShape. Every other tool was added by hand — on a pod
        # none of whose templates declares one, or beside the declared one — and
        # the user picks its shape freely, so no template has a say.
        if not declares_tool:
            return []
        return [g for t in as_list(pod_block.get('tool')) if isinstance(t, dict)
                  if any(sh in allowed['tool'] for g in graphs(t) for sh in as_list(g.get('shape')))
                  for g in graphs(t)]

    for field in ('member', 'tool'):
        prop = 'memberShape' if field == 'member' else 'formShape'
        for entry in entries_for(field):
            gid = entry.get('id')
            for shape in as_list(entry.get('shape')):
                if not allowed[field]:
                    violations += 1
                    print(f"VIOLATION {path}: {field} graph {gid} declares shape {shape!r} "
                          f"but none of its category tags' templates has a pod:{prop} value")
                elif shape not in allowed[field]:
                    violations += 1
                    print(f"VIOLATION {path}: {field} graph {gid} declares shape {shape!r}, "
                          f"not among its category tags' templates' pod:{prop} value(s) "
                          f"{sorted(allowed[field])}")
print("All member/tool shape: values are among their category tags' templates' shapes."
      if violations == 0 else f'{violations} violation(s) found.')
```

If a violation is found: either the graph's `shape:` value is wrong (fix it to a shape one of the pod's category tags' templates declares), or the `pod:memberShape` value or the declared tool's `pod:formShape` value(s) on the corresponding template are wrong/missing (add the correct one), or — if the graph is genuinely a different kind of content than its tag's template expects — reconsider whether it belongs in `member` vs. under a tool, or whether the pod carries the right category tags.

**TTL-5 — a pod carries everything its category tags' templates require**: TTL-4 only checks a `shape:` value once one is already present — it never flags a `pod.member`-list graph that is missing one outright, nor a declared tool that is missing from the pod altogether. This check closes both gaps, against the same templates TTL-4 reaches from the pod's `pod.categoryTag` values (or `ctpl:UserDefinedTemplatePod`, for a pod carrying no category tag):

- **Member shapes** — every `pod.member`-list graph must carry, among its `shape:` value(s), every `pod:memberShape` value of every template reached. The mapping is unconditional, with no exception for which shape it happens to be (see `app-behavior.md`'s Lazy Instantiation section).
- **Declared tools** — every tool any reached template declares must be present on the pod. When a member adds a category tag naming a concept that has a template, Lazy Instantiation gives the pod each tool that template declares and the pod does not already carry; removing a tag never removes a tool, and tools are shared content, so the tool reaches every member even though the tag does not. A declared connector goes instead on the tagging member's own copy, as a `pod.connector` entry. So for every declared form tool, some `pod.tool` graph must carry each of its `pod:formShape` values; for every declared tool of another kind, the pod must carry a `pod.tool` entry of that `type`; and for every declared connector (`ctpl:IdVerificationTemplatePod`'s `pod:Browser`, say), the pod must carry a `pod.connector` entry of that `type`. A pod may carry more tools and connectors than its templates declare — a removed tag's among them; only a missing one is a violation.

Both are direct CURIE-set membership, since `pod:shape`'s range is `sh:NodeShape` (`pod.ttl`), the same range `pod:memberShape`/`pod:formShape` already carry, so no label resolution and no named exceptions are needed. A tag whose concept has no template contributes nothing — the same defensive branch as TTL-4. This is not itself an OWL/SHACL-expressible constraint (same reasoning as YAML-4/YAML-6/YAML-7/YAML-8/TTL-3/TTL-4 — it requires dereferencing values across the template files, not just pod-databook YAML), so it's checked here instead. Run:

```python
import glob, re, yaml
import rdflib

POD = rdflib.Namespace('http://mee.foundation/ontologies/pod#')

# Every TemplatePod, core and extension, keyed by its pod:category concept's
# full IRI (None for ctpl:UserDefinedTemplatePod): the memberShape CURIEs it
# requires, and each tool it declares as (tool type, its formShape CURIEs).
# Each file is parsed on its own, so normalizeUri() renders an IRI with that
# file's own @prefix bindings — the CURIEs the YAML carries.
templates, prefixes = {}, {}
for path in ['pod-category-templates.ttl'] + sorted(glob.glob('pod-category-ext/*.ttl')):
    g = rdflib.Graph(); g.parse(path, format='turtle')
    curie = g.namespace_manager.normalizeUri
    prefixes.update({p: str(ns) for p, ns in g.namespaces()})
    for s in g.subjects(rdflib.RDF.type, POD.TemplatePod):
        entry = {
            'name': curie(s),
            'member': {curie(o) for o in g.objects(s, POD.memberShape)},
            'tools': [
                (next((str(c).split('#')[-1].lower() for c in g.objects(t, rdflib.RDF.type)
                       if str(c).startswith(str(POD))), 'form'),
                 {curie(o) for o in g.objects(t, POD.formShape)})
                for t in g.objects(s, POD.declaresTool)
            ],
        }
        cats = list(g.objects(s, POD.category))
        for cat in cats or [None]:
            templates[str(cat) if cat is not None else None] = entry

def expand(c):
    p, _, local = c.partition(':')
    return prefixes.get(p, p + ':') + local

def frontmatter(path):
    text = open(path, encoding='utf-8').read()
    m = re.match(r'^---\n(.*?)\n---', text, re.DOTALL)
    return yaml.safe_load(m.group(1)) if m else None

def as_list(v):
    return [] if v is None else (v if isinstance(v, list) else [v])

def reached_templates(pod_block):
    # pod.categoryTag is a list, zero or more per pod. Each tag reaches its own
    # template; a pod with no tag at all reaches ctpl:UserDefinedTemplatePod's
    # (keyed None). A tag whose concept has no template contributes nothing.
    tags = as_list(pod_block.get('categoryTag'))
    keys = [expand(c) for c in tags] if tags else [None]
    return [templates[k] for k in keys if k in templates]

violations = 0
for path in sorted(glob.glob('example/pod-spaces/**/*.databook.md', recursive=True)):
    if 'under-development' in path.split('/'):
        continue
    fm = frontmatter(path)
    if not fm:
        continue
    pod_block = fm.get('pod') or {}
    reached = reached_templates(pod_block)
    if not reached:
        continue  # no TemplatePod for any of this pod's tags

    # Member shapes: the union of every reached template's pod:memberShape.
    required = set().union(*(r['member'] for r in reached))
    for entry in as_list(pod_block.get('member')):
        if not isinstance(entry, dict):
            continue
        missing = required - set(as_list(entry.get('shape')))
        if missing:
            violations += 1
            print(f"VIOLATION {path}: member graph {entry.get('id')} is missing "
                  f"required pod:shape value(s) {sorted(missing)}")

    # Declared tools: Lazy Instantiation added each one when its tag was added.
    live = [t for t in as_list(pod_block.get('tool')) if isinstance(t, dict)]
    live_types = {t.get('type', 'form') for t in live}
    # Connectors sit in pod.connector, the member's own; a declared
    # connector is checked against that list, never against pod.tool.
    CONNECTOR_KINDS = {'contacts', 'browser'}
    connector_types = {c.get('type') for c in as_list(pod_block.get('connector')) if isinstance(c, dict)}
    live_shapes = {s for t in live for g in as_list(t.get('graph')) if isinstance(g, dict)
                     for s in as_list(g.get('shape'))}
    for r in reached:
        for kind, shapes in r['tools']:
            if shapes:
                missing = shapes - live_shapes
                if missing:
                    violations += 1
                    print(f"VIOLATION {path}: {r['name']} declares a {kind} tool with "
                          f"pod:formShape {sorted(missing)}, but no tool graph on the pod carries it")
            elif kind in CONNECTOR_KINDS:
                if kind not in connector_types:
                    violations += 1
                    print(f"VIOLATION {path}: {r['name']} declares a {kind} connector, "
                          f"but the pod carries no pod.connector entry of type {kind!r}")
            elif kind not in live_types:
                violations += 1
                print(f"VIOLATION {path}: {r['name']} declares a {kind} tool, "
                      f"but the pod carries no tool of type {kind!r}")
print("Every pod carries every member shape and declared tool its category tags' templates require."
      if violations == 0 else f'{violations} violation(s) found.')
```

If a violation is found: for a missing member shape, add the missing `shape:` value(s) to the graph's own `pod.member[]` entry, and verify (per TTL-3) that the graph's own individual — usually its `:Self` claim, per the required minimal `GivenName` stub — actually satisfies the shape's constraints; if it doesn't yet, add the missing content rather than just the shape value. For a missing declared tool, add the tool the template declares — for a form tool, with a graph carrying the declared `pod:formShape` — or, if the pod should not carry that category tag at all, remove the tag. Never remove a tool to satisfy this check.

**TTL-6 — every category concept has a matching `pod:TemplatePod`**: Every `skos:Concept` in `pod-categories.ttl`'s `podcat:PodCategoryScheme` — **including** the three SKOS top concepts `podcat:Person`/`podcat:Organization`/`podcat:Pet`, which a real pod may legitimately carry as a category tag (a pod standing for an organization, in a space for it, is tagged `podcat:Organization`) — must have a matching `pod:TemplatePod` in `pod-category-templates.ttl` carrying that same `pod:category` value. This is the reverse direction of TTL-4/TTL-5's own reverse lookup (`?tc pod:category podcat:X`): those checks skip a category tag outright when its concept has no `TemplatePod` at all, so nothing else catches a category that should have one but doesn't. This is not itself an OWL/SHACL-expressible constraint (same reasoning as YAML-4/YAML-6/YAML-7/YAML-8/TTL-3/TTL-4/TTL-5 — it requires cross-referencing every concept in `pod-categories.ttl` against every individual in `pod-category-templates.ttl`, not just parsing one file's own YAML or Turtle in isolation), so it's checked here instead. Run:

```python
import rdflib

SKOS  = rdflib.Namespace('http://www.w3.org/2004/02/skos/core#')
POD  = rdflib.Namespace('http://mee.foundation/ontologies/pod#')
curie = lambda u: 'podcat:' + str(u).split('#')[-1]

cats = rdflib.Graph(); cats.parse('pod-categories.ttl', format='turtle')
concepts = {s: str(l) for s in cats.subjects(rdflib.RDF.type, SKOS.Concept)
                      for l in cats.objects(s, SKOS.prefLabel)}

tpl = rdflib.Graph(); tpl.parse('pod-category-templates.ttl', format='turtle')
# Only the object of a real pod:category triple counts. A regex over the file
# text would also match the phrase inside ctpl:UserDefinedTemplatePod's own
# rdfs:comment, which cites "?tc pod:category podcat:X" as prose.
existing = {o for s in tpl.subjects(rdflib.RDF.type, POD.TemplatePod)
              for o in tpl.objects(s, POD.category)}

violations = 0
for c in sorted(set(concepts) - existing, key=curie):
    violations += 1
    print(f"VIOLATION: {curie(c)} ({concepts[c]!r}) has no matching pod:TemplatePod in pod-category-templates.ttl")
print("Every category concept, top concepts included, has a matching TemplatePod."
      if violations == 0 else f'{violations} violation(s) found.')
```

If a violation is found: add a new `ctpl:XTemplatePod` individual to `pod-category-templates.ttl` for the missing category, following the standard pattern for a category with no document type of its own — `pod:memberShape pshapes:ContactInfoShape` and no `pod:declaresTool` at all — unless the category genuinely has its own document/record type, in which case follow the pattern of an existing tool-declaring template instead (see `pod-category-templates.ttl`'s row in core-files.md). Adding a new `TemplatePod` also brings the category into scope for TTL-4/TTL-5 and `helpers/validate.py` — re-run those afterward, since any real pod carrying that category tag then needs its own `pod.member` graph(s) to carry the matching `pod:shape` value (TTL-5) and may need minimal `GivenName` content added if it doesn't already have any (TTL-3 and the template pass).

**TTL-7 — every `pod:TemplatePod` individual carries a `pod:memberShape`, and every one in `pod-category-templates.ttl` carries `pshapes:ContactInfoShape`**: Every `pod:memberShape` value in `pod-category-templates.ttl` is the identical `pshapes:ContactInfoShape` — a `pod:member` graph is always validated as a basic contact-info profile, regardless of category, while any category-specific content lives in a tool instead (see `app-behavior.md`'s Lazy Instantiation section). This is asserted directly and explicitly on every individual, on purpose — not hoisted onto the `pod:TemplatePod` class itself via an OWL restriction, since nothing in this project's own validation pipeline runs a reasoner to materialize such an entailment (`helpers/validate.py` validates literal asserted triples only, via `riot`/`shacl validate`), and TTL-4/TTL-5/TTL-6 above all rely on literally finding this triple in each individual's own block. This check exists to catch a new `TemplatePod` added without it (e.g. by hand, skipping the standard pattern), which SHACL itself wouldn't catch either (`shacl/pod-shacl.ttl`'s `:TemplatePodShape` allows zero or more `pod:memberShape` values, no minimum). This is not itself an OWL/SHACL-expressible constraint (same reasoning as TTL-6 above), so it's checked here instead.

The uniformity claim is scoped to `pod-category-templates.ttl` deliberately, and that scoping is the whole point: a template pod published by a **category extension** (`pod-category-ext/`, see TTL-8) may name any member shape it likes, which is what `pod:memberShape` exists for. `bhscat:BostonHubSocietyTemplatePod` is the first to exercise this, naming `bhsshapes:MemberShape` — the Boston Hub Society's own two-page directory form — in place of `ContactInfoShape`. So the check runs in two halves: **every** `pod:TemplatePod` anywhere must carry at least one `pod:memberShape` value (a template naming none validates nothing, which is always a mistake), and every one **in `pod-category-templates.ttl`** must carry `pshapes:ContactInfoShape` specifically (the app's own shipped templates stay uniform; variation arrives only with an extension). Run:

```python
import glob, rdflib

POD    = rdflib.Namespace('http://mee.foundation/ontologies/pod#')
CONTACT = rdflib.URIRef('http://mee.foundation/ontologies/persona/shapes#ContactInfoShape')

# pod-category-templates.ttl plus every category extension bundle: an extension file
# carries its own pod:TemplatePod individuals alongside its concept scheme.
violations = 0
for path in ['pod-category-templates.ttl'] + sorted(glob.glob('pod-category-ext/*.ttl')):
    core = (path == 'pod-category-templates.ttl')
    g = rdflib.Graph(); g.parse(path, format='turtle')
    for s in sorted(g.subjects(rdflib.RDF.type, POD.TemplatePod), key=str):
        name = str(s).split('#')[-1]
        shapes = set(g.objects(s, POD.memberShape))
        if not shapes:
            violations += 1
            print(f"VIOLATION: {name} ({path}) carries no pod:memberShape at all")
        elif core and CONTACT not in shapes:
            violations += 1
            print(f"VIOLATION: {name} (pod-category-templates.ttl) does not carry pod:memberShape pshapes:ContactInfoShape")
print("Every TemplatePod carries a memberShape; every pod-category-templates.ttl one carries ContactInfoShape."
      if violations == 0 else f'{violations} violation(s) found.')
```

If a violation is found: add a `pod:memberShape` value to the offending `TemplatePod` individual. In `pod-category-templates.ttl` that value is `pshapes:ContactInfoShape`, with no exception. In a `pod-category-ext/` bundle it is whichever shape that extension publishes — the point of an extension being that it may differ. A `TemplatePod` with no `pod:memberShape` at all is always wrong: TTL-5 would then require nothing of that category's member graphs, and they would go unvalidated.

**TTL-8 — every category extension's concepts map into the core taxonomy, and each has a template pod**: A **category extension** (`pod-category-ext/`) is a bundle an organization publishes so other instances can tag and validate pods with a category `pod-categories.ttl` does not define: one file carrying the publisher's own `skos:ConceptScheme`, the concepts in it, and a `pod:TemplatePod` for each, with its member shape beside it in `pod-category-ext/shacl/`. `pod-categories.ttl` and `pod-category-templates.ttl` never change to accommodate one — which is exactly why TTL-6 and TTL-7 can keep their own scoping, and why `images/pod-categories/pod-categories.png` (PNG-5) stays correct as extensions are added.

The mechanism is SKOS's own. `skos:broader` is defined for hierarchy *within* one concept scheme; the `skos:mappingRelation` family, of which `skos:broadMatch` is one, is defined for links *between* schemes. An extension concept is by definition in another scheme, so it links to the core taxonomy with `skos:broadMatch` and never with `skos:broader`. That link is load-bearing rather than decorative: a recipient whose app does not have the extension installed is offered the `broadMatch` target as a category-tag suggestion in place of the extension concept, and a search for a core category reaches a pod tagged with the extension concept through it.

`shacl/pod-shacl.ttl`'s `:InSchemeConceptShape` carries half of this, applied to `pod:category` by `:TemplatePodShape` and to `pod:categoryTag` by `:SecretPodShape` — a value must be a `skos:Concept` with at least one `skos:inScheme` value that is a `skos:ConceptScheme` — and it deliberately does not pin that scheme to `podcat:PodCategoryScheme`, since an extension concept is never in it. The other half is not SHACL-expressible (it requires dereferencing across `pod-category-ext/` and `pod-categories.ttl` at once, the same reasoning as TTL-4/TTL-5/TTL-6), so it is checked here. For every `pod-category-ext/*.ttl` file, every `skos:Concept` in it must:

- **39a** — carry `skos:inScheme` naming a scheme declared in that same file, and **not** `podcat:PodCategoryScheme`. An extension concept that claimed core-scheme membership would be caught by TTL-6 as a core concept with no `pod-category-templates.ttl` entry.
- **39b** — carry exactly one `skos:broadMatch`, whose value is a `podcat:` concept. One, not zero (no core concept to suggest or search by) and not several (no single answer to which).
- **39c** — carry no `skos:broader` at all, that predicate being reserved for within-scheme hierarchy. An extension with a hierarchy *of its own* may use `skos:broader` between two of its own concepts; what 39c forbids is a `skos:broader` pointing at a `podcat:` concept, which is the misuse `skos:broadMatch` exists to replace.
- **39d** — have a matching `pod:TemplatePod` in that same file, carrying that concept as its `pod:category` value — the extension's own analogue of TTL-6, and what makes the reverse lookup in TTL-4/TTL-5 resolve for a pod carrying this category tag.

Run:

```python
import glob, rdflib

SKOS = rdflib.Namespace('http://www.w3.org/2004/02/skos/core#')
POD = rdflib.Namespace('http://mee.foundation/ontologies/pod#')
CAT  = 'http://mee.foundation/ontologies/pod-categories#'
CORE_SCHEME = rdflib.URIRef(CAT + 'PodCategoryScheme')

def short(g, u):
    return g.namespace_manager.normalizeUri(u)

violations = 0
for path in sorted(glob.glob('pod-category-ext/*.ttl')):
    g = rdflib.Graph(); g.parse(path, format='turtle')
    schemes  = set(g.subjects(rdflib.RDF.type, SKOS.ConceptScheme))
    templated = set(g.objects(None, POD.category))
    for c in sorted(g.subjects(rdflib.RDF.type, SKOS.Concept), key=str):
        name = short(g, c)
        in_scheme   = set(g.objects(c, SKOS.inScheme))
        broad_match = list(g.objects(c, SKOS.broadMatch))
        broader     = list(g.objects(c, SKOS.broader))
        if not in_scheme & schemes:                                        # 39a
            violations += 1
            print(f"VIOLATION 39a: {name} ({path}) is not in a scheme declared in its own file")
        if CORE_SCHEME in in_scheme:                                       # 39a
            violations += 1
            print(f"VIOLATION 39a: {name} ({path}) claims skos:inScheme podcat:PodCategoryScheme")
        if len(broad_match) != 1:                                          # 39b
            violations += 1
            print(f"VIOLATION 39b: {name} ({path}) has {len(broad_match)} skos:broadMatch values, expected exactly 1")
        elif not str(broad_match[0]).startswith(CAT):                      # 39b
            violations += 1
            print(f"VIOLATION 39b: {name} ({path}) skos:broadMatch {short(g, broad_match[0])} is not a podcat: concept")
        for b in broader:                                                  # 39c
            if str(b).startswith(CAT):
                violations += 1
                print(f"VIOLATION 39c: {name} ({path}) uses skos:broader {short(g, b)} across schemes; use skos:broadMatch")
        if c not in templated:                                             # 39d
            violations += 1
            print(f"VIOLATION 39d: {name} ({path}) has no pod:TemplatePod naming it as pod:category")
print("Every category extension concept maps into the core taxonomy and has a template pod."
      if violations == 0 else f'{violations} violation(s) found.')
```

If a violation is found: for **39a**/**39b**/**39c**, fix the concept's own block — it belongs to its publisher's scheme and reaches the core taxonomy only through a single `skos:broadMatch`. For **39d**, add a `pod:TemplatePod` for it to the same file, carrying `pod:category` naming the concept and a `pod:memberShape` naming whichever shape the extension publishes (TTL-7's second half requires the `pod:memberShape`; unlike a `pod-category-templates.ttl` template, it need not be `pshapes:ContactInfoShape` — a bundle differing there is the entire purpose of an extension).

**TTL-9 — pod spaces are well formed, and every pod's tags fall under its space's root**: Every pod sits in exactly one `pod:PodSpace` (`pod:space`), and that space carries exactly one `pod:spaceRoot` (`podcat:Person`, `podcat:Organization` or `podcat:Pet`), exactly one `pod:spaceName` and at most one `pod:spaceSubject` (see README's [Pod Spaces](README.md#pod-spaces)). `shacl/pod-shacl.ttl` states each space's own cardinalities, but `helpers/validate.py` validates one pod at a time, and some of what makes a set of spaces right reads across every pod, or reaches into the graphs. So this check runs over every pod at once. It reads the triples `helpers/yaml-to-rdf.py` synthesizes from every pod's `pod.` frontmatter, plus `helpers/extract-all.py`'s merged graph content (for the subjects' types only), plus `pod-categories.ttl` and every `pod-category-ext/` bundle. It verifies:

- **9a** — exactly one space carries `pod:spaceSubject :Self`, the default space, and it is rooted at `podcat:Person`;
- **9b** — every space carries exactly one `pod:spaceRoot`, one of the three top concepts, exactly one `pod:spaceName` and at most one `pod:spaceSubject` (pods placed in the same space must agree on all three — YAML-11 checks the same at YAML level);
- **9c** — every pod sits in exactly one space;
- **9d** — every `pod:categoryTag` value of every pod reaches its space's root, by `skos:broader` transitively and across an extension concept's `skos:broadMatch` — except a qualifier (a member of `podcat:Qualifiers`), which sits under no concept and is valid under any root;
- **9e** — every `pod:spaceSubject` other than `:Self` is typed, in some graph, as the kind of party its space's root implies: `p:Person` for a `podcat:Person`-rooted space, `o:Organization` for a `podcat:Organization`-rooted one, `pets:Pet` for a `podcat:Pet`-rooted one. A vehicle, a document or any other thing never has a space.

It prints one line per space, naming its name, root and subject. Run:

```python
import glob, subprocess, sys
import rdflib
from rdflib.namespace import RDF, SKOS

POD = rdflib.Namespace('http://mee.foundation/ontologies/pod#')
PODCAT = rdflib.Namespace('http://mee.foundation/ontologies/pod-categories#')
SELF = rdflib.URIRef('http://www.example.org/elepod#Self')
# The party type each root implies for a space's pod:spaceSubject.
KIND = {PODCAT.Person: rdflib.URIRef('http://mee.foundation/ontologies/persona#Person'),
        PODCAT.Organization: rdflib.URIRef('http://mee.foundation/ontologies/organization#Organization'),
        PODCAT.Pet: rdflib.URIRef('http://mee.foundation/ontologies/pets#Pet')}

pods = rdflib.Graph()
pods.parse(data=subprocess.run(['python3', 'helpers/yaml-to-rdf.py'],
           capture_output=True, text=True, check=True).stdout, format='turtle')
content = rdflib.Graph()
content.parse(data=subprocess.run(['python3', 'helpers/extract-all.py'],
              capture_output=True, text=True, check=True).stdout, format='turtle')
cats = rdflib.Graph()
for path in ['pod-categories.ttl'] + sorted(glob.glob('pod-category-ext/*.ttl')):
    cats.parse(path)

QUAL = set(cats.objects(PODCAT.Qualifiers, SKOS.member))

def reaches(tag, top):
    seen, todo = set(), [tag]
    while todo:
        c = todo.pop()
        if c == top:
            return True
        if c in seen:
            continue
        seen.add(c)
        todo += list(cats.objects(c, SKOS.broader)) + list(cats.objects(c, SKOS.broadMatch))
    return False

def short(x):
    return str(x).rsplit('/', 1)[-1].rsplit('#', 1)[-1]

errors = []
spaces = sorted(set(pods.subjects(RDF.type, POD.PodSpace)))

# 9a — exactly one default space: the one whose subject is :Self, rooted at Person.
defaults = [s for s in spaces if (s, POD.spaceSubject, SELF) in pods]
if len(defaults) != 1:
    errors.append(f'expected exactly one space with pod:spaceSubject :Self, found {[short(s) for s in defaults]}')
elif set(pods.objects(defaults[0], POD.spaceRoot)) != {PODCAT.Person}:
    errors.append(f'default space {short(defaults[0])} must be rooted at podcat:Person')

for s in spaces:
    roots = set(pods.objects(s, POD.spaceRoot))
    names = set(pods.objects(s, POD.spaceName))
    subjects = set(pods.objects(s, POD.spaceSubject))
    # 9b — one root of the three, one name, at most one subject (pods placed in
    # the same space must agree on all three; YAML-11 checks the same in YAML).
    if len(roots) != 1 or not roots <= set(KIND):
        errors.append(f'{short(s)}: pod:spaceRoot must be exactly one of Person/Organization/Pet, got {sorted(map(short, roots))}')
    if len(names) != 1:
        errors.append(f'{short(s)}: must have exactly one pod:spaceName, got {sorted(map(str, names))}')
    if len(subjects) > 1:
        errors.append(f'{short(s)}: pods disagree on its pod:spaceSubject: {sorted(map(short, subjects))}')
    # 9e — a subject is the kind of party the root implies: a p:Person for a
    # Person-rooted space, an o:Organization for an Organization-rooted one,
    # a pets:Pet for a Pet-rooted one.
    for subj in subjects:
        for r in roots & set(KIND):
            if subj != SELF and (subj, RDF.type, KIND[r]) not in content:
                errors.append(f'{short(s)}: pod:spaceSubject {short(subj)} is not typed {short(KIND[r])} in any graph')
    print(f'{short(s)}: "{next(iter(names), "?")}", root {", ".join(map(short, roots))}, subject {", ".join(map(short, subjects)) or "(none)"}')

for pod in sorted(set(pods.subjects(RDF.type, POD.SecretPod))):
    # 9c — every pod sits in exactly one space.
    sp = set(pods.objects(pod, POD.space))
    if len(sp) != 1:
        errors.append(f'{short(pod)}: must sit in exactly one space, has {len(sp)}')
        continue
    # 9d — every category tag reaches that space's root.
    for r in pods.objects(sp.pop(), POD.spaceRoot):
        for tag in pods.objects(pod, POD.categoryTag):
            if tag in QUAL:   # a qualifier is valid under any root
                continue
            if not reaches(tag, r):
                errors.append(f'{short(pod)}: tag {short(tag)} does not reach its space root {short(r)}')

for e in errors:
    print('FAIL', e)
print('TTL-9', 'PASS' if not errors else f'FAIL ({len(errors)})')
```

If a violation is found: for **9a**–**9c**, fix the `pod.space` mapping of the pods involved (a pod with no `pod.space` is in the default space, whose subject `:Self` is synthesized and never written). For **9d**, either retag the pod with a concept under its space's root or move it to a space whose root the tag reaches. For **9e**, either correct the space's `subject` or its `root`, or — if the subject really is a person or organization nobody has typed yet — type it in the graph that introduces it.

**TTL-10 — every property a user can state is a field of some form**: A form is the only place the user sees or enters structured content: the app derives each of its fields from one `sh:property` constraint of the graph's own `pod:shape` (app-behavior.md's [Form Fields from SHACL Shapes](app-behavior.md#form-fields-from-shacl-shapes)). Shapes are open, so a triple no constraint names still validates, but no form shows it, and neither the user nor the Assistant can enter it. This check closes that gap from both sides, with `helpers/form-coverage.py`:

- **10a — ontology-wide.** Every property declared in `persona.ttl`, `organization.ttl`, `service.ttl`, `other/*.ttl` and `persona-ext/*.ttl`, and every CCO or BFO property `persona.ttl` profiles with `p:usesCCOProperty`, is a field of at least one form shape: one of the shapes in `helpers/validate.py`'s `SHAPE_TO_FILE` registry, which is also the Add Tool dialog's list.
- **10b — per graph.** Every predicate a graph in `example/pod-spaces/` uses is a field reachable from that graph's own `pod:shape`, and every value of *designated by* (`cco:ont00001879`) is of a designator class one of those fields names, so an email address in a Contact Info graph needs an email field, not merely some designated-by field.
- **10c — every individual-valued field names its editor.** Every field of a form whose value is an individual (its constraint names a class, a node shape, `sh:nodeKind sh:IRI`, or an `sh:in` list of IRIs) carries a DASH `dash:editor` saying how the value comes to exist (app-behavior.md's [How a Field's Value Comes to Exist](app-behavior.md#how-a-fields-value-comes-to-exist)). Only a constraint hung directly on a named shape is a field: one nested inside another field's qualified value shape is part of that field's sub-form. A pure inverse path is validation rather than a field, and a shape's `pod:topicProperty` is written by the app, so neither is checked.
- **10d — every pick-or-create field can create its value.** Every field whose editor is `dash:InstancesSelectEditor` names classes some shape targets, directly or through a subclass, so the app has a sub-form to open for "New …".
- **10e — every created individual's triples are fields of the shape that creates it.** 10b asks only whether a predicate is some field of the graph's form; 10e asks it node by node. For each individual in a graph whose class some shape targets, or that some field reaches through its `sh:node` (directly or in a qualified value shape), every predicate it carries is a top-level field of one of those creating shapes, never merely a field somewhere else in the form. A place passes because its name and *located in* are fields of `pshapes:PlaceShape`, not because a card's Kept in field happens to use the same predicate. Parties are passed over, being checked as member entries, and so are files (`sources:` classes), whose metadata the app writes when a file is kept.

A shape's fields are found by walking `sh:property`, `sh:node`, `sh:qualifiedValueShape`, `sh:and`/`sh:or`/`sh:xone`, and, for an `sh:class` value, the shapes whose `sh:targetClass` is that class (a time span's start and end dates, say), but never into a shape targeting a whole party (`p:Person`, CCO's Person, `o:Organization`): `shacl/persona-shacl.ttl`'s general Person shape validates every graph but is not a form. These are not fields, and the check passes over them:

- **Values written for the user, never typed:** `rdf:type`; `rdfs:label`, which holds no content and is never a field (TTL-12); every `sources:` term, the file metadata the app writes when a file is kept, and *represents* (`cco:ont00001938`), linking a file to the paper or card it pictures; every `s:` term, written by a joining service or by the app when the user sets up their Assistant; `prov:wasDerivedFrom`, the origin the app records on a value copied from another party's claim, and `rdf:subject`/`rdf:predicate`/`rdf:object` on the `rdf:Statement` reifying a copied literal its subject holds directly; the CCO kinship links the app writes from a confirmed relative mention (the 21 `persona.ttl` profiles, from *has mother* to *is wife of*); the topic links a form writes when its topic is the user's own (`p:hasVehicle`, `p:hasPet`, `p:hasIdentityDocument`, `p:hasBankAccount`, `p:hasMarriage`, CCO's *holds user account* and *has payment card*); and `v:modelMake`, reference data. A map graph's live position (`pod:livePosition`, `pod:Position` and its GeoSPARQL point) is written by the member's `pod:Location` connector, and a map graph carries no `pod:shape`, so 10b passes over it; TTL-13 checks it instead.
- **Value slots:** *has text value*, *has decimal value* and *uses measurement unit* hold the value of the field whose node carries them.
- **The form's own anchor:** the link from the form's topic to the node its shape targets (`:Self` *designated by* the number an SSN form holds).
- **A linked person's card:** a person a field links to (a care summary's patient) is shown as that person's card, with the Contact Info fields, so a copy of their name or a note about them is a field of the card.
- **A service member's presented identity:** in a member graph, a node typed as an organization or a service is the identity a joining service presents, written by that service.

Run:

```python
import subprocess, sys
sys.exit(subprocess.call([sys.executable, 'helpers/form-coverage.py']))
```

If a violation is found: for **10c**, add the `dash:editor` the field's kind calls for. For **10d**, add the shape that creates a value of the class, or give the field a different editor if its value is never created. For **10e**, add the predicate as a field of the shape that creates the individual, or, if the individual was really created by a different sub-form, correct its type. For **10a**, add the property as a field of the form it belongs to, or, if no existing form suits it, a new form shape registered in `SHAPE_TO_FILE` and declared by the category whose pods hold it; add it to the exemptions only if the user never types it. For **10b**, add the missing field to the graph's own shape (rule 5 of CLAUDE.md's Where a New Term Goes: which fields a form has is a shape, not vocabulary), or, if the triple belongs to another form, move it to a graph of that form.

**TTL-11 — a form's record points at the form's own topic**: A form shape may name a `pod:topicProperty` (`pod.ttl`), the property by which the record it targets points at the form's topic, such as `med:forPatient` on the medical record shapes and *has participant* (`BFO_0000057`, the resident) on `residenceshapes:ResidenceShape`. The app writes that property's value from the holding tool's `pod:formTopic` and renders no field for it (app-behavior.md's [Form Fields from SHACL Shapes](app-behavior.md#form-fields-from-shacl-shapes)), so in the app the two cannot disagree. The example data is written by hand, so this check holds it to the same rule. For every form tool in a pod-databook under `example/pod-spaces/` (excluding `under-development/`), and every graph beneath it whose `shape:` names a shape carrying `pod:topicProperty` (found in the recursive `**/shacl/*.ttl` glob), every individual of that shape's `sh:targetClass` in the graph's own embedded Turtle must carry the property exactly once, and its value must be the tool's `formTopic`. A shape carrying the annotation whose graph holds no record of its target class fails too. This compares a graph's triples with its YAML, which no SHACL shape can do, so it is checked here instead. Run:

```python
import subprocess, sys
sys.exit(subprocess.call([sys.executable, 'helpers/topic-property.py']))
```

If a violation is found: set the record's topic property to the tool's `formTopic`. If the record really is about someone else, the graph belongs under a form tool whose topic is that party, in the pod the placement rules pick.

**TTL-12 — `rdfs:label` and `rdfs:comment` carry no content**: Nothing a user writes is held by either annotation (README's [Graphs](README.md#graphs)): no form offers one as a field, and `read_pod` and `search_pods` leave both out of what they send to the Assistant's language model (assistant.md's [Each Turn's Context](assistant.md#each-turns-context)), so a fact held only there could be neither seen nor found. A name is a designator its bearer is *designated by* (`cco:ont00001879`), and a description a note it is *described by* (`cco:ont00001917`). With `helpers/label-content.py`:

- **12a — no shape makes either a field.** No shape in the recursive `**/shacl/*.ttl` glob names `rdfs:label` or `rdfs:comment` as an `sh:path`, at any depth.
- **12b — no graph carries a comment.** No graph under `example/pod-spaces/` (excluding `under-development/`) carries an `rdfs:comment`: the app never writes one, and a description the user wrote is a note its subject is *described by*. An explanation for readers of the scaffolding is a Turtle `#` comment, which is not a triple.
- **12c — a label never holds a name alone.** In every graph under `example/pod-spaces/` (excluding `under-development/`), an individual of a kind whose name has no other home — `o:Organization`, `itineraries:Itinerary`, `med:Medication`, and the places (CCO Container, BFO Site, CCO Residential Facility, with their subclasses, `p:Wallet` among them) — that carries `rdfs:label` also carries, in the same graph, a name of the designator class its kind uses: an OrganizationName (`cco:ent00000047`) for an organization, a CCO Designative Name (`cco:ont00000003`) for the rest. A label may repeat that name for ontology tools and diagrams.
- **12d — a service has no name.** No `s:Service` individual, of any subclass, carries `rdfs:label`. The app shows a service by its `s:providedBy` organization's name, or else by its `s:siteDomain` (README's [Service Ontology](README.md#service-ontology)).

Run:

```python
import subprocess, sys
sys.exit(subprocess.call([sys.executable, 'helpers/label-content.py']))
```

If a violation is found: for **12a**, replace the field with one whose path is *designated by* (for a name) or *described by* (for a note). For **12b**, turn a comment that only explains the data into a Turtle `#` comment, and move one that holds something the user wrote into a field of the graph's form, adding a notes field (*described by*) to the shape if it has none. For **12d**, drop the label, and give the service an `s:providedBy` organization or an `s:siteDomain` if it has neither. For **12c**, move the name into a designator of the right class in the graph that describes the individual, and drop the label or keep it as a copy; a graph that only refers to the individual re-asserts its bare type and needs neither.

**TTL-13 — a map graph holds only its own claimant's position**: A member shares no one's position but their own (app-behavior.md's [Map Area](app-behavior.md#map-area)): their `pod:Location` connector writes it, as their own claim, into the `pod:MapGraph` they claim on the map. A position about anyone else in that graph would be a member sharing another's location, which no role may do, a parent included. SHACL cannot see this, since it reads across the graph's `claimant` annotation and its content. For every map graph (a `pod.tool[].graph` entry of a `type: "map"` tool) under `example/pod-spaces/` (excluding `under-development/`), verify that:

- **13a** — every subject of `pod:livePosition` in the graph's Turtle is the graph's own `claimant`;
- **13b** — that subject holds at most one `pod:livePosition`;
- **13c** — `pod:livePosition` appears in no graph other than a map graph: not in a member graph and not in a form graph.

Run:

```python
import glob, os, re, sys, yaml
import rdflib
sys.path.insert(0, 'helpers')
from databook_graphs import as_list, split_frontmatter, resolve

LIVE = rdflib.URIRef('http://mee.foundation/ontologies/pod#livePosition')
errors = checked = 0
for path in sorted(glob.glob('example/pod-spaces/**/*.databook.md', recursive=True)):
    if 'under-development' in path.split(os.sep):
        continue
    text = open(path, encoding='utf-8').read()
    fm_text, _, body = split_frontmatter(text)
    pod_block = (yaml.safe_load(fm_text) or {}).get('pod') or {}
    graphs = [(e, 'member') for e in as_list(pod_block.get('member'))]
    for tool in as_list(pod_block.get('tool')):
        kind = 'map' if tool.get('type') == 'map' else 'form'
        graphs += [(g, kind) for g in as_list(tool.get('graph'))]
    for entry, kind in graphs:
        gid = entry['id']
        m = re.search(r'databook:graph: ' + re.escape(gid) + r'#graph -->\n(.*?)```', body, re.S)
        if not m:
            continue
        g = rdflib.Graph()
        g.parse(data=re.sub(r'<!--.*?-->', '', m.group(1)), format='turtle')
        holders = list(g.subjects(LIVE, None))
        name = f"{os.path.relpath(path, 'example/pod-spaces')} {gid.rsplit('/', 1)[-1]}"
        if kind != 'map':
            if holders:
                print(f'  FAIL 13c {name}: a {kind} graph carries pod:livePosition')
                errors += 1
            continue
        checked += 1
        claimant = rdflib.URIRef(resolve(entry['claimant']))
        for h in set(holders):
            if h != claimant:
                print(f'  FAIL 13a {name}: position of {h} in a graph claimed by {claimant}')
                errors += 1
            if holders.count(h) > 1:
                print(f'  FAIL 13b {name}: {h} holds {holders.count(h)} live positions')
                errors += 1
print(f'TTL-13: {checked} map graph(s) checked')
print('TTL-13 PASS' if not errors else f'TTL-13: {errors} violation(s)')
sys.exit(1 if errors else 0)
```

If a violation is found: for **13a**, the position belongs in the map graph its own subject claims; if that party is not a member, or has no `pod:Location` connector of their own, the position has no place in the pod at all. For **13b**, keep the latest fix and drop the rest. For **13c**, move the position into the claimant's map graph on the pod's map.

## YAML — pod DataBook checks

These read a pod DataBook's **YAML frontmatter**, and sometimes its Markdown body, exactly as written — before any triple is synthesized from it. That is the point: several of them hunt malformations that synthesis would coerce, drop, or collapse away.


**YAML-1 — Graph id naming convention**: Every `pod.member[]`/`pod.tool[].graph[]` entry's own `id` value's local-name (the string after the final `/`) — across all pod-databooks in `example/pod-spaces/` — must follow the flat pattern `graph-<NN>`, where `<NN>` is the graph's own number — zero-padded to two digits up to `graph-99`, three digits from `graph-100` on — matching the graph's own diagram label, `### Graph NN` body heading, and `<a id="graph-NN">` anchor. If an id does not match this pattern, flag it rather than silently renaming — the entry's `id` also doubles as the graph's own named-graph identity (`{id}#graph`), so changing it is a bigger operation than a file rename ever was.

**YAML-2 — `member`/`tool`/`connector` entry well-formedness** (the format itself is specified in [pod-databook.md](pod-databook.md#the-pod-block)): Each `pod.member` entry carries a graph's full metadata directly (`id`, `claimant`, `subject`, and optionally `shape`), each `pod.tool` entry (`type` one of `form`, `calendar`, `canvas`, `map`) carries its own `id`/`type`, a form adding `formTopic` plus a nested `graph` list whose entries carry `id`, `claimant` and optionally `shape`, and a map adding an optional `graph` list of the same kind and an optional `window` (exactly `calendar`, naming one of the pod's own calendar tools, plus `lead` and `lag`, each an `xsd:duration`), and each `pod.connector` entry carries exactly `id` and `type` (`contacts`, `browser` or `location`), a connector holding no pod content — rather than a bare local-name reference into a separate list, so there's no cross-list consistency left to check. A tool graph carries no about-ness field of its own: its topic is the tool's single `formTopic`, which is exactly what makes several members' claims unable to disagree about what they are about. `formTopic` and the nested `graph` list are both scoped to a **form** tool (`pod:Form` is the one tool class with a content model — see `pod.ttl`'s Pod Tools section), so an entry of any other type carries neither; a map may carry `graph` (its `pod:mapGraph` values) and `window`, and a calendar or canvas carries nothing beyond `id` and `type`. But a malformed entry (e.g. a stray bare string left over from a hand edit, or a missing required field) would otherwise go unnoticed. Which about-ness field an entry carries depends on which list it sits in, since the two lists hold different classes of graph (`pod.ttl`): a `pod.member` entry is a `pod:MemberGraph` and carries `subject`, while a form's `pod.tool[].graph` entry is a `pod:FormGraph` and carries no about-ness field of its own — its topic is the holding tool's single `formTopic` — and a map's is a `pod:MapGraph`, which carries none either, its position always being its own claimant's (TTL-13). Neither kind ever carries the other's field — they are `owl:disjointWith`, enforced by `shacl/pod-shacl.ttl`'s `:FormGraphShape` `sh:maxCount 0` guard. For every pod-databook under `example/pod-spaces/`, verify that every tool entry carries an `id` (its pattern and uniqueness are YAML-10's), that every `pod.member` entry and every tool graph is a mapping (never a bare string), that its `id` matches the `graph-<NN>` id pattern (see YAML-1), that `claimant` is present (required on both kinds, per `:CGraphShape`), and that the entry carries exactly its own list's about-ness field and not the other's; `template` stays optional (see TTL-5 for when it's actually required). Run:

```python
import glob, re, yaml

GRAPH_ID_RE = re.compile(r'^http://www\.example\.org/elepod/graphs/graph-(?:\d{2}|[1-9]\d{2})$')

def frontmatter(path):
    text = open(path, encoding='utf-8').read()
    m = re.match(r'^---\n(.*?)\n---', text, re.DOTALL)
    return yaml.safe_load(m.group(1)) if m else None

def as_list(v):
    return [] if v is None else (v if isinstance(v, list) else [v])

errors = 0
for path in sorted(glob.glob('example/pod-spaces/**/*.databook.md', recursive=True)):
    if 'under-development' in path.split('/'):
        continue
    fm = frontmatter(path)
    if not fm or fm.get('type') != 'pod-databook':
        continue
    pod_block = fm.get('pod', {}) or {}
    # Every graph the pod links, paired with which list it came from: member
    # entries directly, tool graphs one level down under each tool.
    entries = [('member', e) for e in as_list(pod_block.get('member'))]
    for i, tool in enumerate(as_list(pod_block.get('tool'))):
        if not isinstance(tool, dict):
            print(f'{path}: tool entry {i} is not a mapping: {tool!r}')
            errors += 1
            continue
        # Every live tool is named by its own IRI, its id (pod-databook.md's
        # Tool Ids); YAML-10 checks the id's pattern and uniqueness.
        if not tool.get('id'):
            print(f'{path}: tool entry {i} missing id')
            errors += 1
        if tool.get('type') not in ('form', 'calendar', 'canvas', 'map'):
            print(f"{path}: tool entry {i} has unknown type {tool.get('type')!r}")
            errors += 1
        # pod:formTopic and pod:formGraph are scoped to pod:Form
        # (pod.ttl), so both are required of a form tool. A map carries
        # graphs too (pod:mapGraph, zero or more) and its sharing window,
        # but never a formTopic. No other kind carries a content property.
        kind = tool.get('type', 'form')
        if kind == 'form':
            if not tool.get('formTopic'):
                print(f'{path}: form tool entry {i} missing formTopic')
                errors += 1
            if not as_list(tool.get('graph')):
                print(f'{path}: form tool entry {i} carries no graph')
                errors += 1
        allowed_keys = {'form': {'id', 'type', 'formTopic', 'graph'},
                        'map': {'id', 'type', 'graph', 'window'}}.get(kind, {'id', 'type'})
        for k in sorted(set(tool) - allowed_keys):
            print(f"{path}: {kind} tool entry {i} carries {k}, which a {kind} tool does not take")
            errors += 1
        # A map's window: a calendar tool id with a lead and a lag, or none
        # of the three. The calendar must be one of this pod's own tools.
        window = tool.get('window')
        if window is not None:
            if not isinstance(window, dict) or set(window) != {'calendar', 'lead', 'lag'}:
                print(f'{path}: map tool entry {i} window must carry exactly calendar, lead and lag')
                errors += 1
            else:
                calendars = {t.get('id') for t in as_list(pod_block.get('tool'))
                             if isinstance(t, dict) and t.get('type') == 'calendar'}
                if window['calendar'] not in calendars:
                    print(f"{path}: map tool entry {i} window names {window['calendar']!r}, no calendar tool of this pod")
                    errors += 1
                for k in ('lead', 'lag'):
                    if not re.match(r'^P(?!$)(\d+D)?(T(?=\d)(\d+H)?(\d+M)?(\d+S)?)?$', str(window[k])):
                        print(f"{path}: map tool entry {i} window {k} {window[k]!r} is not an xsd:duration")
                        errors += 1
        entries += [('map' if kind == 'map' else 'tool', e) for e in as_list(tool.get('graph'))]

    # A connector (pod.ttl's Pod Connectors) is the member's own link to
    # their device: {id, type} and nothing else — it holds no pod content,
    # so no graph and no formTopic.
    for i, conn in enumerate(as_list(pod_block.get('connector'))):
        if not isinstance(conn, dict):
            print(f'{path}: connector entry {i} is not a mapping: {conn!r}')
            errors += 1
            continue
        if not conn.get('id'):
            print(f'{path}: connector entry {i} missing id')
            errors += 1
        if conn.get('type') not in ('contacts', 'browser', 'location'):
            print(f"{path}: connector entry {i} has unknown type {conn.get('type')!r}")
            errors += 1
        for k in sorted(set(conn) - {'id', 'type'}):
            print(f"{path}: connector entry {i} carries {k}; a connector carries only id and type")
            errors += 1

    for field, entry in entries:
        if not isinstance(entry, dict):
            print(f'{path}: {field} entry is not a mapping: {entry!r}')
            errors += 1
            continue
        if not GRAPH_ID_RE.match(entry.get('id') or ''):
            print(f"{path}: {field} entry id {entry.get('id')!r} does not match graph-<NN> id pattern")
            errors += 1
        if not entry.get('claimant'):
            print(f"{path}: {field} entry {entry.get('id')!r} missing claimant")
            errors += 1
        # A member entry is a pod:MemberGraph and carries subject; a form's
        # graph is a pod:FormGraph and carries no about-ness field at all,
        # its topic being the tool's own single formTopic one level up; a
        # map's graph is a pod:MapGraph, whose position is always its own
        # claimant's, so it carries none either.
        if field == 'member' and not entry.get('subject'):
            print(f"{path}: member entry {entry.get('id')!r} missing subject")
            errors += 1
        if field != 'member' and entry.get('subject'):
            print(f"{path}: {field} graph {entry.get('id')!r} carries subject, which belongs to a member entry")
            errors += 1
        if entry.get('graphTopic'):
            print(f"{path}: {field} entry {entry.get('id')!r} carries graphTopic; a tool's topic is its own formTopic")
            errors += 1
if not errors:
    print('All pod-databooks: every member entry and tool graph is a well-formed mapping.')
```

If a malformed entry is found, fix it directly (turn a stray bare string back into a full mapping, correct the id, or add the missing `id`/`claimant`/`subject`/`formTopic`).

**YAML-3 — Pod id naming convention**: This check applies only to `example/pod-spaces/` — the example user's own pods — since there is no separate canonical-instance file tree: the canonical tree is the `podcat:PodCategoryScheme` SKOS concept scheme in `pod-categories.ttl` itself, with class-level templates in `pod-category-templates.ttl`. A pod-databook's `id:` is deliberately independent of its filename — the filename stays the folder's own verbatim name per the [Filename Convention](pod-databook.md#filename-convention), but the `id:` value is a flat, opaque, globally-unique identifier, following the same reasoning and pattern as the [Graph Ids and Named Graphs](pod-databook.md#graph-ids-and-named-graphs)'s `graph-<NN>`: a pod's name need not be unique, so encoding it into the id would risk a collision the moment two pods shared a name, and nothing in the repo actually depends on the id's string *structure* — it's purely a self-contained RDF subject identifier for that one pod, never cross-referenced by another pod, a graph, or a catalog file. Every `id:` value — across all pod-databooks in `example/pod-spaces/` — must follow the flat pattern `http://www.example.org/elepod/pods/pod-<NN>`, where `<NN>` is a zero-padded two-digit number, assigned once at creation and never reused or renumbered. Every `<NN>` must be globally unique across `example/pod-spaces/`. Run:

```python
import glob, re

pattern = re.compile(r'^http://www\.example\.org/elepod/pods/pod-(\d{2})$')
seen = {}
errors = 0
for path in sorted(glob.glob('example/pod-spaces/**/*.databook.md', recursive=True)):
    if 'under-development' in path.split('/'):
        continue
    text = open(path).read()
    m = re.search(r'^id:\s*(\S+)', text, re.MULTILINE)
    fid = m.group(1).strip() if m else ''
    pm = pattern.match(fid)
    if not pm:
        print(f'MALFORMED  {path}  id={fid!r} does not match http://www.example.org/elepod/pods/pod-<NN>')
        errors += 1
        continue
    nn = pm.group(1)
    if nn in seen:
        print(f'DUPLICATE  pod-{nn}  used by both {seen[nn]!r} and {path!r}')
        errors += 1
    else:
        seen[nn] = path
print('YAML-3: OK' if errors == 0 else f'YAML-3: {errors} issue(s) found')
```

If a malformed id is found, fix it to match the pattern. If a duplicate `<NN>` is found, assign the newer pod the next unused number — never renumber an existing pod's id, since (like a graph id) it may already be referenced by an external peer over the PDN. This rule has no exceptions for `example/pod-spaces/`, fictional as its data is — treat every id there exactly as if a real external PDN peer might already hold a reference to it.

Note: this check's `^id:\s*(\S+)` regex is anchored at true line-start with no leading whitespace, so it only ever matches a file's own top-level `id:` line — a nested, indented `pod.member[]`/`pod.tool[].graph[].id` value never matches this anchor and is intentionally out of scope here (a graph's `id` is not expected to relate to its owning pod file's name at all; see YAML-1 for that). This imposes a requirement on any script that writes `pod.member`/`pod.tool`: never emit an unindented `id:` at column 0.

**YAML-4 — a pod's subject is derived from its tools plus `member`, never stored**: There is no independently-asserted pod-level subject property (nor a pod-level `pod.subject` field — the `subject:` key sits inside each `pod.member` entry, naming that member) — who or what a pod's relationship is about is computed, not stored, by a simple two-branch rule. The two branches read properties at *different levels*, since a tool states its topic once for all the graphs beneath it while a member entry carries its own subject directly (`pod.ttl`): a `member` entry is a `pod:MemberGraph` carrying `pod:subject`, while a tool's graphs are `pod:FormGraph`s carrying no about-ness of their own, the tool's single `pod:formTopic` standing for all of them. **If the pod has any form tools**, the full set of distinct `pod:formTopic` values among them is the pod's subject (e.g. `Appointment.databook.md`, a two-member pod: `member` holds Dave's and Self's graphs, and its one form tool is about Sophia — subject is `:Sophia_Walker`); **otherwise** the subject is the full set of distinct `pod:subject` values among `member` — the pod's own active members (e.g. `Bob Johnson.databook.md`, a two-member pod with no tool but its note: subject is `:Self` and `:Bob_Johnson` together; `Fred Flintstone.databook.md`, likewise: `:Self` and `:Fred_Flintstone` together). `Boston Hub Society.databook.md` shows the first branch taking over from the second: as a three-member pod it would derive `:BHS_Service`, `:Bob_Johnson`, and `:Self` together, but its one manually-added form tool — BHS's own organizational profile, claimed by BHS — narrows the derived subject to `:BHS` alone. `Paradise.databook.md` carries two form tools — its Residence form, about `:Self`, and a Service Account form added by hand, about `:Alice_PGE_Account` — so its derived subject is both topics together; the rule and this check generalize to any number, a pod being free to hold as many tools as it likes. A tool's topic is explicitly **allowed** to duplicate a `member` subject — this is the normal shape for every template-declared form tool whose pod's `pod:member` content is just the generic `ContactInfoShape` contact-info stub (claimed by and about `:Self`) while the pod's real content lives in the tool, also about `:Self` (e.g. `Google.databook.md`, `SSN.databook.md`, `Paradise.databook.md`): the stub `member` isn't a distinct party the derived subject needs to separately surface, so the derivation switching to the tool set alone (ignoring `member`) is intended, not a masking bug. This check therefore only reports each pod's derived subject for reference — it does not flag member/tool subject overlap as a violation. Run:

```python
import re, yaml, glob

def frontmatter(path):
    text = open(path, encoding='utf-8').read()
    m = re.match(r'^---\n(.*?)\n---', text, re.DOTALL)
    return yaml.safe_load(m.group(1)) if m else None

for f in glob.glob('example/pod-spaces/**/*.databook.md', recursive=True):
    fm = frontmatter(f)
    if not fm:
        continue
    pod_block = fm.get('pod', {}) or {}
    if not pod_block.get('member'):
        continue
    # A member entry carries its own subject directly; a tool carries one
    # topic for all its graphs at once, so the two branches read different
    # levels (pod:subject on the graph vs pod:formTopic on the tool).
    pt = pod_block.get('member') or []
    pt = pt if isinstance(pt, list) else [pt]
    tools = pod_block.get('tool') or []
    tools = tools if isinstance(tools, list) else [tools]
    pt_subs = {t.get('subject') for t in pt}
    # pod:formTopic is scoped to pod:Form, so only a form tool
    # contributes; a pod holding only non-form tools (a browser, say) falls
    # to the pod:member branch below.
    form_tools = [t for t in tools if t.get('type', 'form') == 'form']
    tool_subs = {t.get('formTopic') for t in form_tools}
    derived = tool_subs if form_tools else pt_subs
    print(f'derived subject={sorted(s for s in derived if s)} {f}')
print()
print('Derived subjects listed above for every pod — member/tool subject overlap is allowed, not a violation.')
```

**YAML-5 — Pod-databook `title:` is the pod's name and matches its own folder's OS name, and the folder sits in its space's folder** (a scaffolding check — at runtime there is no folder at all, and the app's own record of the name is authoritative outright): `title:` is defined as the pod's own name — it is always exactly the name of the filesystem folder that holds the pod-databook, and the two are kept in sync (a folder rename means updating `title:` to match, never the reverse); `title:` is never an independent display-name override of the folder's name. The [Filename Convention](pod-databook.md#filename-convention) already requires a pod-databook's *filename root* to be an exact copy of its folder's own name, but that convention is about the filename — not the separate `title:` YAML field, which several other checks (notably PNG-1a's box-label match) treat as authoritative for what a pod "is called." The invariant: for every pod-databook under `example/pod-spaces/`, `title:` must equal `os.path.basename` of the folder it directly lives in, verbatim (same case/spacing/punctuation rule as the filename convention — no kebab-casing, no paraphrasing). The pod folder in turn must sit directly in the folder of the pod space the pod sits in: a folder named for its `pod.space.name`, or, for a pod with no `pod.space`, `Alice Walker (default)`, the default space's name as the app shows it (`DEFAULT_SPACE_NAME` in `helpers/databook_graphs.py`, plus ` (default)`). Run:

```python
import os, re, yaml

def frontmatter(path):
    text = open(path, encoding='utf-8').read()
    m = re.match(r'^---\n(.*?)\n---', text, re.DOTALL)
    return yaml.safe_load(m.group(1)) if m else None

found = []
for dirpath, _, filenames in os.walk('example/pod-spaces'):
    if 'under-development' in dirpath.split(os.sep):
        continue
    for fname in filenames:
        if fname.endswith('.databook.md'):
            path = os.path.join(dirpath, fname)
            fm = frontmatter(path)
            if fm:
                found.append((path, os.path.basename(dirpath), fm))

DEFAULT_FOLDER = 'Alice Walker (default)'

errors = 0
for path, folder_name, fm in found:
    title = fm.get('title')
    if folder_name != title:
        print(f'MISMATCH  {path}  folder={folder_name!r}  title={title!r}')
        errors += 1
    space = (fm.get('pod') or {}).get('space')
    want = space.get('name') if isinstance(space, dict) else DEFAULT_FOLDER
    have = os.path.basename(os.path.dirname(os.path.dirname(path)))
    if have != want:
        print(f'WRONG SPACE FOLDER  {path}  is in {have!r}, its space folder is {want!r}')
        errors += 1
print('OK — title: matches its folder, and every pod folder sits in its space folder.' if errors == 0 else f'{errors} mismatch(es) found.')
```

If a mismatch is found, the folder name is authoritative within this scaffolding — update `title:` to match it exactly, even when the existing `title:` reads more naturally (e.g. an honorific like `Dr. Jane Starostina` vs. folder `Jane Starostina`, or an expansion like `AT&T` vs. folder `ATT`): `title:` is not an independent display-name override, so it cannot legitimately diverge from the folder's own name — the mismatch is drift, not a deliberate choice, since the folder name is also what PNG-1a's diagram-box match keys off. If the *folder's* name is what's actually wrong (e.g. it should have been named `AT&T` all along), rename the folder itself instead, then update the pod-databook's filename and `title:` together to match the new folder name.

**YAML-6 — `:Self` must be a member of every one of the user's pods**: A pod-databook under `example/pod-spaces/` — the example user's own pods — can only ever have gotten there one of two ways: (1) the user created it themselves, in which case they (`:Self`) are trivially a member, or (2) someone else shared it with the user, in which case the share necessarily made `:Self` a member (a pod can't be "shared with" someone without them becoming a member of it). Either way, `:Self` must be one of the pod's active members — i.e. `:Self` must be the `pod:subject` of at least one of that pod's `member` — for **every** pod in `example/pod-spaces/`, regardless of how many members the pod has or what the pod's derived subject (YAML-4) is. This is strictest for a pod with only one `member` entry: that entry's subject must be `:Self`, full stop — never a tool's own `pod:formTopic` (see YAML-4's placement rule above), even when the pod's derived-from-tool subject is a third party (e.g. `Jane_Starostina`, `Sophia_Walker`, `Ginger`) and no other graph happens to exist yet. Pods with more members have more room, so `:Self` just needs to be one of the members alongside whichever other real members the pod has (already satisfied by every existing example, e.g. Bob Johnson, Fred Flintstone, Appointment, Boston Hub Society). This is not itself an OWL/SHACL-expressible constraint (same reasoning as YAML-4 — it requires dereferencing each `member` value's own `subject`, not just counting or matching cardinalities), so it's checked here instead. Run:

```python
import re, yaml, glob

def frontmatter(path):
    text = open(path, encoding='utf-8').read()
    m = re.match(r'^---\n(.*?)\n---', text, re.DOTALL)
    return yaml.safe_load(m.group(1)) if m else None

violations = 0
for f in glob.glob('example/pod-spaces/**/*.databook.md', recursive=True):
    if 'under-development' in f.split('/'):
        continue
    fm = frontmatter(f)
    if not fm:
        continue
    pod_block = fm.get('pod', {}) or {}
    if not pod_block.get('member'):
        continue
    pt = pod_block.get('member') or []
    pt = pt if isinstance(pt, list) else [pt]
    subs = [t.get('subject') for t in pt]
    if not any(s == ':Self' for s in subs):
        violations += 1
        print(f'VIOLATION member-subjects={subs} (no :Self) {f}')
print('All pods have :Self as a member.' if violations == 0 else f'{violations} violation(s) found.')
```

If a violation is found, add a new minimal graph claimed by and about `:Self` (following the pattern in `Medical.databook.md`, `Jane Starostina.databook.md`, or `Sophia's Health.databook.md` — a single `designated by` → `GivenName` triple is enough), assign it the next free `graph-<NN>`, put it in `member`, and move whatever was in that slot under a `tool` entry instead.

**YAML-7 — `pod:owner`'s two subset invariants: creator ⊆ owner, and owner ⊆ member-subjects**: There is no OWL/SHACL-expressible way to check either invariant, since both require dereferencing values or comparing across fields rather than counting/matching a single path's cardinality — the same reasoning as YAML-4/YAML-6. For every pod-databook under `example/pod-spaces/` (excluding `under-development/`) with a `pod.owner` value: (a) `pod.creator`'s own value must appear among `pod.owner`'s values — the creator is always at least the pod's initial owner, and this repo's example data never demonstrates a promotion, so today `pod.owner` always equals exactly `[pod.creator]`, but the check only requires creator ⊆ owner, not equality, so a future example demonstrating promotion (owner as a proper superset of creator) would still pass; (b) every value in `pod.owner` must equal the `pod:subject` of at least one of that pod's `pod.member` graphs — an owner must always be one of the pod's actual members, never a non-member. Run:

```python
import re, yaml, glob

def frontmatter(path):
    text = open(path, encoding='utf-8').read()
    m = re.match(r'^---\n(.*?)\n---', text, re.DOTALL)
    return yaml.safe_load(m.group(1)) if m else None

violations = 0
for f in glob.glob('example/pod-spaces/**/*.databook.md', recursive=True):
    if 'under-development' in f.split('/'):
        continue
    fm = frontmatter(f)
    if not fm:
        continue
    pod_block = fm.get('pod', {}) or {}
    owner = pod_block.get('owner') or []
    owner = owner if isinstance(owner, list) else [owner]
    if not owner:
        continue
    creator = pod_block.get('creator')
    if creator and creator not in owner:
        violations += 1
        print(f'VIOLATION {f}: creator {creator!r} not in owner {owner!r} (creator must be a subset of owner)')

    mt = pod_block.get('member') or []
    mt = mt if isinstance(mt, list) else [mt]
    member_subs = {t.get('subject') for t in mt}
    bad_owners = [o for o in owner if o not in member_subs]
    if bad_owners:
        violations += 1
        print(f'VIOLATION {f}: owner value(s) {bad_owners} not among member subjects {sorted(s for s in member_subs if s)}')
print('All pods satisfy the owner subset invariants.' if violations == 0 else f'{violations} violation(s) found.')
```

If a violation is found: for (a), add the missing creator value to `pod.owner`. For (b), either add a `pod.member` graph whose subject matches the owner value, or remove that value from `pod.owner` if it doesn't actually belong.

**YAML-8 — `pod:formGraph`'s and `pod:mapGraph`'s real upper bound is the pod's own member count: one graph per member, each with a distinct claimant**: The same holds for a map's `pod:mapGraph`, one graph per member who shares a position, and the script below reads every tool's graphs alike. `pod:formGraph` carries no OWL/SHACL-expressible maximum — `shacl/pod-shacl.ttl`'s `:LiveToolShape` asserts only `sh:minCount 1` — but in practice its upper bound is exactly the pod's own member count, since every value represents one of the pod's own members making their own claim about the tool's single `pod:formTopic` (see README.md's Tools section). Concretely, two things must both hold for every tool on every pod-databook under `example/pod-spaces/` (excluding `under-development/`): (a) each tool graph's `pod:claimant` must resolve to one of that same pod's own members — a tool's graph is never claimed by a non-member; and (b) within one tool, no two graphs may share the same claimant — each member gets at most one claim on that tool's topic. Together these two facts are what actually cap the count at the member count, rather than any cardinality restriction. The cap is per tool, not per pod: a pod carrying several tools may hold as many graphs in total as it has tools times members. This is not itself an OWL/SHACL-expressible constraint (same reasoning as YAML-4/YAML-6/YAML-7 — it requires dereferencing each graph's own `claimant`, and each `member` value's own `subject`, not just counting or matching cardinalities), so it's checked here instead.

"Resolves to one of the pod's members" is satisfied two ways, because a claimant is the party *really* making the claim rather than the member that mechanically carries it (see `pod.ttl`'s `pod:claimant` comment). Either the claimant **is** a `pod.member` subject directly — the ordinary case, covering every `p:Person` and every `service:Service` that claims under its own IRI — or it is the `service:providedBy` organization **of** a member subject, which is how a `service:ServiceProvider` member's content gets attributed to the organization behind it. Both of the example data's organization claimants take the second route: `Boston Hub Society.databook.md`'s graph-92 is claimed by `:BHS` while the member subject is `:BHS_Service`, and `Citibank.databook.md`'s graph-76 is claimed by `:Citibank` while the member subject is `:Citibank_Service`. The `providedBy` link lives in the graph Turtle, not the frontmatter, so the script below reads it out of the pod's own embedded graph bodies. Run:

```python
import re, yaml, glob

def frontmatter(path):
    text = open(path, encoding='utf-8').read()
    m = re.match(r'^---\n(.*?)\n---', text, re.DOTALL)
    return yaml.safe_load(m.group(1)) if m else None

violations = 0
for f in glob.glob('example/pod-spaces/**/*.databook.md', recursive=True):
    if 'under-development' in f.split('/'):
        continue
    fm = frontmatter(f)
    if not fm:
        continue
    pod_block = fm.get('pod', {}) or {}
    tools = pod_block.get('tool') or []
    tools = tools if isinstance(tools, list) else [tools]
    if not tools:
        continue
    mt = pod_block.get('member') or []
    mt = mt if isinstance(mt, list) else [mt]
    member_subs = {t.get('subject') for t in mt}
    # A pod:claimant may also be the service:providedBy organization of a
    # member subject — how a service:ServiceProvider member's content is
    # attributed to the organization behind it. Collect those too, reading the
    # providedBy links out of this pod's own embedded graph bodies.
    body = open(f, encoding='utf-8').read()
    provided = set()
    for svc, org in re.findall(
            r'(:\w+)\s+rdf:type[^.;]*?;[^.]*?service:providedBy\s+(:\w+)', body, re.DOTALL):
        if svc in member_subs:
            provided.add(org)
    allowed = member_subs | provided
    # The cap is per tool: each tool's own graphs must be claimed by distinct
    # members, but two different tools may each be claimed by the same member.
    for i, tool in enumerate(tools):
        graphs = tool.get('graph') or []
        graphs = graphs if isinstance(graphs, list) else [graphs]
        claimants = [g.get('claimant') for g in graphs]
        non_member = [c for c in claimants if c not in allowed]
        if non_member:
            violations += 1
            print(f"VIOLATION {f}: tool {i} graph claimant(s) {non_member} resolve to none of this pod's own members {sorted(s for s in allowed if s)}")
        seen, dup = set(), set()
        for c in claimants:
            (dup.add(c) if c in seen else seen.add(c))
        if dup:
            violations += 1
            print(f'VIOLATION {f}: tool {i} claimant(s) {sorted(dup)} repeat — each of a tool\'s graphs must be claimed by a distinct member')
print('All pods satisfy the tool-graph claimant invariants (member-only, distinct per tool).' if violations == 0 else f'{violations} violation(s) found.')
```

If a violation is found: for a tool graph claimed by a non-member, either add that claimant as a new `member` entry first, or — if the claimant is the organization behind a `service:ServiceProvider` that is already a member — add the missing `service:providedBy` triple to that service's own member graph, or reconsider whether the claim really belongs in this pod's tool at all. For a repeated claimant within one tool, merge the two graphs' content into one — a single member can only make one claim about a given tool's topic, not two.

**YAML-9 — pod tag well-formedness**: A pod's three tag fields — `pod.categoryTag`, `pod.userTag` and `pod.moduleTag` (`pod:categoryTag`/`pod:userTag`/`pod:moduleTag`, `pod.ttl`'s Pod Tags section) — are each optional and each 0..N, but they are different shapes and SHACL reaches different distances into each, so what is left for this check differs by kind. **`pod.categoryTag`** is a list of concept CURIEs, and `:SecretPodShape` checks each value is a `skos:Concept` in some scheme, so what is left here is only what synthesis hides: a value that is **not a string**, the field being **present but empty**, and a CURIE **repeated** on one pod, which RDF collapses to a single triple before validation runs. A tag together with one of its own broader concepts is deliberately not flagged: the broader one is redundant, being implied anyway, but harmless. **`pod.userTag`** is a plain string, and `shacl/pod-shacl.ttl`'s `:SecretPodShape` constrains it only to a non-empty one (`sh:minLength 1`), leaving all three of the original failure modes here. *Whitespace*: `" Ginger"` and `"Ginger"` are distinct strings that `sh:minLength` accepts equally, and a padded tag silently fails to match its own unpadded twin in a tag search. *Type confusion*: a YAML value that isn't a string at all — a bare `2027` parsing as an integer, or a nested mapping left behind by a hand edit — reaches synthesis as a non-string, and `helpers/databook_graphs.py`'s `emit_lit()` stringifies whatever it is rather than rejecting it. *Duplication*: RDF is a set, so a tag repeated twice under this property collapses to a single triple *before* validation ever runs, making the duplicate permanently invisible to SHACL no matter what constraint is written. **`pod.moduleTag`** is a nested mapping per value, and its three sub-keys become `pod:tagNamespace`/`pod:tagKey`/`pod:tagValue` on a `pod:ModuleTag` node that `:ModuleTagShape` constrains directly — spelling, cardinality and surrounding whitespace included. This check therefore does **not** repeat those regexes; duplicating them here would only let the two drift. What it covers for this kind is what no SHACL constraint can reach: a **sub-value that is not a string**, which `emit_lit()` stringifies into something that may well pass (a YAML float `1.2` becomes `"1.2"` and satisfies the reverse-DNS pattern outright); an **entry that is not a mapping at all**, typically a leftover flat `"AppleContacts/Christmas_List"` string from the retired opaque-string form, which SHACL can only report as three anonymous `sh:minCount` failures with no hint that the YAML shape is the problem; an **unrecognized extra sub-key**, which the emitter drops silently so RDF never learns it existed; the field being **present but empty**, indistinguishable in RDF from the field being absent; and **duplication**, which changes character here rather than disappearing — two identical entries synthesize two *distinct* blank nodes, so unlike a repeated literal the duplicate really is present after synthesis, but comparing sibling nodes needs a SPARQL query rather than any core SHACL constraint, and this repo uses `sh:sparql` nowhere. Deduplication is on the whole `(namespace, key, value)` triple, never on `(namespace, key)` alone: a contact sitting in three Apple Contacts Groups is legitimately three tags sharing one namespace and one key. Duplication *across* kinds is deliberately not flagged — the two properties are separate. This check reads YAML directly, before synthesis, which is the only point at which any of it is still observable. Run:

```python
import glob, re, yaml

TAG_SUBKEYS = ('namespace', 'key', 'value')

def frontmatter(path):
    text = open(path, encoding='utf-8').read()
    m = re.match(r'^---\n(.*?)\n---', text, re.DOTALL)
    return yaml.safe_load(m.group(1)) if m else None

def as_list(v):
    return [] if v is None else (v if isinstance(v, list) else [v])

violations = 0
for path in sorted(glob.glob('example/pod-spaces/**/*.databook.md', recursive=True)):
    if 'under-development' in path.split('/'):
        continue
    fm = frontmatter(path)
    if not fm or fm.get('type') != 'pod-databook':
        continue
    pod_block = fm.get('pod', {}) or {}

    # pod.categoryTag — a list of concept CURIEs. Their being concepts in a
    # scheme is :SecretPodShape's business; only the YAML shape and exact
    # duplicates, which RDF would collapse silently, are checked here.
    if 'categoryTag' in pod_block:
        values = as_list(pod_block.get('categoryTag'))
        if not values:
            print(f'VIOLATION {path}: categoryTag is present but empty — omit the field instead')
            violations += 1
        seen = set()
        for v in values:
            if not isinstance(v, str) or not v.strip():
                print(f'VIOLATION {path}: categoryTag value {v!r} is not a non-empty string')
                violations += 1
                continue
            if v in seen:
                print(f'VIOLATION {path}: categoryTag value {v!r} is duplicated')
                violations += 1
            seen.add(v)

    # pod.userTag — a plain string, so all three original failure modes
    # still apply to it unchanged.
    if 'userTag' in pod_block:
        values = as_list(pod_block.get('userTag'))
        if not values:
            print(f'VIOLATION {path}: userTag is present but empty — omit the field instead')
            violations += 1
        seen = set()
        for v in values:
            if not isinstance(v, str):
                print(f'VIOLATION {path}: userTag value {v!r} is not a string (quote it)')
                violations += 1
                continue
            if not v.strip():
                print(f'VIOLATION {path}: userTag has an empty/blank value')
                violations += 1
                continue
            if v != v.strip():
                print(f'VIOLATION {path}: userTag value {v!r} has leading/trailing whitespace')
                violations += 1
            if v in seen:
                print(f'VIOLATION {path}: userTag value {v!r} is duplicated')
                violations += 1
            seen.add(v)

    # pod.moduleTag — a nested namespace/key/value mapping per entry.
    # The namespace and key *spellings* are :ModuleTagShape's business
    # (sh:pattern); what is checked here is only the YAML shape SHACL never
    # sees.
    if 'moduleTag' in pod_block:
        entries = as_list(pod_block.get('moduleTag'))
        if not entries:
            print(f'VIOLATION {path}: moduleTag is present but empty — omit the field instead')
            violations += 1
        seen = set()
        for entry in entries:
            if not isinstance(entry, dict):
                print(f'VIOLATION {path}: moduleTag entry {entry!r} is not a mapping — '
                      f'it needs namespace/key/value sub-keys; the flat string form is retired')
                violations += 1
                continue
            extra = sorted(set(entry) - set(TAG_SUBKEYS))
            if extra:
                print(f'VIOLATION {path}: moduleTag entry has unrecognized sub-key(s) {extra}')
                violations += 1
            malformed = False
            for sub in TAG_SUBKEYS:
                if sub not in entry:
                    print(f'VIOLATION {path}: moduleTag entry is missing {sub}')
                    violations += 1
                    malformed = True
                    continue
                v = entry[sub]
                if not isinstance(v, str):
                    print(f'VIOLATION {path}: moduleTag {sub} {v!r} is not a string (quote it)')
                    violations += 1
                    malformed = True
                elif not v.strip():
                    print(f'VIOLATION {path}: moduleTag {sub} is empty/blank')
                    violations += 1
                    malformed = True
            if malformed:
                continue
            triple = (entry['namespace'], entry['key'], entry['value'])
            if triple in seen:
                print(f'VIOLATION {path}: moduleTag {triple!r} is duplicated on this pod')
                violations += 1
            seen.add(triple)

print('Every pod tag is well-formed.' if violations == 0 else f'{violations} violation(s) found.')
```

If a violation is found: quote a value that parsed as a number, trim the padding, drop the duplicate, restore a flat-string `moduleTag` entry to the three-sub-key mapping form, or delete a tag field that carries nothing rather than leaving it present and empty. Never "fix" a duplicate by moving one copy to a different tag kind just to silence the check — if the same label genuinely belongs to two kinds that is legal and this check already permits it, but a duplicate *within* one kind is always an editing slip. Nor should a repeated `(namespace, key)` pair be "fixed" by inventing a second key: a contact in two Apple Contacts Groups is two entries differing only in `value`, which is exactly right.

**YAML-10 — Tool and connector id naming convention and uniqueness**: A live tool is named by its own IRI, carried as its `pod.tool` entry's `id` — the id a block link in the pod's note resolves by (see [Tool Ids](pod-databook.md#tool-ids)). A live connector is named the same way, by its `pod.connector` entry's `id`, following its own flat pattern `http://www.example.org/elepod/connectors/connector-<NN>` in its own sequence, padded and checked exactly as tool ids are. In `example/pod-spaces/` that id follows the flat pattern `http://www.example.org/elepod/tools/tool-<NN>`, padded the way graph ids are — two digits up to `tool-99`, three from `tool-100` — and numbered in a single sequence across `example/pod-spaces/`, so no number is used twice. YAML-2 checks that every tool entry carries an `id` at all; this check checks what it says. The id is not related to the tool's kind, topic, position or pod, so nothing beyond the pattern and uniqueness is checked. Run:

```python
import glob, re, yaml

# A tool and a connector each have their own flat id sequence.
KINDS = {
    'tool':      re.compile(r'^http://www\.example\.org/elepod/tools/tool-(\d{2}|[1-9]\d{2,})$'),
    'connector': re.compile(r'^http://www\.example\.org/elepod/connectors/connector-(\d{2}|[1-9]\d{2,})$'),
}

def frontmatter(path):
    text = open(path, encoding='utf-8').read()
    m = re.match(r'^---\n(.*?)\n---', text, re.DOTALL)
    return yaml.safe_load(m.group(1)) if m else None

def as_list(v):
    return [] if v is None else (v if isinstance(v, list) else [v])

seen = {kind: {} for kind in KINDS}
errors = 0
for path in sorted(glob.glob('example/pod-spaces/**/*.databook.md', recursive=True)):
    if 'under-development' in path.split('/'):
        continue
    fm = frontmatter(path)
    if not fm or fm.get('type') != 'pod-databook':
        continue
    for kind, pattern in KINDS.items():
        for i, entry in enumerate(as_list((fm.get('pod') or {}).get(kind))):
            if not isinstance(entry, dict) or not entry.get('id'):
                continue  # YAML-2's finding, not this check's
            eid = entry['id']
            m = pattern.match(eid)
            if not m:
                print(f'MALFORMED  {path}  {kind} entry {i} id={eid!r} does not match http://www.example.org/elepod/{kind}s/{kind}-<NN>')
                errors += 1
                continue
            nn = int(m.group(1))
            if nn in seen[kind]:
                print(f'DUPLICATE  {kind}-{m.group(1)}  used by both {seen[kind][nn]!r} and {path!r}')
                errors += 1
            else:
                seen[kind][nn] = path
print('YAML-10: OK' if errors == 0 else f'YAML-10: {errors} issue(s) found')
```

If a malformed id is found, fix it to match the pattern. If a duplicate number is found, give the newer tool the next unused number — never renumber an existing tool's id, since a block link in some member's copy of the note may already resolve by it. As with YAML-3, this holds for `example/pod-spaces/` too, fictional as its data is.

**YAML-11 — `pod.space` well-formedness**: A pod in any space but the default carries `pod.space`, a mapping of three required string keys and one optional one — `id`, the space's own IRI, following the flat pattern `http://www.example.org/elepod/spaces/space-<N>`; `name`, the space's name; `root`, `"podcat:Person"`, `"podcat:Organization"` or `"podcat:Pet"`; and, optionally, `subject`, the party whose life the space holds (see [The `pod` Block](pod-databook.md#the-pod-block)). A pod in the default space carries no `pod.space` at all: `space-0`, its name and its subject `:Self` are synthesized by `helpers/databook_graphs.py` and never written, so no written mapping may name `:Self`. Every pod in one space restates the same mapping, so that each pod's synthesis is self-contained; this check verifies they agree. TTL-9 checks the rest over the synthesized triples. Run:

```python
import glob, re, yaml
from collections import defaultdict

ID = re.compile(r'^http://www\.example\.org/elepod/spaces/space-([1-9]\d*)$')
ROOTS = {'podcat:Person', 'podcat:Organization', 'podcat:Pet'}
REQUIRED, OPTIONAL = {'id', 'name', 'root'}, {'subject'}

def frontmatter(path):
    text = open(path, encoding='utf-8').read()
    m = re.match(r'^---\n(.*?)\n---', text, re.DOTALL)
    return yaml.safe_load(m.group(1)) if m else None

spaces, errors = defaultdict(set), 0
for path in sorted(glob.glob('example/pod-spaces/**/*.databook.md', recursive=True)):
    if 'under-development' in path.split('/'):
        continue
    fm = frontmatter(path)
    if not fm or fm.get('type') != 'pod-databook':
        continue
    space = (fm.get('pod') or {}).get('space')
    if space is None:
        continue  # the default space
    if not isinstance(space, dict):
        print(f'NOT A MAPPING  {path}  pod.space={space!r}')
        errors += 1
        continue
    keys = set(space)
    if not REQUIRED <= keys or keys - REQUIRED - OPTIONAL:
        print(f'KEYS  {path}  pod.space has {sorted(keys)}; required {sorted(REQUIRED)}, optional {sorted(OPTIONAL)}')
        errors += 1
    if not all(isinstance(v, str) and v.strip() == v and v for v in space.values()):
        print(f'NOT A STRING  {path}  pod.space values must all be non-empty, unpadded strings: {space!r}')
        errors += 1
        continue
    if not ID.match(space.get('id', '')):
        print(f'MALFORMED  {path}  pod.space.id={space.get("id")!r} is not .../spaces/space-<N> (space-0, the default, is never written)')
        errors += 1
    if space.get('root') not in ROOTS:
        print(f'ROOT  {path}  pod.space.root={space.get("root")!r} is not podcat:Person, podcat:Organization or podcat:Pet')
        errors += 1
    if space.get('subject') == ':Self':
        print(f'SELF  {path}  only the default space has subject :Self, and it is never written')
        errors += 1
    spaces[space.get('id')].add((space.get('name'), space.get('root'), space.get('subject')))

for sid, variants in sorted(spaces.items()):
    if len(variants) > 1:
        print(f'DISAGREE  {sid}  pods state it differently: {sorted(variants, key=str)}')
        errors += 1
print('YAML-11: OK' if errors == 0 else f'YAML-11: {errors} issue(s) found')
```

If an issue is found, copy the space's mapping from another pod already in it, or, for a new space, mint the next unused `space-<N>`.

**YAML-12 — the files named in a DataBook's graphs match `_pod-files`**: A file is a claim by the graph it is asserted in: a graph's files are the `sources:SourceItem` individuals in its own Turtle (`pod.ttl`'s `pod:CGraph`), each naming its file with `sources:fileName`. So every file in a pod folder's `_pod-files` must be named by exactly one source item in the pod's DataBook, and every name a source item gives must be a file there. The format is specified in [pod-databook.md](pod-databook.md#files). Four things must hold for every pod-databook under `example/pod-spaces/` (excluding `under-development/`): (a) the frontmatter carries no `file:` key on any `pod.member[]` or `pod.tool[].graph[]` entry, files being written in the Turtle alone; (b) each `sources:fileName` value is a plain file name — no `/`, no `\`, not `.` or `..` — and exists in the pod folder's `_pod-files`; (c) no name is given by two source items in the same DataBook; and (d) every file in `_pod-files` other than `.gitkeep` is named by some source item. The `.gitkeep` is not a file of the pod and may not be named. `_attachment-files` is outside this check: an attachment is named by no graph. This check reads each DataBook's text as written, frontmatter and Turtle body, and the folder beside it (a scaffolding check in that sense, since a running Elepod has no folder): RDF would collapse two identical source items, and nothing in a triple says whether a file exists on disk. Run:

```python
import glob, os, re, yaml

def as_list(v):
    return [] if v is None else (v if isinstance(v, list) else [v])

NAME = re.compile(r'sources:fileName\s+"([^"]*)"')
problems = pods = 0
for f in sorted(glob.glob('example/pod-spaces/*/*/*.databook.md')):
    if 'under-development' in f.split(os.sep):
        continue
    pods += 1
    text = open(f, encoding='utf-8').read()
    _, fm_text, body = text.split('---', 2)
    pod_block = (yaml.safe_load(fm_text) or {}).get('pod') or {}
    entries = [e for e in as_list(pod_block.get('member')) if isinstance(e, dict)]
    for t in as_list(pod_block.get('tool')):
        if isinstance(t, dict):
            entries += [g for g in as_list(t.get('graph')) if isinstance(g, dict)]
    for e in entries:
        if 'file' in e:
            gid = str(e.get('id', '?')).rsplit('/', 1)[-1]
            problems += 1; print(f'FILE KEY on {gid} in {f}: name the file with a sources:fileName in the Turtle instead')
    folder = os.path.join(os.path.dirname(f), '_pod-files')
    on_disk = {n for n in os.listdir(folder) if n != '.gitkeep'} if os.path.isdir(folder) else set()
    named = set()
    for n in NAME.findall(body):
        if n in ('', '.', '..', '.gitkeep') or '/' in n or '\\' in n:
            problems += 1; print(f'BAD NAME {n!r} in {f}'); continue
        if n not in on_disk:
            problems += 1; print(f'MISSING {n!r} named in the Turtle, not in _pod-files: {f}')
        if n in named:
            problems += 1; print(f'NAMED TWICE {n!r} in {f}')
        named.add(n)
    for n in sorted(on_disk - named):
        problems += 1; print(f'UNNAMED {n!r} in _pod-files, no source item names it: {f}')
print(f'YAML-12: {pods} pods checked.', 'OK' if problems == 0 else f'{problems} issue(s) found')
```

If an issue is found, assert a source item naming the file in the graph that claims it, or remove the file or the stale source item; a file two graphs both want is two files, one apiece.

**YAML-13 — a copied value names the graph its origin claim sits in**: A value copied from another party's claim carries `prov:wasDerivedFrom`, naming the graph in which that party claimed it (README's [Graphs](README.md#graphs)). For every `prov:wasDerivedFrom` in the Turtle of a pod-databook under `example/pod-spaces/` (excluding `under-development/`): (a) the graph holding it is linked by its DataBook's `tpod` block; (b) the value names a graph some pod links, and not the holding graph itself; and (c) that graph's claimant differs from the holding graph's, since a copy of one's own claim records nothing. For each copy the check also prints who in the holding pod was outside the origin pod's members, which is who the app's warning would have named (app-behavior.md's [Copying Content Between Pods](app-behavior.md#copying-content-between-pods)), for review by eye: that no one did means the copy was made without a warning. It reads each DataBook's frontmatter and Turtle as written, since a claimant and a pod's members are written in the frontmatter. Run:

```python
import glob, os, re, yaml

def as_list(v):
    return [] if v is None else (v if isinstance(v, list) else [v])

MARK = re.compile(r'<!-- databook:graph: (\S+)#graph -->')
DERIVED = re.compile(r'prov:wasDerivedFrom\s+<([^>]+)>')
graphs = {}   # graph id -> (claimant, pod file)
members = {}  # pod file -> set of member subjects
copies = []   # (holding graph id, origin graph id, pod file)
for f in sorted(glob.glob('example/pod-spaces/*/*/*.databook.md')):
    if 'under-development' in f.split(os.sep):
        continue
    _, fm_text, body = open(f, encoding='utf-8').read().split('---', 2)
    pod_block = (yaml.safe_load(fm_text) or {}).get('pod') or {}
    mem = [e for e in as_list(pod_block.get('member')) if isinstance(e, dict)]
    members[f] = {e.get('subject') for e in mem}
    entries = list(mem)
    for t in as_list(pod_block.get('tool')):
        if isinstance(t, dict):
            entries += [g for g in as_list(t.get('graph')) if isinstance(g, dict)]
    for e in entries:
        graphs[e.get('id')] = (e.get('claimant'), f)
    parts = MARK.split(body)
    for gid, text in zip(parts[1::2], parts[2::2]):
        text = text.split('`' * 3, 1)[0]
        for origin in DERIVED.findall(text):
            copies.append((gid, origin, f))

problems = 0
for gid, origin, f in copies:
    name, oname = gid.rsplit('/', 1)[-1], origin.rsplit('/', 1)[-1]
    if gid not in graphs:
        problems += 1; print(f'UNLINKED {name} in {f}: holds a copy but no pod entry links it'); continue
    if origin not in graphs:
        problems += 1; print(f'NO ORIGIN {name} → {oname}: names no graph of any pod'); continue
    holder, origin_claimant = graphs[gid][0], graphs[origin][0]
    if origin == gid:
        problems += 1; print(f'SELF {name}: names its own graph as the origin')
    elif origin_claimant == holder:
        problems += 1; print(f'OWN CLAIM {name} → {oname}: both claimed by {holder}; a copy of one\'s own claim records nothing')
    new = sorted(m for m in members[f] - members[graphs[origin][1]] if m)
    print(f'copy  {name} ({holder}) ← {oname} ({origin_claimant}); new to it: {", ".join(new) if new else "no one (no warning)"}')
print(f'YAML-13: {len(copies)} copied value(s) checked.', 'OK' if problems == 0 else f'{problems} issue(s) found')
```

If an issue is found, point `prov:wasDerivedFrom` at the graph where the other party claimed the value, or remove it where the value was the holding graph's own claimant's to begin with.

## FS — filesystem and documentation checks

These read the **filesystem** — folder structure, filenames, which image files exist — and the documentation prose that refers to them. All of it is development scaffolding (see [storage.md](storage.md)): these keep this repo internally consistent and say nothing about how a running Elepod stores anything.


**FS-1 — Validation documentation completeness**: The `## Validation` section of `example.md` must document a single validator, `helpers/validate.py`, run from the repo root as `python3 helpers/validate.py`. There are no "tiers" — that two-tier split (a global merged-data run plus a per-graph run) was retired because merging every pod into one default graph unions facts that the self-containment convention deliberately keeps per-graph, manufacturing violations no real query would see (the same reasoning as the [Named graph scoping of `BFO_0000115`](CLAUDE.md#key-architectural-patterns) note). The script walks every pod-databook under `example/pod-spaces/` (skipping `under-development/`), validating **each pod in isolation from every other pod** — no two pods' data ever reach the same `shacl validate` call — and gives each pod two passes:

1. **Pod pass** — data is the pod's whole content at once: every one of its embedded graphs' Turtle (via `databook_graphs.iter_graph_blocks()`) plus the `pod:` triples synthesized from that pod's own `pod.*` frontmatter (via `databook_graphs.process_pod_databook()`, shared with `helpers/yaml-to-rdf.py`). Shapes are the four general shapes files merged into one graph with `owl:imports` stripped: `shacl/pod-shacl.ttl`, `shacl/persona-shacl.ttl`, `shacl/organization-shacl.ttl`, `shacl/service-shacl.ttl`. The graph Turtle must be in this data, not just the frontmatter triples — `:SharedPodShape` constrains `creator`/`owner` with `sh:class p:Person` and `:CGraphShape` constrains `claimant` with `sh:or ( [sh:class p:Person] [sh:class o:Organization] [sh:class service:Service] )`, and those individuals are typed only in the graph Turtle. This pass is the only thing that validates `pod-shacl` against real instance data.
2. **Template pass** — each graph carrying a `shape:` value, checked on its own against the shape that value names. Since `pod:shape`'s range is `sh:NodeShape` (`pod.ttl`), the value already names the shape directly, with no label-to-shape resolution; the script's `SHAPE_TO_FILE` table only maps that shape's local name to which physical `*-shacl.ttl` file defines it, since `pshapes:` shapes are split across `shacl/persona-shacl.ttl` and `shacl/contactinfo-shacl.ttl`. A graph with no `template:` value is skipped. A shapes file whose shapes reach another file's shape through `sh:node` has that file loaded beside it, per the script's `SHAPE_DEPENDENCIES` table (`other/shacl/marriages-shacl.ttl` loads `other/shacl/mentions-shacl.ttl`). Each resolved shape is scoped so it can't fire outside the one graph being checked: every other shape co-located in the same physical file is deactivated, and — only for `ContactInfoShape` (`sh:targetClass persona:Person`, the one class broad enough to risk an incidental same-type individual, e.g. a bare `:Self` reasserted by the self-containment convention) — the shape is re-targeted (`sh:targetNode`) at only the *substantive* `persona:Person` individual(s) in that graph.

The two passes use **different base merges**, both built once per run: `pod-category-templates.ttl` is in the template pass's base but deliberately excluded from the pod pass's, so `pod-shacl`'s `:PodShape` can't fire on the 102 `ctpl:*TemplatePod` individuals — generic class-level content bound to no real person. The script exits non-zero on any violation or unresolved shape, so it doubles as a CI-style gate.

`example.md` must also document the **merged whole-example dump** (`helpers/extract-all.py` + `helpers/yaml-to-rdf.py` + `riot`) separately from validation, with the warning that the general shapes must never be run against it. That dump exists for the questions that genuinely need the union — TTL-1's cross-pod reachability, and loading the example into a triplestore — not for SHACL. If the algorithm changes, update `example.md`'s Validation section and `helpers/validate.py` to match.

**FS-2 — PNG file location**: The diagram PNG for every embedded graph (each `pod.member`/`pod.tool[].graph` entry across every pod-databook under `example/pod-spaces/`) must be stored directly in `example/graphs/images/` (flat, no subfolders — not `images/example/`). Files in `under-development/` are excluded. There is no exemption: **every** embedded graph gets a PNG, whether or not any of the 17 diagrams draws it (PNG-2) — being undrawn has no bearing on whether a graph is diagrammed individually or documented.

**FS-3 — PNG filename convention**: Every diagram PNG in `example/graphs/images/` must use the same base filename as the graph's own `pod.member[]`/`pod.tool[].graph[].id` local-name (the string after the final `/`), with `.png` appended. For example, id local-name `graph-14` → `graph-14.png`. If the PNG does not yet exist, the graph's Diagram cell in `example.md` must be marked `*(todo)*` rather than left blank. This applies uniformly to every graph.

**FS-4 — No broken image links in `README.md`/`example.md`/`app-behavior.md`**: Every PNG path referenced in `README.md`, `example.md`, or `app-behavior.md` (both `<img src="...">` tags and `[view](...)` table links) must resolve to an actual file on disk. Run:

```bash
python3 -c "
import re, os
content = open('README.md').read() + open('example.md').read() + open('app-behavior.md').read()
pngs = [m.group(1) for m in re.finditer(r'src=[\"\\'](.*?\.png)[\"\\']', content)]
pngs += [m.group(1) for m in re.finditer(r'\]\((example/[^\s\"\']+\.png)\)', content)]
missing = [p for p in sorted(set(pngs)) if not os.path.exists(p)]
[print('MISSING:', p) for p in missing] or print('All PNG refs OK')
"
```

If any `MISSING:` lines appear, either add the file or update the link.

**FS-5 — `example/pod-spaces/` holds one folder per pod space, and in each one folder per pod, none nested**: **This whole check is a scaffolding check.** Elepod persists nothing in the user's filesystem (see [storage.md](storage.md)), so at runtime there are no folders and no marker; every rule below governs `example/pod-spaces/`, the layout this repo carries on disk so that real pod content can be validated and diagrammed before there is an app to hold it (see [Development Scaffolding](pod-databook.md#development-scaffolding) in pod-databook.md). Pods do not nest, and neither do pod spaces, and the scaffolding mirrors both: every pod-databook sits at exactly `example/pod-spaces/<Space>/<Name>/<Name>.databook.md` — in a space folder directly under `example/pod-spaces/`, then a pod folder directly in that, whose name equals the databook's filename stem verbatim (see the [Filename Convention](pod-databook.md#filename-convention)) — and no pod folder sits inside another. A space folder is not a pod: it holds pod folders and nothing else. A folder is a **pod** iff it directly contains a `_pod-files` folder — that folder is simultaneously the pod's files and its marker; an optional `_attachment-files` folder holds the pod's attachments and marks nothing — and the `*.databook.md` carrying the pod's structured content must agree with it in both directions, which is what keeps the scaffolding from drifting. This check reads no frontmatter; that each pod folder sits in the folder of the space its `pod.space` names is YAML-5. Like everything else here, these rules are meaningless once the app ships. The rules:

1. **Nothing sits loose in `example/pod-spaces/` or in a space folder** — a (non-hidden) file directly in either is an error.
2. **Every folder directly in `example/pod-spaces/` is a space folder**: it holds no pod-databook, no `_pod-files` and no `_attachment-files` of its own, and at least one pod folder.
3. **Every folder directly in a space folder is a pod**, holding exactly one pod-databook: never more, since a `pod:Pod` is self-contained and two pods sharing a folder would make a file in it ambiguously part of both; and never none, a folder with nothing in it being an empty/placeholder folder and one holding files but no databook being stray content outside any pod.
4. **The databook's stem equals its folder's name**, verbatim: `<Name>.databook.md` in `<Name>/`.
5. **No pod folder nests inside another**: no subfolder of a pod folder, at any depth, holds a pod-databook or a `_pod-files` folder. A pod folder holds nothing besides its databook, an optional `<Name>.md` note, an optional `<Name>.meta.md` meta note, its `_pod-files`, and an optional `_attachment-files`; anything else in it is an error.
6. **`_pod-files` sits directly inside its pod folder and is flat** — plain files only, no subfolder and no pod-databook.
7. **Every pod has a `_pod-files` folder**, empty or not; since git cannot track an empty directory, a pod with no files carries a `.gitkeep` in it.
8. **`_attachment-files` is optional, sits directly inside its pod folder and is flat** — plain files only, no subfolder and no pod-databook, and it is never a pod marker. A pod with no attachments has none, and needs no `.gitkeep` because the folder is absent.

Hidden files — any whose name begins with a dot — are not pod content, so they never make an otherwise empty folder count as occupied. Run:

```python
import os

ROOT = 'example/pod-spaces'
ATTACH = '_pod-files'   # the reserved subfolder that is also the pod marker
ATTACH_OPT = '_attachment-files'   # optional flat folder of the pod's attachments; never a marker
SUFFIX = '.databook.md'

def visible(names):
    return [n for n in names if not n.startswith('.')]

errors = []

def loose_files(folder):
    for name in sorted(visible(os.listdir(folder))):
        if os.path.isfile(os.path.join(folder, name)):
            errors.append(f'LOOSE FILE: {name!r} sits directly in {folder} (only folders belong here)')

# 1. Nothing loose in example/pod-spaces/ itself.
loose_files(ROOT)
pods = 0
for space in sorted(visible(os.listdir(ROOT))):
    sfull = os.path.join(ROOT, space)
    if not os.path.isdir(sfull) or space == 'under-development':
        continue
    # 2. A space folder is not a pod, and holds at least one pod folder.
    loose_files(sfull)
    if any(f.endswith(SUFFIX) for f in os.listdir(sfull)) or os.path.isdir(os.path.join(sfull, ATTACH)):
        errors.append(f'NOT A SPACE: {space!r} directly holds a pod-databook or {ATTACH} (pods sit one level deeper)')
    folders = [f for f in sorted(visible(os.listdir(sfull)))
               if os.path.isdir(os.path.join(sfull, f)) and f != 'under-development']
    if not folders:
        errors.append(f'EMPTY SPACE: {space!r} holds no pod folder')

    for folder in folders:
        full = os.path.join(sfull, folder)
        where = f'{space}/{folder}'
        # 3. Every folder in a space folder is a pod: exactly one databook directly in it.
        books = sorted(f for f in os.listdir(full) if f.endswith(SUFFIX))
        if not books:
            has_file = any(visible(fns) for _, _, fns in os.walk(full))
            errors.append(f'NOT A POD: {where!r} holds no {SUFFIX}'
                          + (' but holds files' if has_file else ' and no files (empty/placeholder)'))
            continue
        pods += 1
        if len(books) > 1:
            errors.append(f'TOO MANY PODS: {where!r} has {len(books)} pod-databooks (expected exactly 1): {books}')
        # 4. The databook's stem is the folder's name, verbatim.
        for b in books:
            if b[:-len(SUFFIX)] != folder:
                errors.append(f'STEM MISMATCH: {where}/{b} (expected {folder}{SUFFIX})')
        # 7. Every pod has its marker folder.
        if not os.path.isdir(os.path.join(full, ATTACH)):
            errors.append(f'MISSING {ATTACH}: pod {where!r} has none (every pod has one, empty or not)')
        # 5. A pod folder holds only its databook, note, meta note, _pod-files and an optional _attachment-files.
        allowed = {folder + SUFFIX, folder + '.md', folder + '.meta.md', ATTACH, ATTACH_OPT, 'under-development'}
        extra = sorted(n for n in visible(os.listdir(full)) if n not in allowed)
        if extra:
            errors.append(f'STRAY CONTENT: pod {where!r} holds {extra} (only its databook, note, meta note, {ATTACH} and {ATTACH_OPT} belong here)')
        # 5, 6 and 8. Below the pod folder: no nested pod, and flat _pod-files and _attachment-files.
        for dirpath, dirnames, filenames in os.walk(full):
            dirnames[:] = [d for d in dirnames if d != 'under-development']
            if dirpath == full:
                continue
            rel = os.path.relpath(dirpath, ROOT)
            if os.path.basename(dirpath) == ATTACH:
                if os.path.dirname(dirpath) != full:
                    errors.append(f'NESTED POD: {rel!r} is a pod marker below pod {where!r} (pods do not nest)')
                if dirnames:
                    errors.append(f'NESTED FOLDER IN {ATTACH}: {rel!r} contains {sorted(dirnames)} (files are flat)')
            if os.path.basename(dirpath) == ATTACH_OPT:
                if os.path.dirname(dirpath) != full:
                    errors.append(f'NESTED {ATTACH_OPT}: {rel!r} sits below pod {where!r} but not directly in it')
                if dirnames:
                    errors.append(f'NESTED FOLDER IN {ATTACH_OPT}: {rel!r} contains {sorted(dirnames)} (attachments are flat)')
            stray = sorted(f for f in filenames if f.endswith(SUFFIX))
            if stray:
                errors.append(f'NESTED POD: {rel!r} holds {stray} below pod {where!r} (pods do not nest)')

print(f'{ROOT}: ' + (f'{len(errors)} issue(s) found:' if errors
                     else f'OK — {pods} pods, one folder each, in their space folders, none nested.'))
for e in errors:
    print(' -', e)
```

If a `TOO MANY PODS` or `NESTED POD` issue is found, move the extra pod out to its own new folder in the folder of its space, named after the pod. A `STEM MISMATCH` means the databook's filename or its folder is misnamed; rename whichever is wrong, and keep `title:` in step (YAML-5). An empty/placeholder folder is not necessarily an error — flag it to the user rather than deleting it, since it may be a deliberate placeholder for content not yet added. Pod-databook files routinely carry substantial body content (one `### Graph NN` section per embedded graph) — this is expected and not itself a violation of this check, which only validates folder layout, not file size or content.

**FS-6 — every image on disk is referenced by the documentation**: FS-4 verifies the forward direction — that every image a document references actually exists. This is the inverse: that every PNG under `images/` and `example/images/` is referenced by at least one Markdown file. An unreferenced image is normally a misplaced export or a leftover from a renamed diagram, invisible to every other check precisely because nothing points at it; without this check such a file can sit in the tree indefinitely and be committed by accident. Note this deliberately covers only the two diagram directories, not `example/graphs/images/`, whose per-graph PNGs are generated by `helpers/draw.py` and linked from example.md's graph tables rather than embedded. Run:

```python
import re, glob, os

DIRS = ['images/**/*.png', 'example/images/*.png']
docs = [f for f in glob.glob('**/*.md', recursive=True)
        if 'under-development' not in f.split('/')]

referenced = set()
for f in docs:
    text = open(f, encoding='utf-8').read()
    referenced |= set(re.findall(r'(?:example/)?images/[\w./-]+\.png', text))

on_disk = set()
for pattern in DIRS:
    on_disk |= set(glob.glob(pattern, recursive=True))

orphans = sorted(on_disk - referenced)
for o in orphans:
    print(f'VIOLATION {o}: present on disk but referenced by no Markdown file')
print('Every image on disk is referenced by the documentation.' if not orphans
      else f'{len(orphans)} unreferenced image(s) found.')
```

If a violation is found, decide which way the discrepancy should be resolved: either the image is wanted, and whichever document should embed it is missing its reference (add it, and see FS-4 for the forward direction), or it is a stray — a save that went to the wrong folder, or the old name of a renamed diagram — and should be deleted. Do not simply add a reference to make the check pass; an image nothing needed is a file that should not be in the tree.

**FS-7 — "secret" and "private" are used as README.md defines them**: README.md opens with a "Secret and private" statement. **Secret** means never shared with anyone else: a member's own copy of a pod and what is on it, and the Assistant chat. **Private** means shared within a pod: each member who receives it may keep and use it as their own, with anything acting only for them, but never pass it to anyone who did not receive it. This check reads every tracked `.md`, `.ttl` and `.py` file as text, outside `project_files/`. It is a text check, so a `.ttl` file is read as prose and not parsed. It **fails** on any phrase that applies "private" to something never shared, or that uses "confidential". It skips the lines that state the definitions: README.md's statement, CLAUDE.md's rule and this check itself. It then **prints**, for review by eye, every other "private" that is not "private key" or "private equity". Each of those must name something shared within a pod. Run:

```python
import re, glob

BANNED = [
    r'wholly private', r'private to (?:that|the|one|this) member', r'private to (?:her|his|their) instance',
    r'private (?:meta )?note', r'private (?:free-text )?tags?\b', r'private (?:agent |Assistant )?chat',
    r'private conversation between the user', r'records privately', r'badged \(🔒\) as private',
    r'private files?\b', r'\bconfidential\b',
]
EXEMPT = re.compile(r'private (?:key|equity)', re.I)
files = [f for pat in ('**/*.md', '**/*.ttl', '**/*.py') for f in glob.glob(pat, recursive=True)
         if not f.startswith('project_files/') and 'under-development' not in f.split('/')]
# The definitions themselves name the words they rule on: README.md's statement, CLAUDE.md's rule,
# and this check, from its own heading to the end of integrity.md.
DEFINES = ('**Secret and private.**', '**Secret vs. private**')
fails, review = [], []
for f in sorted(files):
    in_fs7 = False
    for n, line in enumerate(open(f, encoding='utf-8'), 1):
        in_fs7 = in_fs7 or (f == 'integrity.md' and line.startswith('**FS-7'))
        if in_fs7 or line.startswith(DEFINES):
            continue
        for b in BANNED:
            for m in re.finditer(b, line, re.I):
                fails.append(f'{f}:{n}: "{m.group(0)}"')
        for m in re.finditer(r'\bprivate(?:ly)?\b', line, re.I):
            if not EXEMPT.match(line, m.start()) and not any(re.search(b, line, re.I) for b in BANNED):
                review.append(f'{f}:{n}: …{line[max(0, m.start() - 60):m.end() + 40].strip()}…')
print('FS-7: ' + (f'{len(fails)} banned use(s):' if fails else 'no banned use of "private" or "confidential".'))
for x in fails:
    print('  FAIL', x)
print(f'{len(review)} other "private" for review (each must name something shared within a pod):')
for x in review:
    print('  ', x)
```

A FAIL means a never-shared thing has been called private: change the word to "secret". A reviewed line that names something never shared is the same error and gets the same fix. Do not add a phrase to `EXEMPT` to make the check pass. That list is for terms of art only.
