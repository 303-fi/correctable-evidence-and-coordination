"""Exact checks for the agreement / abstention example. Python 3, stdlib.
No model runs, random draws, external files outside this directory or network.
"""
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path
import csv
import json

ROOT = Path(__file__).resolve().parent
VARS = 'YBSM'
TRIPLES = ('YBS', 'BSM', 'YSM')
# Rows (G,M) = 11, 10, 01, 00. G = 1[B=S].
TOTAL = (420, 140, 110, 330)


def require(ok, label):
    if not ok:
        raise ValueError(label)


def construct(t):
    """Probability masses times 1,000. Split each row evenly across B=0,1."""
    w = (t, 80-t, t-30, 150-t)
    table = {}
    for (g, m), size, wrong in zip(((1,1),(1,0),(0,1),(0,0)), TOTAL, w):
        for b, err in product(range(2),repeat=2):
            key = (b ^ err, b, b ^ (1-g), m)
            table[key] = Q(wrong if err else size-wrong, 2)
    require(min(table.values()) >= 0 and sum(table.values()) == 1000, 'mass')
    return table


def margin(table, labels):
    out = {}
    for row, mass in sorted(table.items()):
        key = ''.join(str(row[VARS.index(field)]) for field in labels)
        out[key] = out.get(key, 0) + mass
    return dict(sorted(out.items()))


def via_hidden_regime(dependent):
    """H affects B reliability. The flagger reads G and H, never Y."""
    table = dict.fromkeys(product(range(2),repeat=4), Q(0))
    def p(bit, prob):
        return prob if bit else 1-prob
    for y,h,err_b,err_s,flip in product(range(2),repeat=5):
        b,s = y ^ err_b, y ^ err_s
        g = int(b==s)
        pb = (Q(1,37), Q(9,13))[h]
        pf = Q(1,4)
        if dependent:
            pf = ((Q(17,96),Q(13,32)),(Q(5,16),Q(1,48)))[g][h]
        weight = 500 * p(h,Q(13,50)) * p(err_b,pb) * p(err_s,Q(2,5)) * p(flip,pf)
        table[y,b,s,g^flip] += weight
    return table


def score(table, policy):
    return sum(n*((1 if y==b else -4) if policy[2*b+m] else 0)
               for (y,b,s,m), n in table.items()) / 10  # units per 100


def inspect(table):
    for g in (0,1):
        den = sum(n for (_,b,s,m),n in table.items() if int(b==s)==g)
        num = sum(n for (_,b,s,m),n in table.items() if int(b==s)==g==m)
        require(4*num == 3*den, 'flag reliability within stratum')
    rows = {}
    for m in (1,0):
        right = sum(n for (y,b,s,flag),n in table.items() if m==flag and y==b)
        wrong = sum(n for (y,b,s,flag),n in table.items() if m==flag and y!=b)
        rows[str(m)] = {'right':int(right),'wrong':int(wrong),
                        'payoff_per_100_if_only_this_flag':int((right-4*wrong)/10)}
    scores = {pol:score(table,pol) for pol in product(range(2),repeat=4)}
    winners = [pol for pol,v in scores.items() if v==max(scores.values())]
    require(len(winners)==1,'unique policy')
    return {'counts_by_flag':rows, 'optimal_actions_BM_00_01_10_11':list(winners[0])}


def main():
    a,b = construct(60),construct(76)
    require(via_hidden_regime(False)==a and via_hidden_regime(True)==b, 'latent construction')
    require(all(v.denominator==1 and v>0 for tab in (a,b) for v in tab.values()),'positive integer examples')
    for tab,name in ((a,'A'),(b,'B')):
        with (ROOT / ('world-'+name+'.csv')).open(newline='',encoding='utf-8') as f:
            saved = list(csv.DictReader(f))
            data = {tuple(int(row[k]) for k in VARS):int(row['weight']) for row in saved}
        require(len(saved)==16 and data==tab,'saved table '+name)
    case = json.loads((ROOT/'problem.json').read_text(encoding='utf-8'))
    require(case['observed_counts']=={t:margin(a,t) for t in TRIPLES},'problem data')
    pairs = [''.join(p) for p in combinations(VARS,2)]
    for key in pairs+list(TRIPLES):
        require(margin(a,key)==margin(b,key), 'matched '+key)
    require(margin(a,'YBM')!=margin(b,'YBM'),'missing margin must differ')
    ar, br = inspect(a),inspect(b)
    require(ar['optimal_actions_BM_00_01_10_11']==[0,1,0,1], 'A')
    require(br['optimal_actions_BM_00_01_10_11']==[1,0,1,0], 'B')
    # The paper proves necessity of the interval. Its endpoints are attained.
    for t in (30,60,68,76,80):
        w = construct(t)
        require(all(margin(w,v)==margin(a,v) for v in TRIPLES), 'feasibility')
        require(score(w,(0,1,0,1))==68-t, 'score')
    out = {'matched_pairs':pairs,'matched_triples':list(TRIPLES),'missing_triple':'YBM',
           'act_on_1_sharp_range_per_100':[-12,38], 'A':ar,'B':br,
           'equal_coverage_47pct_act_on_one_per_100':[str(Q(8*47,53)),str(-Q(8*47,53))],
           'verified_latent_construction':True}
    print(json.dumps(out,indent=2))


if __name__=='__main__':
    main()
