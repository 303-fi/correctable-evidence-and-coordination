"""Bounded positive-Horn revocation study using RDFLib for dependency traversal.

No negation, probabilistic truth, external actions, or production authorization.
The selective algorithm is a small DRed-style reference experiment.
"""
import json
import random
from collections import Counter
from rdflib import Graph, URIRef

DEP = URIRef("urn:study:depends-on-revision")
PREFIX = "urn:study:fact:"

def closure(base, rules, allowed=None):
    known = set(base)
    while True:
        added = {head for head, body in rules
                 if (allowed is None or head in allowed) and body <= known} - known
        if not added:
            return known
        known.update(added)

def dependencies(rules, rng=None, missing=0):
    graph = Graph()
    for head, body in rules:
        for premise in body:
            if rng is None or rng.random() >= missing:
                graph.add((URIRef(PREFIX+str(premise)), DEP, URIRef(PREFIX+str(head))))
    return graph

def affected(graph, deleted):
    return {int(str(x)[len(PREFIX):])
            for x in graph.transitive_objects(URIRef(PREFIX+str(deleted)), DEP)}

def dred(old, live, rules, graph, deleted):
    impacted = affected(graph, deleted)
    # Overdelete potentially affected facts, then rederive only those facts.
    seed = (old - impacted) | live
    return closure(seed, rules, impacted)

def local_support_prune(old, base, live, rules):
    # This deliberately weak baseline permits self-supporting cycles.
    known = old - (base - live)
    while True:
        supported = live | {h for h, body in rules if body <= known}
        new = known & supported
        if new == known:
            return known
        known = new

def evaluate(cases=400):
    counts = Counter()
    samples = {}
    for seed in range(cases):
        rng = random.Random(seed)
        base = set(range(6))
        rules = [(h, frozenset(rng.sample(range(16), rng.choice([1, 2, 2, 3]))))
                 for h in range(6,16) for _ in range(rng.randint(1,4))]
        old = closure(base, rules)
        deleted = rng.choice(sorted(base))
        live = base - {deleted}
        expected = closure(live, rules)
        complete = dependencies(rules)
        incomplete = dependencies(rules, random.Random(seed+10000), .20)
        methods = {
            "descendant_delete": old - affected(complete, deleted),
            "local_support_prune": local_support_prune(old, base, live, rules),
            "dred_complete": dred(old, live, rules, complete, deleted),
            "dred_missing_edges": dred(old, live, rules, incomplete, deleted),
        }
        counts["cases"] += 1
        counts["changed_cases"] += old != expected
        for name, result in methods.items():
            counts[name+"_exact_cases"] += result == expected
            counts[name+"_false_retained"] += len(result - expected)
            counts[name+"_false_retracted"] += len(expected - result)
            if result != expected and name not in samples:
                samples[name] = {"seed": seed, "deleted": deleted,
                                 "false_retained": sorted(result-expected),
                                 "false_retracted": sorted(expected-result)}
        assert methods["dred_complete"] == expected
    return dict(counts), samples

def controls():
    # A and B independently suffice for X. A is then withdrawn.
    rules = [(2,frozenset([0])), (2,frozenset([1])),
             (3,frozenset([2])), (4,frozenset([5])), (5,frozenset([4])),
             (4,frozenset([0]))]
    base = {0,1,6}
    old = closure(base, rules)
    live = {1,6}
    expected = closure(live, rules)
    graph = dependencies(rules)
    exact = dred(old, live, rules, graph, 0)
    local = local_support_prune(old, base, live, rules)
    assert 2 in expected and 3 in expected and 6 in expected
    assert 4 not in expected and 5 not in expected
    assert exact == expected and {4,5} <= local
    return {"old": sorted(old), "after": sorted(expected),
            "local_cycle_false_retention": sorted(local-expected)}

def permission_control():
    # Authority is a separate, scoped, expiring grant ledger.
    grants = [
        {"principal":"reader", "action":"read", "resource":"note",
         "start":0, "end":5, "revoked":False},
        {"principal":"editor", "action":"edit", "resource":"note",
         "start":0, "end":9, "revoked":True},
    ]
    def allow(p, action, resource, time):
        return any(g["principal"] == p and g["action"] == action and
                   g["resource"] == resource and g["start"] <= time < g["end"]
                   and not g["revoked"] for g in grants)
    result = {"read_at_4":allow("reader","read","note",4),
              "read_at_5":allow("reader","read","note",5),
              "revoked_edit":allow("editor","edit","note",4),
              "wrong_principal":allow("editor","read","note",4)}
    assert result == {"read_at_4":True,"read_at_5":False,
                      "revoked_edit":False,"wrong_principal":False}
    return result

if __name__ == "__main__":
    counts, examples = evaluate()
    print(json.dumps({"counts":counts, "first_failures":examples,
                      "controls":controls(), "permissions":permission_control()}, indent=2))
