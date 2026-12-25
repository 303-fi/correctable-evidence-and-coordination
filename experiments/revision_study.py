"""Versioned evidence selection on held-out VitaminC contrasts.

Run with OPENBLAS_NUM_THREADS=1 python3 -B revision_study.py.
Requires the adjacent contrast.py and the licensed upstream
vitaminc-task.json named in its README. No source text is emitted.
"""
import collections
import contextlib
import io
import json
import random
import runpy
from pathlib import Path

HERE = Path(__file__).resolve().parent
with contextlib.redirect_stdout(io.StringIO()):
    data = runpy.run_path(str(HERE / "contrast.py"))
y, groups, test = data["y"], data["g"], data["test"]
pred = data["preds"]["overlap_numeric_negation"]
by = collections.defaultdict(list)
for i, group in enumerate(groups):
    if test[i]:
        by[group].append(i)
pairs = []
r = random.Random(241)
for group in sorted(by):
    ids = by[group]
    choices = [(i, j) for pos, i in enumerate(ids) for j in ids[pos+1:]
               if y[i] != y[j]]
    if choices:
        pairs.append(r.choice(choices))

def majority(values):
    c = collections.Counter(values)
    if not c:
        return None
    winners = [k for k, v in c.items() if v == max(c.values())]
    return winners[0] if len(winners) == 1 else None

def evaluate(missing, flip, seed):
    rng = random.Random(seed)
    result = []
    for a, b in pairs:
        # Version assignment and copy counts are synthetic and independent
        # of labels. The target is support in the designated current passage.
        old, current = (a, b) if rng.random() < .5 else (b, a)
        reports = []
        for origin, version, idx in [(0, 0, old), (1, 1, current)]:
            observed = None if rng.random() < missing else version
            if observed is not None and rng.random() < flip:
                observed = 1 - observed
            for copy in range(rng.randint(1, 6)):
                # Reposts can be newer than the actual current report.
                posted = 2 if origin == 0 and copy and rng.random() < .7 else version
                reports.append((origin, observed, posted, int(pred[idx])))
        rng.shuffle(reports)
        unique = {x[0]: x for x in reports}
        known = [x for x in unique.values() if x[1] == 1]
        latest = max(x[2] for x in reports)
        policies = {
            "report_vote": majority([x[3] for x in reports]),
            "latest_post_vote": majority([x[3] for x in reports if x[2] == latest]),
            "origin_dedup_vote": majority([x[3] for x in unique.values()]),
            "observed_current": majority([x[3] for x in known]),
            "oracle_current": int(pred[current]),
        }
        result.append({k: (None if v is None else int(v == y[current]))
                       for k, v in policies.items()})
    return result

def summarize(missing, flip):
    trials = [evaluate(missing, flip, s) for s in range(10)]
    out = {}
    for name in trials[0][0]:
        vals = [row[name] for trial in trials for row in trial]
        answered = sum(v is not None for v in vals)
        correct = sum(v == 1 for v in vals)
        out[name] = dict(n=len(vals), coverage=round(answered/len(vals), 4),
                         correct_per_case=round(correct/len(vals), 4),
                         accuracy_answered=round(correct/answered, 4) if answered else None)
    # Resample claim groups, keeping repeated synthetic versions together.
    differences = [sum((trial[i]["observed_current"] or 0) -
                       (trial[i]["report_vote"] or 0) for trial in trials)/len(trials)
                   for i in range(len(pairs))]
    rng = random.Random(121)
    boot = sorted(sum(rng.choices(differences, k=len(differences)))/len(differences)
                  for _ in range(1000))
    return dict(policies=out, difference_correct_per_case=round(sum(differences)/len(differences), 4),
                claim_bootstrap_95pct=[round(boot[25], 4), round(boot[974], 4)])

print(json.dumps({"heldout_contrast_claims": len(pairs), "seeds": list(range(10)),
                  "conditions": {f"missing={m},flip={f}": summarize(m, f)
                                 for m, f in [(0, 0), (.25, 0), (.25, .25), (.5, .5)]}},
                 indent=2))
