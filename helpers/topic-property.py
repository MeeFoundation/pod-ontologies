#!/usr/bin/env python3
"""
topic-property.py — integrity.md's TTL-11: a form's record points at the
form's own topic.

A form shape may name a pod:topicProperty (pod.ttl): the property by which the
record it targets points at the form's topic, such as med:forPatient on
medshapes:MedicationListShape. The app writes that property's value from the
holding tool's pod:formTopic and renders no field for it, so the two can never
disagree. This check holds the example data to the same rule: for every form
graph under example/pod-spaces/ whose pod:shape names a topic property, every
individual of that shape's sh:targetClass in the graph carries the property
exactly once, and its value is the tool's formTopic.

Usage (from the repo root):
    python3 helpers/topic-property.py
Exit: 0 when every such record matches its form's topic, 1 otherwise.
"""
import glob
import os
import sys

import rdflib
import yaml
from rdflib.namespace import RDF, SH

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(REPO)
sys.path.insert(0, os.path.join(REPO, "helpers"))

from databook_graphs import (  # noqa: E402
    as_list, extract_graph_block, resolve, split_frontmatter,
)

TOPIC_PROPERTY = rdflib.URIRef("http://mee.foundation/ontologies/pod#topicProperty")


def load_shapes():
    g = rdflib.Graph()
    for f in glob.glob("**/shacl/*.ttl", recursive=True):
        if "under-development" in f.split(os.sep):
            continue
        g.parse(f, format="turtle")
    return g


def main():
    shapes = load_shapes()
    topic_props = {}
    for shape, prop in shapes.subject_objects(TOPIC_PROPERTY):
        targets = list(shapes.objects(shape, SH.targetClass))
        topic_props[shape] = (prop, targets)
    if len({s for s in topic_props}) != len(list(shapes.subject_objects(TOPIC_PROPERTY))):
        print("FAIL: a shape names more than one pod:topicProperty")
        return 1

    failures, checked = [], 0
    for path in sorted(glob.glob("example/pod-spaces/**/*.databook.md", recursive=True)):
        if "under-development" in path.split(os.sep):
            continue
        fm_text, _, body = split_frontmatter(open(path).read())
        pod_block = (yaml.safe_load(fm_text) or {}).get("pod") or {}
        for tool in as_list(pod_block.get("tool")):
            if not isinstance(tool, dict) or tool.get("type") != "form":
                continue
            topic = rdflib.URIRef(resolve(tool["formTopic"]))
            for entry in as_list(tool.get("graph")):
                for shape_curie in as_list(entry.get("shape")):
                    shape = rdflib.URIRef(resolve(shape_curie))
                    if shape not in topic_props:
                        continue
                    prop, targets = topic_props[shape]
                    lines = extract_graph_block(body, entry["id"] + "#graph")
                    if lines is None:
                        failures.append(f"{path}: {entry['id']} has no embedded Turtle")
                        continue
                    g = rdflib.Graph().parse(data="\n".join(lines), format="turtle")
                    records = {s for t in targets for s in g.subjects(RDF.type, t)}
                    if not records:
                        failures.append(f"{path}: {entry['id']} has no {shape_curie} record")
                    for rec in sorted(records):
                        checked += 1
                        values = set(g.objects(rec, prop))
                        if values != {topic}:
                            got = ", ".join(sorted(str(v) for v in values)) or "none"
                            failures.append(
                                f"{path}: {entry['id']} {rec.n3()} {prop.n3()} is {got}; "
                                f"the form's topic is {topic.n3()}")

    for f in failures:
        print("FAIL:", f)
    print(f"TTL-11 {'PASS' if not failures else 'FAIL'}: {checked} record(s) checked "
          f"against {len(topic_props)} shape(s) naming a topic property")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
