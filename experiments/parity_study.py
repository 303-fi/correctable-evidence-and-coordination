"""Finite signed-graph coordination and missing-constraint study, stdlib only."""
from collections import Counter, deque
from itertools import combinations, product
import json

def solve(n, edges):
    adj = [[] for _ in range(n)]
    for u, v, b in edges:
        adj[u].append((v, b))
        adj[v].append((u, b))
    values, paths = {}, {}
    for root in range(n):
        if root in values:
            continue
        values[root], paths[root] = 0, [root]
        q = deque([root])
        while q:
            u = q.popleft()
            for v, b in adj[u]:
                wanted = values[u] ^ b
                if v not in values:
                    values[v], paths[v] = wanted, paths[u] + [v]
                    q.append(v)
                elif values[v] != wanted:
                    # Closed walk from root through u, edge u-v, back to root.
                    return None, paths[u] + [v] + paths[v][-2::-1]
    return values, None

def verify_witness(walk, edges):
    lookup = {(min(u,v), max(u,v)): b for u,v,b in edges}
    if not walk or walk[0] != walk[-1]:
        return False
    parity = 0
    for u,v in zip(walk, walk[1:]):
        if (min(u,v),max(u,v)) not in lookup:
            return False
        parity ^= lookup[min(u,v),max(u,v)]
    return parity == 1

def brute(n, edges):
    return any(all(((mask >> u) ^ (mask >> v)) & 1 == b for u,v,b in edges)
               for mask in range(1 << n))

result = {}
for n in range(1, 6):
    possible = list(combinations(range(n), 2))
    counts = Counter()
    for labels in product((-1, 0, 1), repeat=len(possible)):
        edges = [(u,v,b) for (u,v),b in zip(possible, labels) if b >= 0]
        values, witness = solve(n, edges)
        feasible = values is not None
        assert feasible == brute(n, edges)
        if feasible:
            assert all(values[u] ^ values[v] == b for u,v,b in edges)
        else:
            assert verify_witness(witness, edges)
        counts["graphs"] += 1
        counts["feasible" if feasible else "infeasible"] += 1
        if n == 5 and not feasible:
            # Uniformly enumerate one omitted constraint, conditional on full
            # graph infeasibility. No claim about real missingness rates.
            for i in range(len(edges)):
                reduced = edges[:i] + edges[i+1:]
                if solve(n, reduced)[0] is not None:
                    counts["false_feasible_after_one_omission"] += 1
                counts["infeasible_single_omission_trials"] += 1
    result[str(n)] = dict(counts)
print(json.dumps(result, indent=2))
