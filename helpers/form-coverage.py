#!/usr/bin/env python3
"""
form-coverage.py — integrity.md's TTL-10: every property a user can state is a
field of some form.

The app's forms are the only place a user sees or enters structured content:
each field is derived from one sh:property constraint of the graph's own
pod:shape (app-behavior.md's "Form Fields from SHACL Shapes"). Shapes are open,
so a triple no constraint names still validates, but no form shows it, and
neither the user nor the Assistant can enter it. This check closes that gap
from both sides:

  (a) Ontology-wide. Every property declared in persona.ttl, organization.ttl,
      service.ttl, other/*.ttl and persona-ext/*.ttl, and every CCO/BFO
      property persona.ttl profiles with p:usesCCOProperty, is a path in at
      least one form shape — the shapes helpers/validate.py's SHAPE_TO_FILE
      registry lists, which is also the Add Tool dialog's list — unless it is
      on the EXEMPT list below.

  (b) Per graph (a service member's own graph aside: the organization or
      service identity it presents is written by the service, not typed by
      the user). Every predicate a graph in example/pod-spaces/ uses is a path
      reachable from that graph's own pod:shape, and every value of
      "designated by" (cco:ont00001879) is of a designator class one of those
      paths names — so an email address in a Contact Info graph needs an
      email field, not merely some designated-by field. A designator's own
      text value (cco:ont00001765) is what its field holds, so it is never
      a field of its own.

  (c) Every individual-valued field of a form says how its value comes to
      exist, with a DASH editor (dash:editor): a field is individual-valued
      when its constraint names a class (sh:class, sh:or of classes), a node
      shape (sh:node) or sh:nodeKind sh:IRI. Only a constraint hung directly
      on a named shape is a field; one nested inside another field's
      qualified value shape is part of that field's sub-form. A pure inverse
      path is validation, not a field, and a shape's pod:topicProperty is
      written by the app, not typed.

  (d) Every field whose editor is dash:InstancesSelectEditor (pick an
      existing individual, or create one) names classes some shape targets,
      so the app has a creation sub-form to open for "New ...". A class no
      shape targets passes when shapes target subclasses of it: "New ..."
      then offers a choice among them (a mention: a person or an
      organization).

  (e) Node by node. Every individual a graph creates — one whose class some
      shape targets, or that a field reaches through its sh:node (directly or
      in a qualified value shape) — carries only predicates that are
      top-level fields of those creating shapes. (b) asks only whether a
      predicate is a field somewhere in the form, so a place's located-in
      would pass on a card's Kept in field alone; (e) asks it of the place
      shape. Parties are checked as member entries, and files (sources:
      classes) carry metadata the app writes when a file is kept.

A shape's fields are found by walking sh:property, sh:node,
sh:qualifiedValueShape, sh:and/sh:or/sh:xone, and, for an sh:class value, the
shapes whose sh:targetClass is that class (a designator's own text-value
shape, say). The walk never follows sh:class into a shape targeting a whole
party (p:Person, CCO Person, o:Organization): the general Person shape in
shacl/persona-shacl.ttl validates every graph but is not a form.

Usage (from the repo root):
    python3 helpers/form-coverage.py
Exit: 0 when both halves pass, 1 otherwise.
"""
import glob
import os
import re
import sys

import rdflib
import rdflib.collection
import yaml
from rdflib.namespace import OWL, RDF, RDFS, SH

DASH = rdflib.Namespace("http://datashapes.org/dash#")
POD_TOPIC_PROPERTY = rdflib.URIRef("http://mee.foundation/ontologies/pod#topicProperty")

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(REPO)
sys.path.insert(0, os.path.join(REPO, "helpers"))

from databook_graphs import PREFIXES  # noqa: E402
from validate import SHAPE_NS, SHAPE_TO_FILE  # noqa: E402

P = rdflib.Namespace("http://mee.foundation/ontologies/persona#")
CCO = rdflib.Namespace("https://w3id.org/cco-domains/cco/")
DESIGNATED_BY = CCO.ont00001879

# Classes naming a whole party: the walk never follows sh:class into a shape
# targeting one of these, since such a shape is the party's general shape,
# not a field of the form that names the party.
PARTY_CLASSES = {
    P.Person,
    CCO.ont00001262,
    rdflib.URIRef("http://mee.foundation/ontologies/organization#Organization"),
}

# Properties no form needs a field for, because the user never types them.
CONTACT_INFO = rdflib.URIRef("http://mee.foundation/ontologies/persona/shapes#ContactInfoShape")
ORG = rdflib.URIRef("http://mee.foundation/ontologies/organization#Organization")
SERVICE_NS = "http://mee.foundation/ontologies/service#"
SOURCES_NS = "http://mee.foundation/ontologies/sources#"
EXEMPT_NAMESPACES = {
    # File metadata: the app writes it when a file is kept.
    "http://mee.foundation/ontologies/sources#",
    # Member identity of a service: written by the joining service, or by the
    # app when the user sets up their Assistant.
    "http://mee.foundation/ontologies/service#",
}
EXEMPT = {
    RDF.type, RDFS.label,
    # Origin of a copied value: written by the app when the user copies a
    # value from another party's claim (README's Graphs, Copied values).
    rdflib.URIRef("http://www.w3.org/ns/prov#wasDerivedFrom"),
    # The rdf:Statement reifying a copied literal that its subject holds
    # directly, which is what carries that literal's origin.
    RDF.subject, RDF.predicate, RDF.object,
    # Topic links: written with a form whose topic is the user's own thing,
    # tying that topic to :Self.
    P.hasVehicle, P.hasPet, P.hasIdentityDocument, P.hasBankAccount,
    P.hasMarriage,
    CCO.ent00000045,  # holds user account
    CCO.ent00000073,  # has payment card
    # The value slot of a designator field: a designator's own text is what
    # the field holds, not a field of its own.
    CCO.ont00001765,  # has text value
    CCO.ont00001769,  # has decimal value
    CCO.ont00001863,  # uses measurement unit
    # CCO kinship: written by the app from a confirmed p:RelativeMention,
    # whose relationship and person are the form's fields.
    CCO.ont00001780,  # has mother
    CCO.ont00001786,  # is mother of
    CCO.ont00001946,  # has father
    CCO.ont00001985,  # is father of
    CCO.ont00001953,  # has parent
    CCO.ont00001995,  # is parent of
    CCO.ont00001987,  # has daughter
    CCO.ont00001858,  # is daughter of
    CCO.ont00001839,  # has son
    CCO.ont00001835,  # is son of
    CCO.ont00001842,  # is child of
    CCO.ont00001902,  # is sibling of
    CCO.ont00001774,  # has brother
    CCO.ont00001883,  # is brother of
    CCO.ont00001792,  # has sister
    CCO.ont00001851,  # is sister of
    CCO.ont00001804,  # is spouse of
    CCO.ont00001802,  # has husband
    CCO.ont00001957,  # is husband of
    CCO.ont00001871,  # has wife
    CCO.ont00001887,  # is wife of
    # A file represents the paper or card it is a scan or photo of: written
    # when the file is kept, with the rest of its sources: metadata.
    CCO.ont00001938,  # represents
    # Reference data: a model's make, in the vendored vehicle model subset.
    rdflib.URIRef("http://mee.foundation/ontologies/vehicles#modelMake"),
}
# Documentation annotation properties (CLAUDE.md's README Coverage
# exceptions): infrastructure for self-documenting the ontology.
DOC_ANNOTATIONS = {
    P.usesRequiredClass, P.usesOptionalClass, P.usesCCOClass,
    P.usesCCOProperty, P.usagePattern, P.usesChEBIClass, P.usesDrOnClass,
}

ONTOLOGY_FILES = (["persona.ttl", "organization.ttl", "service.ttl"]
                  + sorted(glob.glob("other/*.ttl"))
                  + sorted(glob.glob("persona-ext/*.ttl")))


def exempt(p):
    return p in EXEMPT or any(str(p).startswith(ns) for ns in EXEMPT_NAMESPACES)


def load_shapes():
    g = rdflib.Graph()
    for f in glob.glob("**/shacl/*.ttl", recursive=True):
        if "under-development" in f.split(os.sep):
            continue
        g.parse(f)
    return g


class Fields:
    """The fields reachable from one form shape: each path, and for each the
    classes its values are constrained to (empty = unconstrained)."""

    def __init__(self, shapes, by_target):
        self.shapes = shapes
        self.by_target = by_target
        self.paths = {}

    def add_path(self, path, classes):
        sh = self.shapes
        if isinstance(path, rdflib.URIRef):
            self.paths.setdefault(path, set()).update(classes)
            return
        inv = sh.value(path, SH.inversePath)
        if inv is not None:
            self.add_path(inv, classes)
            return
        if (path, RDF.first, None) in sh:
            for step in rdflib.collection.Collection(sh, path):
                self.add_path(step, classes)

    def classes_of(self, node):
        sh = self.shapes
        out = set()
        for n in [node] + list(sh.objects(node, SH.qualifiedValueShape)) \
                + list(sh.objects(node, SH.node)):
            out |= set(sh.objects(n, SH["class"]))
            for k in (SH["or"], SH["xone"]):
                for lst in sh.objects(n, k):
                    for alt in rdflib.collection.Collection(sh, lst):
                        out |= set(sh.objects(alt, SH["class"]))
        return out

    def walk(self, node, seen=None):
        seen = set() if seen is None else seen
        if node in seen:
            return self
        seen.add(node)
        sh = self.shapes
        for path in sh.objects(node, SH.path):
            self.add_path(path, self.classes_of(node))
        for k in (SH.property, SH.node, SH.qualifiedValueShape):
            for m in sh.objects(node, k):
                self.walk(m, seen)
        for k in (SH["and"], SH["or"], SH["xone"]):
            for lst in sh.objects(node, k):
                for m in rdflib.collection.Collection(sh, lst):
                    self.walk(m, seen)
        for c in sh.objects(node, SH["class"]):
            if c in PARTY_CLASSES:
                continue
            for target in self.by_target.get(c, ()):
                self.walk(target, seen)
        return self


def shape_iri(curie):
    prefix, local = curie.split(":", 1)
    return rdflib.URIRef(PREFIXES[prefix] + local)


def form_shapes():
    return [rdflib.URIRef(SHAPE_NS[f] + local) for local, f in SHAPE_TO_FILE.items()]


def ontology_universe():
    universe = {}
    for f in ONTOLOGY_FILES:
        g = rdflib.Graph()
        g.parse(f)
        for t in (OWL.ObjectProperty, OWL.DatatypeProperty,
                  OWL.AnnotationProperty, RDF.Property):
            for s in g.subjects(RDF.type, t):
                if isinstance(s, rdflib.URIRef) and s not in DOC_ANNOTATIONS:
                    universe.setdefault(s, f)
        for o in g.objects(None, P.usesCCOProperty):
            universe.setdefault(o, f + " (profiled)")
    return universe


def graph_entries(fm):
    """(entry, is_member) for every graph of a pod."""
    pod_block = fm.get("pod", {})
    member = pod_block.get("member") or []
    entries = [(e, True) for e in (member if isinstance(member, list) else [member])]
    for tool in pod_block.get("tool") or []:
        entries += [(e, False) for e in tool.get("graph") or []]
    return entries


def presented_identity(g):
    """Nodes typed as an organization or a service: in a member graph, the
    identity a joining service presents, written by that service."""
    return {s for s, t in g.subject_objects(RDF.type)
            if t == ORG or str(t).startswith(SERVICE_NS)}


def main():
    shapes = load_shapes()
    by_target = {}
    for s, c in shapes.subject_objects(SH.targetClass):
        by_target.setdefault(c, []).append(s)
    field_cache = {}

    def fields_for(shape):
        if shape not in field_cache:
            field_cache[shape] = Fields(shapes, by_target).walk(shape).paths
        return field_cache[shape]

    failures = 0

    # (a) ontology-wide
    covered = set()
    for s in form_shapes():
        covered |= set(fields_for(s))
    universe = ontology_universe()
    missing = sorted((f, p) for p, f in universe.items()
                     if p not in covered and not exempt(p))
    print(f"TTL-10a: {len(universe)} properties, {len(form_shapes())} form shapes")
    for f, p in missing:
        print(f"  FAIL  {p}  ({f}) is a field of no form")
        failures += 1

    # (b) per graph
    created_graphs = []
    checked = 0
    for path in sorted(glob.glob("example/pod-spaces/**/*.databook.md", recursive=True)):
        if "under-development" in path.split(os.sep):
            continue
        text = open(path, encoding="utf-8").read()
        fm = yaml.safe_load(text.split("---\n")[1])
        for entry, is_member in graph_entries(fm):
            shape = entry.get("shape")
            if not shape:
                continue
            gid = entry["id"]
            m = re.search(r"databook:graph: " + re.escape(gid) + r"#graph -->\n(.*?)```",
                          text, re.S)
            if not m:
                continue
            g = rdflib.Graph()
            g.parse(data=re.sub(r"<!--.*?-->", "", m.group(1)), format="turtle")
            allowed = {}
            for one in (shape if isinstance(shape, list) else [shape]):
                for p, cs in fields_for(shape_iri(one)).items():
                    allowed.setdefault(p, set()).update(cs)
            checked += 1
            name = f"{os.path.relpath(path, 'example/pod-spaces')} {gid.rsplit('/', 1)[-1]}"
            # A service member's graph is the identity it presents (its
            # organization's name, website and notes): the service writes
            # it, so no form of the user's needs fields for it.
            skip = presented_identity(g) if is_member else set()
            created_graphs.append((name, g, skip))
            used = {p for s_, p in g.subject_predicates() if s_ not in skip}
            # The link from the form's topic to the node a shape targets
            # (:Self designated-by the SSN an SSN form holds) is the form
            # itself, not a field of it.
            anchors = set()
            for one in (shape if isinstance(shape, list) else [shape]):
                for c in shapes.objects(shape_iri(one), SH.targetClass):
                    if c not in PARTY_CLASSES:
                        anchors |= set(g.subjects(RDF.type, c))
            used -= {p for s_, p, o in g if o in anchors and s_ not in anchors}
            # A person a field links to (a care summary's patient and
            # physician) is shown on the form as that person's card, with
            # the Contact Info fields; a copy of their name or a note about
            # them is a field of that card.
            card = fields_for(CONTACT_INFO)
            linked = {o for o in g.objects() if (o, RDF.type, P.Person) in g
                      and any(True for _ in g.subjects(None, o))}
            used -= {p for s_, p in g.subject_predicates()
                     if s_ in linked and p in card}
            for p in sorted(used - set(allowed)):
                if not exempt(p):
                    print(f"  FAIL  {name}: {g.qname(p)} is no field of {shape}")
                    failures += 1
            # A designator node may also be reached through another field
            # (a passport number the document is carrier of), or be the node
            # the form itself targets (an SSN), so any class this shape
            # names will do; a linked person's may be any of their card's.
            own = set().union(*allowed.values()) if allowed else set()
            for one in (shape if isinstance(shape, list) else [shape]):
                own |= set(shapes.objects(shape_iri(one), SH.targetClass))
            on_card = own | set().union(*card.values())
            for subj, o in sorted(g.subject_objects(DESIGNATED_BY)):
                types = set(g.objects(o, RDF.type))
                if types and not types & (on_card if subj in linked else own):
                    labels = ", ".join(g.qname(t) for t in sorted(types))
                    print(f"  FAIL  {name}: designated-by value of type {labels} "
                          f"is no field of {shape}")
                    failures += 1
    print(f"TTL-10b: {checked} graphs checked")

    # (c) and (d): every individual-valued field names its DASH editor, and
    # every pick-or-create field has a shape to create its value with.
    named = set()
    for s0 in form_shapes():
        stack, seen = [s0], set()
        while stack:
            n = stack.pop()
            if n in seen:
                continue
            seen.add(n)
            if isinstance(n, rdflib.URIRef):
                named.add(n)
            for k in (SH.property, SH.node, SH.qualifiedValueShape):
                stack += list(shapes.objects(n, k))
            for c in shapes.objects(n, SH["class"]):
                if c not in PARTY_CLASSES:
                    stack += by_target.get(c, [])
            for c in shapes.objects(n, SH["or"]):
                for alt in rdflib.collection.Collection(shapes, c):
                    for cc in shapes.objects(alt, SH["class"]):
                        if cc not in PARTY_CLASSES:
                            stack += by_target.get(cc, [])
    sub = {}
    for f in ONTOLOGY_FILES:
        og = rdflib.Graph()
        og.parse(f)
        for a, b in og.subject_objects(RDFS.subClassOf):
            sub.setdefault(b, set()).add(a)

    def creatable(c, seen=()):
        return c in by_target or any(creatable(d, seen + (c,))
                                     for d in sub.get(c, ()) if d not in seen)

    fields = 0
    for shp in sorted(named):
        topic = set(shapes.objects(shp, POD_TOPIC_PROPERTY))
        for ps in shapes.objects(shp, SH.property):
            path = shapes.value(ps, SH.path)
            if path is None or path in topic:
                continue
            if shapes.value(path, SH.inversePath) is not None:
                continue
            classes = set(shapes.objects(ps, SH["class"]))
            for lst in shapes.objects(ps, SH["or"]):
                for alt in rdflib.collection.Collection(shapes, lst):
                    classes |= set(shapes.objects(alt, SH["class"]))
            for q in shapes.objects(ps, SH.qualifiedValueShape):
                classes |= set(shapes.objects(q, SH["class"]))
            individual = (classes or (ps, SH.node, None) in shapes
                          or (ps, SH.nodeKind, SH.IRI) in shapes
                          or (ps, SH["in"], None) in shapes
                          and not any(isinstance(v, rdflib.Literal) for v in
                                      rdflib.collection.Collection(shapes, shapes.value(ps, SH["in"]))))
            if not individual:
                continue
            fields += 1
            label = f"{shapes.qname(shp)} {shapes.qname(path) if isinstance(path, rdflib.URIRef) else '(path)'}"
            editor = shapes.value(ps, DASH.editor)
            if editor is None:
                print(f"  FAIL  TTL-10c: {label} names no dash:editor")
                failures += 1
            elif editor == DASH.InstancesSelectEditor:
                for c in sorted(classes):
                    if not creatable(c):
                        print(f"  FAIL  TTL-10d: {label}: no shape targets {shapes.qname(c)}, "
                              f"so no value of it can be created")
                        failures += 1
    print(f"TTL-10c/d: {fields} individual-valued fields")

    # (e) every created individual's own triples are fields of the shape that
    # creates its class: a place's name and enclosing place are fields of the
    # place shape, a mention's of the mention shape, whatever field of the
    # form reached it.
    sup = {}
    for c, subs in sub.items():
        for d in subs:
            sup.setdefault(d, set()).add(c)

    def ancestors(c, seen=None):
        seen = set() if seen is None else seen
        for d in sup.get(c, ()):
            if d not in seen:
                seen.add(d)
                ancestors(d, seen)
        return seen

    direct_cache = {}

    def direct_fields(shape):
        """The predicates a node a shape targets may carry: each top-level
        constraint's path (its first step, for a sequence), through the
        shape's own sh:node/sh:and/sh:or/sh:xone, never into a field's value."""
        if shape in direct_cache:
            return direct_cache[shape]
        out, stack, seen = set(), [shape], set()
        while stack:
            n = stack.pop()
            if n in seen:
                continue
            seen.add(n)
            for ps in shapes.objects(n, SH.property):
                path = shapes.value(ps, SH.path)
                if (path, RDF.first, None) in shapes:
                    path = shapes.value(path, RDF.first)
                if isinstance(path, rdflib.URIRef):
                    out.add(path)
            stack += list(shapes.objects(n, SH.node))
            for k in (SH["and"], SH["or"], SH["xone"]):
                for lst in shapes.objects(n, k):
                    stack += list(rdflib.collection.Collection(shapes, lst))
        direct_cache[shape] = out
        return out

    nodes = 0
    for name, g, skip in created_graphs:
        for n in set(g.subjects(RDF.type, None)):
            if n in skip:
                continue
            classes = set(g.objects(n, RDF.type))
            classes |= set().union(*(ancestors(c) for c in classes)) if classes else set()
            # A party is checked as a member entry; a file's metadata is
            # written by the app when the file is kept, never through a field.
            if classes & PARTY_CLASSES or any(str(c).startswith(SOURCES_NS) for c in classes):
                continue
            # The shapes that create it: each shape targeting its class, and
            # the sh:node of each field that reaches it.
            creating = set().union(*(set(by_target.get(c, ())) for c in classes)) if classes else set()
            for p_in in set(g.predicates(None, n)):
                for ps in shapes.subjects(SH.path, p_in):
                    creating |= set(shapes.objects(ps, SH.node))
                    for q in shapes.objects(ps, SH.qualifiedValueShape):
                        creating |= set(shapes.objects(q, SH.node))
            if not creating:
                continue
            nodes += 1
            allowed = set().union(*(direct_fields(t) for t in creating))
            for p_ in sorted(set(g.predicates(n, None))):
                if p_ not in allowed and not exempt(p_):
                    print(f"  FAIL  TTL-10e: {name}: {g.qname(n) if isinstance(n, rdflib.URIRef) else 'a ' + g.qname(sorted(classes)[0])} "
                          f"carries {g.qname(p_)}, no field of the shape that creates it")
                    failures += 1
    print(f"TTL-10e: {nodes} created individuals checked")
    print("PASS" if not failures else f"{failures} failure(s)")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
