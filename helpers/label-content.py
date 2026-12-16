#!/usr/bin/env python3
"""
label-content.py — integrity.md's TTL-12: rdfs:label and rdfs:comment carry no
content.

Nothing a user writes is held by rdfs:label or rdfs:comment. A form never
offers either as a field, and read_pod and search_pods leave both out of what
they send to the Assistant's language model (assistant.md's Each Turn's
Context), so anything held only there could be neither seen nor found. Every
name lives in a designator the thing is designated by (cco:ont00001879): an
OrganizationName for an organization, a CCO Designative Name for a medication,
a place or an itinerary.

  12a  No shape in the recursive **/shacl/*.ttl glob names rdfs:label or
       rdfs:comment as an sh:path, at any depth.
  12b  No graph under example/pod-spaces/ carries an rdfs:comment: the app
       never writes one, and a description the user wrote is a note its subject
       is described by (cco:ont00001917). Explanations for readers of the
       scaffolding are Turtle # comments, which are not triples.
  12c  In every such graph, an individual of one of the kinds whose name has
       no other home (o:Organization, itineraries:Itinerary, med:Medication,
       and the places: CCO Container, BFO Site, CCO Residential Facility, with
       their subclasses) that carries rdfs:label also carries, in the same
       graph, a name of the designator class its kind uses. A label may repeat
       a name for ontology tools and diagrams; it may never be the name's only
       holder.
  12d  No service (s:Service or a subclass) carries rdfs:label: a service has
       no name of its own, and is shown by its s:providedBy organization's
       name, or else by its s:siteDomain.

Usage (from the repo root):
    python3 helpers/label-content.py
Exit: 0 when both hold, 1 otherwise.
"""
import glob
import os
import sys

import rdflib
import yaml
from rdflib.namespace import RDF, RDFS, SH

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(REPO)
sys.path.insert(0, os.path.join(REPO, "helpers"))

from databook_graphs import (  # noqa: E402
    as_list, extract_graph_block, split_frontmatter,
)

CCO = "https://w3id.org/cco-domains/cco/"
DESIGNATED_BY = rdflib.URIRef(CCO + "ont00001879")
ORG_NAME = rdflib.URIRef(CCO + "ent00000047")
DESIGNATIVE_NAME = rdflib.URIRef(CCO + "ont00000003")

SERVICE = rdflib.URIRef("http://mee.foundation/ontologies/service#Service")

# kind → the designator class its name must use
KINDS = {
    rdflib.URIRef("http://mee.foundation/ontologies/organization#Organization"): ORG_NAME,
    rdflib.URIRef("http://mee.foundation/ontologies/itineraries#Itinerary"): DESIGNATIVE_NAME,
    rdflib.URIRef("http://mee.foundation/ontologies/medical#Medication"): DESIGNATIVE_NAME,
    rdflib.URIRef(CCO + "ont00000020"): DESIGNATIVE_NAME,                       # Container
    rdflib.URIRef("http://purl.obolibrary.org/obo/BFO_0000029"): DESIGNATIVE_NAME,  # Site
    rdflib.URIRef(CCO + "ont00000410"): DESIGNATIVE_NAME,                       # Residential Facility
}


def skip(path):
    return "under-development" in path.split(os.sep)


def check_shapes():
    failures = []
    for f in sorted(glob.glob("**/shacl/*.ttl", recursive=True)):
        if skip(f) or f.startswith("project_files"):
            continue
        g = rdflib.Graph().parse(f, format="turtle")
        for node, path in g.subject_objects(SH.path):
            if path in (RDFS.label, RDFS.comment):
                failures.append(f"12a {f}: a shape names {g.qname(path)} as a field path")
    return failures


def ontology():
    g = rdflib.Graph()
    for f in ["persona.ttl", "organization.ttl", "service.ttl", "other/itineraries.ttl", "other/medical.ttl"]:
        g.parse(f, format="turtle")
    return g


def kind_of(types, onto):
    """The designator class the individual's name must use, or None."""
    for t in types:
        for sup in onto.transitive_objects(t, RDFS.subClassOf):
            if sup in KINDS:
                return KINDS[sup]
    return None


def graph_ids(pod_block):
    for entry in as_list(pod_block.get("member")):
        if isinstance(entry, dict) and "id" in entry:
            yield entry["id"]
    for tool in as_list(pod_block.get("tool")):
        if isinstance(tool, dict):
            for entry in as_list(tool.get("graph")):
                if isinstance(entry, dict) and "id" in entry:
                    yield entry["id"]


def check_graphs():
    onto = ontology()
    failures, checked = [], 0
    for path in sorted(glob.glob("example/pod-spaces/**/*.databook.md", recursive=True)):
        if skip(path):
            continue
        fm_text, _, body = split_frontmatter(open(path).read())
        pod_block = (yaml.safe_load(fm_text) or {}).get("pod") or {}
        for gid in graph_ids(pod_block):
            lines = extract_graph_block(body, gid + "#graph")
            if lines is None:
                continue
            g = rdflib.Graph().parse(data="\n".join(lines), format="turtle")
            for s, o in g.subject_objects(RDFS.comment):
                failures.append(f"12b {path} {gid}: {s} carries rdfs:comment {str(o)[:60]!r}")
            for ind in set(g.subjects(RDF.type, None)):
                types = set(g.objects(ind, RDF.type))
                if any(SERVICE in set(onto.transitive_objects(t, RDFS.subClassOf)) for t in types):
                    if (ind, RDFS.label, None) in g:
                        failures.append(f"12d {path} {gid}: service {ind} carries rdfs:label")
                    continue
                designator = kind_of(types, onto)
                if designator is None:
                    continue
                checked += 1
                if (ind, RDFS.label, None) not in g:
                    continue
                named = any((d, RDF.type, designator) in g for d in g.objects(ind, DESIGNATED_BY))
                if not named:
                    failures.append(
                        f"12c {path} {gid}: {ind} carries rdfs:label but no "
                        f"{designator.split('/')[-1]} name in the same graph")
    return failures, checked


def main():
    failures = check_shapes()
    graph_failures, checked = check_graphs()
    failures += graph_failures
    for f in failures:
        print(f)
    print(f"TTL-12: {checked} organization, itinerary, medication and place individuals checked")
    print("TTL-12", "PASS" if not failures else f"FAIL ({len(failures)})")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
