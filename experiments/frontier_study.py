"""Simulated targeted provenance refresh with a bounded query budget."""
import json
import random
from collections import Counter, defaultdict
from study import closure

def reach(graph, root):
    seen = {root}
    todo = [root]
    while todo:
        for v in graph.get(todo.pop(), ()):
            if v not in seen:
                seen.add(v)
                todo.append(v)
    return seen

def repair(old, live, rules, graph, deleted):
    impacted = reach(graph, deleted)
    seed = (old - impacted) | live
    while True:
        extra = {h for h, body in rules if h in impacted and body <= seed} - seed
        if not extra:
            return seed
        seed |= extra

def run():
    output = {}
    for topology in ('sparse', 'dense'):
        counts = defaultdict(Counter)
        for seed in range(300):
            rng = random.Random(seed)
            base = set(range(6))
            rules = [(h, frozenset(rng.sample(range(20), rng.choice((1,2,3)))))
                     for h in range(6,20)
                     for _ in range(rng.randint(1, 2 if topology == 'sparse' else 5))]
            truth = defaultdict(set)
            for head, body in rules:
                for p in body:
                    truth[p].add(head)
            observed = defaultdict(set)
            for p in sorted(truth):
                for h in sorted(truth[p]):
                    if rng.random() >= .25:
                        observed[p].add(h)
            old = closure(base, rules)
            deleted = rng.choice(sorted(base))
            live = base - {deleted}
            target = closure(live, rules)
            for policy in ('none', 'random_frontier', 'reach_priority'):
                graph = defaultdict(set, {p: set(v) for p,v in observed.items()})
                queried = set()
                choice = random.Random(seed + 81000)
                for budget in (0, 1, 3, 6):
                    while policy != 'none' and len(queried) < budget:
                        candidates = reach(graph, deleted) - queried
                        if not candidates:
                            break
                        if not queried:
                            node = deleted
                        elif policy == 'random_frontier':
                            node = choice.choice(sorted(candidates))
                        else:
                            node = max(candidates, key=lambda x: (len(reach(graph, x)), -x))
                        graph[node] = set(truth.get(node, ()))
                        queried.add(node)
                    estimate = repair(old, live, rules, graph, deleted)
                    c = counts[(policy, budget)]
                    c['cases'] += 1
                    c['queries'] += len(queried)
                    c['exact'] += estimate == target
                    c['false_retained'] += len(estimate - target)
                    c['false_retracted'] += len(target - estimate)
                    c['closed_frontier'] += reach(graph, deleted) <= queried
                    if reach(graph, deleted) <= queried:
                        assert estimate == target
        output[topology] = {f'{p}:{b}': dict(v) for (p,b),v in counts.items()}
    return output

if __name__ == '__main__':
    print(json.dumps(run(), indent=2))
