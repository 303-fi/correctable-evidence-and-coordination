from collections import deque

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
