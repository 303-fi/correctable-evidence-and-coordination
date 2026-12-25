"""Independent finite-model oracle for positive Horn closure and revocation."""
import json
import random
from study import closure, dependencies, dred

def model_intersection(base, rules, n):
    models = []
    for mask in range(1 << n):
        candidate = {i for i in range(n) if (mask >> i) & 1}
        if base <= candidate and all(not body <= candidate or head in candidate
                                     for head, body in rules):
            models.append(candidate)
    assert models
    return set.intersection(*models)

def run():
    cases = 0
    for seed in range(150):
        rng = random.Random(seed)
        base = {0, 1, 2}
        rules = [(h, frozenset(rng.sample(range(6), rng.choice((1,2,3)))))
                 for h in range(3,6) for _ in range(rng.randint(1,4))]
        expected = model_intersection(base, rules, 6)
        assert closure(base, rules) == expected
        graph = dependencies(rules)
        for deleted in sorted(base):
            live = base - {deleted}
            target = model_intersection(live, rules, 6)
            assert dred(expected, live, rules, graph, deleted) == target
            cases += 1
    return {"networks":150, "deletions":cases, "model_assignments_per_check":64,
            "mismatches":0}

if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
