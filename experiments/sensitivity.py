"""Vary rule topology and dependency-index omissions on matched deletions."""
import json
import random
from collections import Counter
from study import closure, dependencies, affected, dred, local_support_prune

def run():
    result = {}
    for topology in ("dag_sparse", "dag_dense", "recursive_sparse", "recursive_dense"):
        rows = {str(m): Counter() for m in (0, .05, .2, .5)}
        for seed in range(200):
            rng = random.Random(seed)
            base = set(range(6))
            rules = []
            for h in range(6,16):
                choices = list(range(h)) if topology.startswith("dag") else list(range(16))
                for _ in range(rng.randint(1, 2 if topology.endswith("sparse") else 5)):
                    size = rng.choice((1,2,3))
                    rules.append((h, frozenset(rng.sample(choices, size))))
            old = closure(base, rules)
            deleted = rng.choice(sorted(base))
            live = base - {deleted}
            target = closure(live, rules)
            full = dependencies(rules)
            prune = local_support_prune(old, base, live, rules)
            naive = old - affected(full, deleted)
            for missing in (0, .05, .2, .5):
                graph = dependencies(rules, random.Random(seed+9000), missing)
                estimate = dred(old, live, rules, graph, deleted)
                c = rows[str(missing)]
                c["cases"] += 1
                c["derived_change_cases"] += bool((old-target)-base)
                c["surviving_derived"] += len(target-base)
                c["naive_false_retracted"] += len((target-naive)-base)
                c["local_false_retained"] += len(prune-target)
                c["dred_false_retained"] += len(estimate-target)
                c["dred_false_retracted"] += len(target-estimate)
                c["dred_exact"] += estimate == target
                if missing == 0:
                    assert estimate == target
        result[topology] = {m: dict(v) for m,v in rows.items()}
    return result

if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
