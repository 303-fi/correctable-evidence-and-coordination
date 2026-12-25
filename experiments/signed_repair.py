"""Compare local witness repair with exact weighted signed-graph repair."""
import json
import random
from collections import Counter
from itertools import combinations
from parity_core import solve, verify_witness

def key(u, v):
    return (min(u,v), max(u,v))

def cost(values, edges, weights):
    return sum(weights[key(u,v)] for u,v,b in edges if values[u] ^ values[v] != b)

def greedy(n, edges, weights):
    remaining = list(edges)
    removed = []
    while True:
        values, witness = solve(n, remaining)
        if values is not None:
            return values, removed
        assert verify_witness(witness, remaining)
        traversals = Counter(key(u,v) for u,v in zip(witness,witness[1:]))
        # A closed walk can traverse a shared stem twice.
        candidates = [e for e, count in traversals.items() if count % 2]
        chosen = min(candidates, key=lambda e: (weights[e], e))
        removed.append(chosen)
        remaining = [(u,v,b) for u,v,b in remaining if key(u,v) != chosen]

def optimal(n, edges, weights):
    candidates = ({i: (mask >> i) & 1 for i in range(n)}
                  for mask in range(0, 1 << n, 2))
    return min((cost(x,edges,weights), tuple(x.values())) for x in candidates)[0]

def run():
    out = {}
    for density in (.25, .6, .9):
        counts = Counter()
        gaps = []
        example = None
        for seed in range(200):
            r = random.Random(seed+int(density*1000))
            edges, weights = [], {}
            for u,v in combinations(range(8),2):
                if r.random() < density:
                    edges.append((u,v,r.randrange(2)))
                    weights[u,v] = r.randint(1,5)
            opt = optimal(8,edges,weights)
            assignment, removed = greedy(8,edges,weights)
            actual = cost(assignment,edges,weights)
            assert actual >= opt
            counts["cases"] += 1
            counts["inconsistent"] += opt > 0
            counts["greedy_suboptimal"] += actual > opt
            gaps.append(actual-opt)
            if actual > opt and example is None:
                example = {"seed":seed, "optimal_cost":opt,
                           "greedy_cost":actual, "removed":removed}
            # Test a policy planned with only a partial observation graph.
            observed = [e for e in edges if r.random() >= .2]
            _, partial = greedy(8,observed,weights)
            kept = [(u,v,b) for u,v,b in observed if key(u,v) not in partial]
            proposed, _ = solve(8, kept)
            counts["partial_plan_violates_full"] += any(
                key(u,v) not in partial and proposed[u] ^ proposed[v] != b
                for u,v,b in edges)
        out[str(density)] = dict(counts, mean_greedy_gap=round(sum(gaps)/len(gaps),3),
                                 first_suboptimal=example)
    return out

if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
