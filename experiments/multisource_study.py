"""Multi-origin sensitivity control for revision_study.py.

Uses distinct held-out VitaminC passages with matched annotated support.
Version, source identity, independence and reposts are synthetic.
"""
import collections
import contextlib
import io
import json
import random
import runpy
from pathlib import Path

with contextlib.redirect_stdout(io.StringIO()):
    d = runpy.run_path(str(Path(__file__).with_name("contrast.py")))
y, groups, test = d["y"], d["g"], d["test"]
pred = d["preds"]["overlap_numeric_negation"]
examples = d["examples"]
by = collections.defaultdict(lambda: collections.defaultdict(dict))
for i, group in enumerate(groups):
    if test[i]:
        evidence = examples[i]["input"].rsplit("\nClaim: ", 1)[0]
        by[group][int(y[i])].setdefault(evidence, i)
r = random.Random(901)
cases = []
for group in sorted(by):
    buckets = by[group]
    labels = [label for label, rows in buckets.items() if len(rows) >= 2]
    if len(labels) < 2:
        continue
    current_label, old_label = r.sample(sorted(labels), 2)
    current = r.sample(list(buckets[current_label].values()), 2)
    old = r.choice(list(buckets[old_label].values()))
    cases.append((current_label, current, old))

def vote(xs):
    if not xs:
        return None
    counts = collections.Counter(xs)
    winners = sorted(k for k, v in counts.items() if v == max(counts.values()))
    # Stable random tie policy is common to all methods.
    return rng.choice(winners)

def trial(seed, copies, missing, flip, oracle_labels):
    global rng
    rng = random.Random(seed)
    rows = []
    for label, current, old in cases:
        reports = []
        for origin, idx in enumerate(current + [old]):
            version = int(origin < 2)
            observed = None if rng.random() < missing else version
            if observed is not None and rng.random() < flip:
                observed = 1 - observed
            value = int(y[idx] if oracle_labels else pred[idx])
            for c in range(copies if origin == 2 else 1):
                posted = 2 if origin == 2 and c > 0 else version
                reports.append((origin, observed, posted, value))
        rng.shuffle(reports)
        unique = {x[0]: x for x in reports}
        latest = max(x[2] for x in reports)
        choices = {
            "report_vote": vote([x[3] for x in reports]),
            "latest_post_vote": vote([x[3] for x in reports if x[2] == latest]),
            "origin_dedup_vote": vote([x[3] for x in unique.values()]),
            "observed_current": vote([x[3] for x in unique.values() if x[1] == 1]),
            "oracle_current": vote([x[3] for x in unique.values() if x[0] < 2]),
        }
        rows.append({k: None if v is None else int(v == label) for k, v in choices.items()})
    return rows

def summarize(copies, missing, flip, oracle):
    runs = [trial(s, copies, missing, flip, oracle) for s in range(10)]
    out = {}
    for key in runs[0][0]:
        vals = [row[key] for run in runs for row in run]
        n = len(vals)
        answered = sum(v is not None for v in vals)
        correct = sum(v == 1 for v in vals)
        out[key] = {"coverage": round(answered/n, 4),
                    "correct_per_case": round(correct/n, 4),
                    "accuracy_answered": round(correct/answered, 4) if answered else None}
    diffs = [sum((run[i]["observed_current"] or 0) - (run[i]["origin_dedup_vote"] or 0)
                 for run in runs)/len(runs) for i in range(len(cases))]
    rr = random.Random(56)
    boot = sorted(sum(rr.choices(diffs, k=len(diffs)))/len(diffs) for _ in range(1000))
    return {"policies": out, "current_minus_dedup": round(sum(diffs)/len(diffs), 4),
            "claim_bootstrap_95pct": [round(boot[25], 4), round(boot[974], 4)]}

result = {"claims": len(cases), "seeds": list(range(10)), "conditions": {}}
for copies in (1, 3, 7):
    for missing, flip in ((0, 0), (.25, .1), (.25, .25), (.25, .5)):
        for oracle in (False, True):
            key = f"copies={copies},missing={missing},flip={flip},gold_labels={oracle}"
            result["conditions"][key] = summarize(copies, missing, flip, oracle)
print(json.dumps(result, indent=2))
