#!/usr/bin/env python3
"""
properties-used.py — list every property Elepod uses, with its source ontology,
its label, and how it gets into a pod, as a Markdown reference note.

A property counts as used when Elepod's own ontologies declare it (persona.ttl,
organization.ttl, service.ttl, pod.ttl, other/*.ttl, persona-ext/*.ttl,
pod-category-ext/*.ttl), or when it comes from an upper or standard ontology
and one of these names it:
  - a SHACL shape (as a form field, or as a constraint of a general shape),
  - persona.ttl's p:usesCCOProperty profile,
  - TTL-10's list of values the app writes for the user (helpers/form-coverage.py's EXEMPT),
  - a graph under example/pod-spaces/,
  - the SKOS category scheme (pod-categories.ttl, pod-category-templates.ttl, extensions).
The documentation annotation properties (p:usesCCOProperty and its siblings),
and the OWL, RDFS and SHACL schema vocabulary the files are written in, are
left out.

Labels are each property's rdfs:label in the file that declares it: Elepod's
own file, or, for BFO and CCO, the vendored module in project_files/ (matched
by local name, since the vendored CCO modules use a different namespace). A
property with no rdfs:label anywhere takes the inline comment on a shape's
sh:path, marked with a dagger.

Usage (from anywhere):
    python3 helpers/properties-used.py                      # Markdown to stdout
    python3 helpers/properties-used.py notes/<date>-properties-elepod-uses.md
"""
import collections
import datetime
import glob
import importlib.util
import os
import re
import sys

import rdflib
from rdflib.namespace import OWL, RDF, RDFS, SKOS, SH

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else None
os.chdir(REPO)
sys.path.insert(0, os.path.join(REPO, "helpers"))

_spec = importlib.util.spec_from_file_location("form_coverage", "helpers/form-coverage.py")
fc = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(fc)

PROPTYPES = (OWL.ObjectProperty, OWL.DatatypeProperty, OWL.AnnotationProperty, RDF.Property)

# Doc-mention prefixes (CLAUDE.md's README Coverage rules), then the
# upper-ontology prefixes this note defines for itself.
ALIAS = {
    "p": "http://mee.foundation/ontologies/persona#",
    "o": "http://mee.foundation/ontologies/organization#",
    "s": "http://mee.foundation/ontologies/service#",
    "pod": "http://mee.foundation/ontologies/pod#",
    "pets": "http://mee.foundation/ontologies/pets#",
    "v": "http://mee.foundation/ontologies/vehicles#",
    "idoc": "http://mee.foundation/ontologies/identity-documents#",
    "med": "http://mee.foundation/ontologies/medical#",
    "sa": "http://mee.foundation/ontologies/service-accounts#",
    "banking": "http://mee.foundation/ontologies/banking#",
    "residences": "http://mee.foundation/ontologies/residences#",
    "itineraries": "http://mee.foundation/ontologies/itineraries#",
    "education": "http://mee.foundation/ontologies/education#",
    "marriages": "http://mee.foundation/ontologies/marriages#",
    "mention": "http://mee.foundation/ontologies/mention#",
    "sources": "http://mee.foundation/ontologies/sources#",
    "dp": "http://mee.foundation/ontologies/directory-profile#",
    "bhscat": "http://mee.foundation/ontologies/pod-category-ext/boston-hub-society#",
    "obo": "http://purl.obolibrary.org/obo/",
    "cco": "https://w3id.org/cco-domains/cco/",
    "address": "https://w3id.org/cco-domains/domains/AddressOntology#",
    "rdf": str(RDF), "rdfs": str(RDFS), "skos": str(SKOS),
}
# Upper and standard sources, by namespace, in display order.
EXTERNAL = [
    ("http://purl.obolibrary.org/obo/BFO_", "BFO"),
    ("https://w3id.org/cco-domains/cco/", "CCO"),
    ("https://w3id.org/cco-domains/domains/AddressOntology#", "CCO Address Ontology"),
    (str(RDF), "RDF"),
    (str(RDFS), "RDF Schema"),
    (str(SKOS), "SKOS"),
]
VENDORED = {"BFO", "CCO", "CCO Address Ontology"}
OWN_NAMES = {"persona.ttl": "Persona", "organization.ttl": "Organization",
             "service.ttl": "Service", "pod.ttl": "Pod"}


def in_scope(f):
    return "under-development" not in f.split(os.sep)


def curie(p):
    s = str(p)
    for pre, ns in ALIAS.items():
        if s.startswith(ns):
            return f"{pre}:{s[len(ns):]}"
    return f"<{s}>"


def local_name(p):
    return re.split(r"[/#]", str(p))[-1]


def words(name):
    return re.sub(r"([A-Z])", r" \1", name).strip().lower()


def own_properties():
    files = (["persona.ttl", "organization.ttl", "service.ttl", "pod.ttl"]
             + sorted(glob.glob("other/*.ttl")) + sorted(glob.glob("persona-ext/*.ttl"))
             + sorted(glob.glob("pod-category-ext/*.ttl")))
    own = {}
    for f in filter(in_scope, files):
        g = rdflib.Graph().parse(f)
        for t in PROPTYPES:
            for s in g.subjects(RDF.type, t):
                if isinstance(s, rdflib.URIRef) and s not in fc.DOC_ANNOTATIONS:
                    lab = g.value(s, RDFS.label) or g.value(s, SKOS.prefLabel)
                    own.setdefault(s, (f, str(lab) if lab else None))
    return own


def usage():
    """prop -> set of reasons Elepod uses it; and the set of form fields."""
    why = collections.defaultdict(set)
    shapes = fc.load_shapes()
    by_target = {}
    for s, c in shapes.subject_objects(SH.targetClass):
        by_target.setdefault(c, []).append(s)
    form_fields = set()
    for s in fc.form_shapes():
        form_fields |= set(fc.Fields(shapes, by_target).walk(s).paths)
    every_path = fc.Fields(shapes, by_target)
    for p in shapes.objects(None, SH.path):
        every_path.add_path(p, set())
    for p in form_fields:
        why[p].add("form field")
    for p in set(every_path.paths) - form_fields:
        why[p].add("shape constraint")
    for p in rdflib.Graph().parse("persona.ttl").objects(None, fc.P.usesCCOProperty):
        why[p].add("profiled")
    for p in fc.EXEMPT:
        why[p].add("written by app")
    for f in filter(in_scope, glob.glob("example/pod-spaces/**/*.databook.md", recursive=True)):
        text = open(f, encoding="utf-8").read()
        for m in re.finditer(r"databook:graph: (\S+)#graph -->\n(.*?)```", text, re.S):
            g = rdflib.Graph()
            g.parse(data=re.sub(r"<!--.*?-->", "", m.group(2)), format="turtle")
            for p in set(g.predicates()):
                why[p].add("example graph")
    for f in ["pod-categories.ttl", "pod-category-templates.ttl"] + glob.glob("pod-category-ext/*.ttl"):
        for p in set(rdflib.Graph().parse(f).predicates()):
            if str(p).startswith(str(SKOS)):
                why[p].add("category scheme")
    return why, form_fields


def vendored_declarations():
    """local name -> (file, IRI, label) for every property in project_files/."""
    out = {}
    for f in sorted(glob.glob("project_files/*.ttl")):
        g = rdflib.Graph()
        try:
            g.parse(f)
        except Exception:
            continue
        for t in PROPTYPES:
            for s in g.subjects(RDF.type, t):
                lab = g.value(s, RDFS.label)
                out[local_name(s)] = (f, str(s), str(lab) if lab else None)
    return out


def shape_comment_labels():
    """sh:path value as written -> the inline comment after it."""
    out = {}
    for f in glob.glob("**/shacl/*.ttl", recursive=True):
        for line in open(f, encoding="utf-8"):
            m = re.search(r"sh:path\s+(\S+)\s*;\s*#\s*(.+)$", line)
            if m:
                out.setdefault(m.group(1), m.group(2).split(" → ")[0].strip())
    return out


def build():
    own = own_properties()
    why, form_fields = usage()
    vend = vendored_declarations()
    comments = shape_comment_labels()

    own_rows = collections.defaultdict(list)
    for p, (f, lab) in own.items():
        used = []
        if p in form_fields:
            used.append("form field")
        if str(p) == ALIAS["v"] + "modelMake":
            used.append("reference data")
        elif fc.exempt(p):
            used.append("written by app")
        if f == "pod.ttl":
            used.append("pod structure")
        if not used:
            used = sorted(why.get(p, {"declared only"}))
        own_rows[f].append((curie(p), lab or "—", "; ".join(used)))

    ext_rows = collections.defaultdict(list)   # source heading -> rows
    ext_notes = {}                              # source heading -> note
    undeclared_elepod = []
    unlabeled = []
    unprofiled_fields = []
    for p, ws in why.items():
        if p in own:
            continue
        s = str(p)
        if s.startswith("http://mee.foundation/"):
            undeclared_elepod.append(curie(p))
            continue
        src = next((name for ns, name in EXTERNAL if s.startswith(ns)), "Other")
        lab, dagger = None, False
        if src in VENDORED:
            hit = vend.get(local_name(p))
            if hit:
                vf, viri, lab = hit
                src = f"{src} (`{vf}`)"
                if viri != s:
                    ext_notes[src] = (
                        f"The vendored file declares these under `{viri.rsplit(local_name(p), 1)[0]}`, "
                        f"not the `{s.rsplit(local_name(p), 1)[0]}` namespace Elepod writes, so the IRIs "
                        "Elepod uses do not resolve to these declarations.")
            else:
                ext_notes[src] = "No file in the repo declares these: `project_files/` holds no module that defines them."
        if p == RDF.type:
            lab = "type"
        elif lab is None and (s.startswith(str(RDFS)) or s.startswith(str(SKOS))):
            lab = {"prefLabel": "preferred label"}.get(local_name(p), words(local_name(p)))
        if lab is None:
            lab = comments.get(curie(p)) or comments.get(f"<{s}>")
            dagger = lab is not None
            unlabeled.append(curie(p))
        if src.split(" (")[0] in VENDORED and "form field" in ws and "profiled" not in ws:
            unprofiled_fields.append(curie(p))
        ext_rows[src].append((curie(p), (lab or "—") + (" †" if dagger else ""),
                              "; ".join(sorted(ws))))
    return own_rows, ext_rows, ext_notes, undeclared_elepod, unlabeled, unprofiled_fields


def render(own_rows, ext_rows, ext_notes, undeclared_elepod, unlabeled, unprofiled_fields):
    total = sum(map(len, own_rows.values())) + sum(map(len, ext_rows.values()))
    today = datetime.date.today().isoformat()
    L = [
        "# Properties Elepod Uses", "",
        f"*Elepod ontologies — reference list, {today}, generated by `helpers/properties-used.py`*", "",
        "## What this lists", "",
        "Every property Elepod can write into a pod or reads to run tag search: each property declared in "
        "Elepod's own ontologies, and each property from an upper or standard ontology that a SHACL shape "
        "names, that `persona.ttl` profiles with `p:usesCCOProperty`, that the app writes for the user "
        "(TTL-10's exemptions), that an example graph uses, or that the category scheme is built from. The "
        "documentation annotation properties (`p:usesCCOProperty` and its siblings) and the OWL, RDFS and "
        f"SHACL schema vocabulary the ontology files themselves are written in are left out. {total} "
        "properties in all.", "",
        "**Used as** says how a property gets into a pod:", "",
        "- **form field** — a field of at least one registered form shape, so the user or the Assistant can enter it.",
        "- **written by app** — written for the user, never typed (TTL-10's exemptions: file metadata, a "
        "joining service's identity, the topic links, value slots).",
        "- **shape constraint** — named by a shape but not as a form field: a general shape checks it.",
        "- **pod structure** — `pod.ttl`'s pod, tool, graph, space and tag vocabulary, written by the app as "
        "the user creates, shares and tags pods.",
        "- **category scheme** — the SKOS links tag search runs on.",
        "- **reference data** — supplied by a vendored subset, not entered.",
        "- **profiled** — listed with `p:usesCCOProperty` in `persona.ttl`.",
        "- **example graph** — used by at least one graph under `example/pod-spaces/`.", "",
        "Labels are each property's `rdfs:label` in the file that declares it. A label marked † has no "
        "`rdfs:label` anywhere in the repo, and is taken from the inline comment on a shape's `sh:path`.", "",
        "## Elepod's own ontologies", "",
    ]
    for f in sorted(own_rows, key=lambda f: (f not in OWN_NAMES, list(OWN_NAMES).index(f)
                                             if f in OWN_NAMES else 0, f)):
        name = OWN_NAMES.get(f) or os.path.basename(f)[:-4].replace("-", " ").title()
        L += [f"### {name} — `{f}`", "", "| Property | Label | Used as |", "|---|---|---|"]
        L += [f"| `{p}` | {lab} | {u} |" for p, lab, u in sorted(own_rows[f])]
        L.append("")
    L += ["## Upper and standard ontologies", "",
          "Prefixes: `obo:` = `http://purl.obolibrary.org/obo/`, `cco:` = "
          "`https://w3id.org/cco-domains/cco/`, `address:` = "
          "`https://w3id.org/cco-domains/domains/AddressOntology#`.", ""]
    order = [name for _, name in EXTERNAL]
    for src in sorted(ext_rows, key=lambda k: (order.index(k.split(" (")[0])
                                               if k.split(" (")[0] in order else 99, "(" not in k, k)):
        L += [f"### {src}", ""]
        if src in ext_notes:
            L += [ext_notes[src], ""]
        L += ["| Property | Label | Used as |", "|---|---|---|"]
        L += [f"| `{p}` | {lab} | {u} |" for p, lab, u in sorted(ext_rows[src])]
        L.append("")
    gaps = []
    if unprofiled_fields:
        gaps.append(f"- **Unprofiled upper properties.** {len(unprofiled_fields)} form fields from BFO and CCO "
                    "are missing from `persona.ttl`'s `p:usesCCOProperty` profile, so TTL-10a never sees them: "
                    + ", ".join(f"`{c}`" for c in sorted(unprofiled_fields)) + ".")
    if unlabeled:
        gaps.append(f"- **Unlabeled properties.** {len(unlabeled)} have no `rdfs:label` anywhere in the repo: "
                    + ", ".join(f"`{c}`" for c in sorted(unlabeled)) + ".")
    if any("purl.org/cco" in n for n in ext_notes.values()):
        gaps.append("- **Namespace mismatch.** The vendored CCO modules use `https://purl.org/cco/`; Elepod "
                    "writes `https://w3id.org/cco-domains/cco/`.")
    if undeclared_elepod:
        gaps.append("- **Undeclared Elepod properties.** Used but declared in no Elepod ontology: "
                    + ", ".join(f"`{c}`" for c in sorted(undeclared_elepod)) + ".")
    if gaps:
        L += ["## Gaps this list shows", ""] + gaps + [""]
    return "\n".join(L)


def main():
    md = render(*build())
    if OUT:
        with open(OUT, "w", encoding="utf-8") as fh:
            fh.write(md)
    else:
        sys.stdout.write(md)


if __name__ == "__main__":
    main()
