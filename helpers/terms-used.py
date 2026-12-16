#!/usr/bin/env python3
"""
terms-used.py — list every property and every class Elepod uses, with its
source ontology, its label, and how it gets into a pod, as a Markdown
reference note.

A term counts as used when Elepod's own ontologies declare it (persona.ttl,
organization.ttl, service.ttl, pod.ttl, other/*.ttl, persona-ext/*.ttl,
pod-category-ext/*.ttl), or when it comes from an upper or standard ontology
and one of these names it:
  - a SHACL shape: a property as a form field or as a constraint of a general
    shape; a class as a form's target, as the class a field's value must have,
    or as a general shape's target or value class,
  - persona.ttl's usage profile (p:usesCCOProperty for properties;
    p:usesRequiredClass, p:usesOptionalClass, p:usesCCOClass, p:usesChEBIClass
    and p:usesDrOnClass for classes),
  - TTL-10's list of property values the app writes for the user
    (helpers/form-coverage.py's EXEMPT),
  - a graph under example/pod-spaces/ (a predicate, or an rdf:type value),
  - the SKOS category scheme (pod-categories.ttl, pod-category-templates.ttl,
    extensions).
The documentation annotation properties (p:usesCCOProperty and its siblings),
the OWL, RDFS and SHACL schema vocabulary the files are written in, and the
DASH form annotations on the shapes (dash:editor and its editors, which say
how a form field's value comes to exist, never anything written into a pod),
are left out.

Labels are each term's rdfs:label in the file that declares it: Elepod's own
file, or, for upper ontologies, the vendored module in project_files/ (matched
by local name for CCO, since the vendored CCO modules use a different
namespace). A term no vendored file declares takes the label persona.ttl gives
it, marked with a double dagger; one with no rdfs:label anywhere takes the
inline comment beside it in a shape or in persona.ttl's profile, marked with a
dagger.

Usage (from anywhere):
    python3 helpers/terms-used.py                      # Markdown to stdout
    python3 helpers/terms-used.py notes/<date>-terms-elepod-uses.md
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

P = fc.P
PROPTYPES = (OWL.ObjectProperty, OWL.DatatypeProperty, OWL.AnnotationProperty, RDF.Property)
CLASSTYPES = (OWL.Class, RDFS.Class)
CLASS_PROFILE = {
    P.usesRequiredClass: "profiled required",
    P.usesOptionalClass: "profiled optional",
    P.usesCCOClass: "profiled CCO",
    P.usesChEBIClass: "profiled ChEBI",
    P.usesDrOnClass: "profiled DrOn",
}
# Schema vocabulary the files are written in: never a term Elepod uses.
SCHEMA_NS = (str(OWL), str(SH), "http://www.w3.org/2000/01/rdf-schema#Class",
             "http://www.w3.org/2000/01/rdf-schema#Datatype")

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
    "emergency": "http://mee.foundation/ontologies/emergency#",
    "mention": "http://mee.foundation/ontologies/mention#",
    "sources": "http://mee.foundation/ontologies/sources#",
    "dp": "http://mee.foundation/ontologies/directory-profile#",
    "acq": "http://mee.foundation/ontologies/acquaintance#",
    "bhscat": "http://mee.foundation/ontologies/pod-category-ext/boston-hub-society#",
    "obo": "http://purl.obolibrary.org/obo/",
    "cco": "https://w3id.org/cco-domains/cco/",
    "address": "https://w3id.org/cco-domains/domains/AddressOntology#",
    "prov": "http://www.w3.org/ns/prov#",
    "geo": "http://www.opengis.net/ont/geosparql#",
    "wd": "http://www.wikidata.org/entity/",
    "schema": "https://schema.org/",
    "rdf": str(RDF), "rdfs": str(RDFS), "skos": str(SKOS),
}
# Upper and standard sources, by namespace, in display order.
EXTERNAL = [
    ("http://purl.obolibrary.org/obo/BFO_", "BFO"),
    ("https://w3id.org/cco-domains/cco/", "CCO"),
    ("https://w3id.org/cco-domains/domains/AddressOntology#", "CCO Address Ontology"),
    ("http://purl.obolibrary.org/obo/CHEBI_", "ChEBI"),
    ("http://purl.obolibrary.org/obo/DRON_", "DrOn"),
    ("http://purl.obolibrary.org/obo/NCBITaxon_", "NCBITaxon"),
    ("http://purl.obolibrary.org/obo/VBO_", "VBO"),
    ("http://purl.obolibrary.org/obo/", "OBO"),
    ("http://www.w3.org/ns/prov#", "PROV"),
    ("http://www.opengis.net/ont/geosparql#", "GeoSPARQL"),
    ("http://www.wikidata.org/entity/", "Wikidata"),
    ("https://schema.org/", "Schema.org"),
    (str(RDF), "RDF"),
    (str(RDFS), "RDF Schema"),
    (str(SKOS), "SKOS"),
]
UPPER = {"BFO", "CCO", "CCO Address Ontology", "ChEBI", "DrOn", "NCBITaxon", "VBO", "OBO", "PROV"}
OWN_NAMES = {"persona.ttl": "Persona", "organization.ttl": "Organization",
             "service.ttl": "Service", "pod.ttl": "Pod"}
OWN_FILES = None  # filled in main


def in_scope(f):
    return "under-development" not in f.split(os.sep)


def curie(t):
    s = str(t)
    for pre, ns in ALIAS.items():
        if s.startswith(ns):
            return f"{pre}:{s[len(ns):]}"
    return f"<{s}>"


def local_name(t):
    return re.split(r"[/#]", str(t))[-1]


def words(name):
    return re.sub(r"([A-Z])", r" \1", name).strip().lower()


def is_schema(t):
    return any(str(t).startswith(ns) for ns in SCHEMA_NS)


def load(f):
    g = rdflib.Graph()
    g.parse(f)
    return g


# ---------------------------------------------------------------- sources

def own_files():
    files = (["persona.ttl", "organization.ttl", "service.ttl", "pod.ttl"]
             + sorted(glob.glob("other/*.ttl")) + sorted(glob.glob("persona-ext/*.ttl"))
             + sorted(glob.glob("pod-category-ext/*.ttl")))
    return [f for f in files if in_scope(f)]


def own_terms(graphs, types, skip=()):
    own = {}
    for f, g in graphs.items():
        for t in types:
            for s in g.subjects(RDF.type, t):
                if isinstance(s, rdflib.URIRef) and s not in skip:
                    lab = g.value(s, RDFS.label) or g.value(s, SKOS.prefLabel)
                    own.setdefault(s, (f, str(lab) if lab else None))
    return own


def example_graphs():
    for f in filter(in_scope, glob.glob("example/pod-spaces/**/*.databook.md", recursive=True)):
        text = open(f, encoding="utf-8").read()
        for m in re.finditer(r"databook:graph: (\S+)#graph -->\n(.*?)```", text, re.S):
            g = rdflib.Graph()
            g.parse(data=re.sub(r"<!--.*?-->", "", m.group(2)), format="turtle")
            yield g


def category_graphs():
    for f in ["pod-categories.ttl", "pod-category-templates.ttl"] + glob.glob("pod-category-ext/*.ttl"):
        yield load(f)


def vendored_declarations(types):
    """(exact IRI -> hit, local name -> hit), hit = (file, IRI, label);
    a declaration carrying a label wins over a bare stub."""
    exact, by_local = {}, {}
    for f in sorted(glob.glob("project_files/*.ttl")):
        try:
            g = load(f)
        except Exception:
            continue
        for t in types:
            for s in g.subjects(RDF.type, t):
                if not isinstance(s, rdflib.URIRef):
                    continue
                lab = g.value(s, RDFS.label)
                hit = (f, str(s), str(lab) if lab else None)
                for d, k in ((exact, str(s)), (by_local, local_name(s))):
                    if k not in d or (d[k][2] is None and hit[2]):
                        d[k] = hit
    return exact, by_local


def comment_labels():
    """A term as written -> the inline comment beside it, from the shapes and
    Elepod's own ontology files (persona.ttl's profile lists among them)."""
    out = {}
    pat = re.compile(r"(<[^>]+>|[\w-]+:\w+)\s*\]?\s*[;,.]\s*#\s*(.+)$")
    files = sorted(glob.glob("**/shacl/*.ttl", recursive=True)) + own_files()
    for f in files:
        for line in open(f, encoding="utf-8"):
            m = pat.search(line)
            if m:
                out.setdefault(m.group(1), m.group(2))
    return {k: re.split(r" → | \(|;", v)[0].strip() for k, v in out.items()}


# ---------------------------------------------------------------- usage

def shape_index():
    shapes = fc.load_shapes()
    by_target = {}
    for s, c in shapes.subject_objects(SH.targetClass):
        by_target.setdefault(c, []).append(s)
    return shapes, by_target


def property_usage(shapes, by_target, persona):
    why = collections.defaultdict(set)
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
    for p in persona.objects(None, P.usesCCOProperty):
        why[p].add("profiled")
    for p in fc.EXEMPT:
        why[p].add("written by app")
    for g in example_graphs():
        for p in set(g.predicates()):
            why[p].add("example graph")
    for g in category_graphs():
        for p in set(g.predicates()):
            if str(p).startswith(str(SKOS)):
                why[p].add("category scheme")
    return why, form_fields


def class_usage(shapes, by_target, persona):
    why = collections.defaultdict(set)
    for s in fc.form_shapes():
        for c in shapes.objects(s, SH.targetClass):
            why[c].add("form target")
        for classes in fc.Fields(shapes, by_target).walk(s).paths.values():
            for c in classes:
                why[c].add("field value")
    for c in set(shapes.objects(None, SH.targetClass)) | set(shapes.objects(None, SH["class"])):
        if not why.get(c):
            why[c].add("shape constraint")
    for k, reason in CLASS_PROFILE.items():
        for c in persona.objects(None, k):
            why[c].add(reason)
    for g in example_graphs():
        for c in set(g.objects(None, RDF.type)):
            why[c].add("example graph")
    for g in category_graphs():
        for c in set(g.objects(None, RDF.type)):
            if str(c).startswith(str(SKOS)):
                why[c].add("category scheme")
    return {c: w for c, w in why.items() if isinstance(c, rdflib.URIRef) and not is_schema(c)}


# ---------------------------------------------------------------- rows

def own_property_rows(own, why, form_fields):
    rows = collections.defaultdict(list)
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
        rows[f].append((curie(p), lab or "—", "; ".join(used)))
    return rows


def own_class_rows(own, why):
    rows = collections.defaultdict(list)
    for c, (f, lab) in own.items():
        used = sorted(w for w in why.get(c, ()) if not w.startswith("profiled"))
        if f == "pod.ttl":
            used = ["pod structure"]
        rows[f].append((curie(c), lab or "—", "; ".join(used) or "declared only"))
    return rows


def external_rows(why, own, vend, own_labels, comments, profiled_marker, gap_reasons):
    """Rows for terms Elepod uses but does not declare; and the gaps found."""
    exact, by_local = vend
    rows = collections.defaultdict(list)
    notes = {}
    gaps = {"undeclared": [], "unlabeled": [], "unprofiled": []}
    for t, ws in why.items():
        if t in own:
            continue
        s = str(t)
        if s.startswith("http://mee.foundation/"):
            gaps["undeclared"].append(curie(t))
            continue
        family = next((name for ns, name in EXTERNAL if s.startswith(ns)), "Other")
        src, lab, dagger = family, None, False
        hit = None
        if family in UPPER:
            hit = exact.get(s) or (by_local.get(local_name(t)) if family.startswith("CCO") else None)
        if hit:
            vf, viri, lab = hit
            src = f"{family} (`{vf}`)"
            if viri != s:
                notes[src] = (
                    f"The vendored file declares these under `{viri.rsplit(local_name(t), 1)[0]}`, "
                    f"not the `{s.rsplit(local_name(t), 1)[0]}` namespace Elepod writes, so the IRIs "
                    "Elepod uses do not resolve to these declarations.")
        elif family in UPPER:
            notes[src] = "No file in the repo declares these: `project_files/` holds no module that defines them."
        if t == RDF.type:
            lab = "type"
        elif lab is None and (s.startswith(str(RDFS)) or s.startswith(str(SKOS))):
            lab = {"prefLabel": "preferred label"}.get(local_name(t), words(local_name(t)))
        if lab is None and t in own_labels:
            lab = f"{own_labels[t]} ‡"
        if lab is None:
            lab = comments.get(curie(t)) or comments.get(f"<{s}>")
            dagger = lab is not None
            gaps["unlabeled"].append(curie(t))
        if family in UPPER and ws & gap_reasons and not any(w.startswith(profiled_marker) for w in ws):
            gaps["unprofiled"].append(curie(t))
        rows[src].append((curie(t), (lab or "—") + (" †" if dagger else ""), "; ".join(sorted(ws))))
    return rows, notes, gaps


# ---------------------------------------------------------------- render

def table(L, heading, note, rows, noun):
    L += [heading, ""]
    if note:
        L += [note, ""]
    L += [f"| {noun} | Label | Used as |", "|---|---|---|"]
    L += [f"| `{t}` | {lab} | {u} |" for t, lab, u in sorted(rows)]
    L.append("")


def own_sections(L, rows, noun, level):
    for f in sorted(rows, key=lambda f: (f not in OWN_NAMES,
                                         list(OWN_NAMES).index(f) if f in OWN_NAMES else 0, f)):
        name = OWN_NAMES.get(f) or os.path.basename(f)[:-4].replace("-", " ").title()
        table(L, f"{level} {name} — `{f}`", None, rows[f], noun)


def external_sections(L, rows, notes, noun, level):
    order = [name for _, name in EXTERNAL] + ["Other"]
    for src in sorted(rows, key=lambda k: (order.index(k.split(" (")[0]), "(" not in k, k)):
        table(L, f"{level} {src}", notes.get(src), rows[src], noun)


def terms(cs):
    return ", ".join(f"`{c}`" for c in sorted(cs))


def render(prop, cls):
    p_own, p_ext, p_notes, p_gaps = prop
    c_own, c_ext, c_notes, c_gaps = cls
    n_props = sum(map(len, p_own.values())) + sum(map(len, p_ext.values()))
    n_classes = sum(map(len, c_own.values())) + sum(map(len, c_ext.values()))
    today = datetime.date.today().isoformat()
    L = [
        "# Terms Elepod Uses", "",
        f"*Elepod ontologies — reference list, {today}, generated by `helpers/terms-used.py`*", "",
        "## What this lists", "",
        "Every property and every class Elepod can write into a pod or reads to run tag search: each term "
        "declared in Elepod's own ontologies, and each term from an upper or standard ontology that a SHACL "
        "shape names, that `persona.ttl`'s usage profile lists, that the app writes for the user (TTL-10's "
        "exemptions), that an example graph uses, or that the category scheme is built from. The "
        "documentation annotation properties (`p:usesCCOProperty` and its siblings) and the OWL, RDFS and "
        "SHACL schema vocabulary the ontology files themselves are written in are left out, and so are the "
        "[DASH](https://datashapes.org/forms.html) form annotations on the shapes (`dash:editor` and its "
        "editors), which say how a form field's value comes to exist and are never written into a pod. "
        f"{n_props} "
        f"properties and {n_classes} classes in all.", "",
        "**Used as** says how a term gets into a pod. For a property:", "",
        "- **form field** — a field of at least one registered form shape, so the user or the Assistant can enter it.",
        "- **written by app** — written for the user, never typed (TTL-10's exemptions: file metadata, a "
        "joining service's identity, the topic links, value slots). `rdfs:label` is one, and holds no content: "
        "it may only repeat a name its subject is already *designated by*, and `read_pod` leaves it out "
        "(TTL-12). `rdfs:comment` appears nowhere in a pod.",
        "- **shape constraint** — named by a shape but not as a form field: a general shape checks it.",
        "- **pod structure** — `pod.ttl`'s pod, tool, graph, space and tag vocabulary, written by the app as "
        "the user creates, shares and tags pods.",
        "- **category scheme** — the SKOS links tag search runs on.",
        "- **reference data** — supplied by a vendored subset, not entered.",
        "- **profiled** — listed with `p:usesCCOProperty` in `persona.ttl`.",
        "- **example graph** — used by at least one graph under `example/pod-spaces/`.", "",
        "For a class:", "",
        "- **form target** — the `sh:targetClass` of a registered form shape: the record a form holds.",
        "- **field value** — the class a form field's value must have (`sh:class`).",
        "- **shape constraint** — the target or value class of a shape that is not a form.",
        "- **pod structure** — `pod.ttl`'s pod, tool, graph, connector and space classes.",
        "- **category scheme** — the SKOS classes the category scheme is built from.",
        "- **profiled required / optional / CCO / ChEBI / DrOn** — listed in `persona.ttl` with "
        "`p:usesRequiredClass`, `p:usesOptionalClass`, `p:usesCCOClass`, `p:usesChEBIClass` or "
        "`p:usesDrOnClass`.",
        "- **example graph** — the `rdf:type` of something in at least one graph under `example/pod-spaces/`.", "",
        "Labels are each term's `rdfs:label` in the file that declares it. A label marked ‡ is one "
        "`persona.ttl` gives a CCO term no vendored ontology declares. A label marked † has no `rdfs:label` "
        "anywhere in the repo, and is taken from the inline comment beside the term in a shape or in "
        "`persona.ttl`'s profile.", "",
        "Prefixes: `obo:` = `http://purl.obolibrary.org/obo/`, `cco:` = "
        "`https://w3id.org/cco-domains/cco/`, `address:` = "
        "`https://w3id.org/cco-domains/domains/AddressOntology#`, `wd:` = `http://www.wikidata.org/entity/`.", "",
        "## Properties", "",
        "### Elepod's own ontologies", "",
    ]
    own_sections(L, p_own, "Property", "####")
    L += ["### Upper and standard ontologies", ""]
    external_sections(L, p_ext, p_notes, "Property", "####")
    L += ["## Classes", "", "### Elepod's own ontologies", ""]
    own_sections(L, c_own, "Class", "####")
    L += ["### Upper and standard ontologies", ""]
    external_sections(L, c_ext, c_notes, "Class", "####")

    gaps = []
    if p_gaps["unprofiled"]:
        gaps.append(f"- **Unprofiled upper properties.** {len(p_gaps['unprofiled'])} form fields from upper "
                    "ontologies are missing from `persona.ttl`'s `p:usesCCOProperty` profile, so TTL-10a never "
                    "sees them: " + terms(p_gaps["unprofiled"]) + ".")
    if c_gaps["unprofiled"]:
        gaps.append(f"- **Unprofiled upper classes.** {len(c_gaps['unprofiled'])} classes from upper "
                    "ontologies that a form or an example graph uses are in none of `persona.ttl`'s class "
                    "profile lists: " + terms(c_gaps["unprofiled"]) + ".")
    for kind, g in (("properties", p_gaps), ("classes", c_gaps)):
        if g["unlabeled"]:
            gaps.append(f"- **Unlabeled {kind}.** {len(g['unlabeled'])} have no `rdfs:label` anywhere in the "
                        "repo: " + terms(g["unlabeled"]) + ".")
        if g["undeclared"]:
            gaps.append(f"- **Undeclared Elepod {kind}.** Used but declared in no Elepod ontology: "
                        + terms(g["undeclared"]) + ".")
    if any("purl.org/cco" in n for n in list(p_notes.values()) + list(c_notes.values())):
        gaps.append("- **Namespace mismatch.** The vendored CCO modules use `https://purl.org/cco/`; Elepod "
                    "writes `https://w3id.org/cco-domains/cco/`.")
    if gaps:
        L += ["## Gaps this list shows", ""] + gaps + [""]
    return "\n".join(L)


def main():
    graphs = {f: load(f) for f in own_files()}
    persona = graphs["persona.ttl"]
    shapes, by_target = shape_index()
    comments = comment_labels()
    # Labels Elepod's own files give to terms they do not declare
    # (persona.ttl labels the CCO properties no vendored ontology declares).
    own_labels = {}
    for g in graphs.values():
        for s, lab in g.subject_objects(RDFS.label):
            own_labels.setdefault(s, str(lab))

    p_own = own_terms(graphs, PROPTYPES, fc.DOC_ANNOTATIONS)
    p_why, form_fields = property_usage(shapes, by_target, persona)
    p_ext = external_rows(p_why, p_own, vendored_declarations(PROPTYPES), own_labels, comments,
                          "profiled", {"form field"})
    prop = (own_property_rows(p_own, p_why, form_fields),) + p_ext

    c_own = own_terms(graphs, CLASSTYPES)
    c_why = class_usage(shapes, by_target, persona)
    c_ext = external_rows(c_why, c_own, vendored_declarations(CLASSTYPES), own_labels, comments,
                          "profiled", {"form target", "field value", "example graph"})
    cls = (own_class_rows(c_own, c_why),) + c_ext

    md = render(prop, cls)
    if OUT:
        with open(OUT, "w", encoding="utf-8") as fh:
            fh.write(md)
    else:
        sys.stdout.write(md)


if __name__ == "__main__":
    main()
