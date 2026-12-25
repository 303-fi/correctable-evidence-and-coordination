"""Contrastive evidence diagnostic, Python 3 + NumPy."""
import json, hashlib, re, collections
import numpy as np
from pathlib import Path
p=Path(__file__).with_name('vitaminc-task.json')
raw=p.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='10f83da50374701fc7ce69162a7a167b14e1a86351201aa8bf14b56fa0a3214f'
examples=json.loads(raw)['examples']
labels=['True','False','Neither']
neg=set('no not never neither without none'.split())
def tokens(s):return set(re.findall(r"\b\w+\b",s.lower()))
def features(e,c):
 a,b=tokens(e),tokens(c); inter=len(a&b)
 na={t for t in a if any(x.isdigit() for x in t)}
 nb={t for t in b if any(x.isdigit() for x in t)}
 return [inter/max(1,len(b)),inter/max(1,len(a|b)),inter/max(1,len(a)),len(a)/100,len(b)/100], [len(na&nb)/max(1,len(nb)),len(nb-na),len(na-nb),int(bool(a&neg)),int(bool(b&neg)),int(bool(a&neg)!=bool(b&neg))]
xs=[];ys=[];groups=[]
for item in examples:
 e,c=item['input'].rsplit(chr(10)+'Claim: ',1)
 y=labels.index(max(item['target_scores'],key=item['target_scores'].get))
 f,g=features(e,c);xs.append(f+g);ys.append(y);groups.append(c)
X=np.array(xs,dtype=float);y=np.array(ys);g=np.array(groups)
test=np.array([int(hashlib.sha256(c.encode()).hexdigest()[:8],16)%5==0 for c in groups])
train=~test
def fit(cols):
 A=X[:,cols]; mu=A[train].mean(axis=0);sd=A[train].std(axis=0);sd[sd<1e-8]=1
 A=np.column_stack(((A-mu)/sd,np.ones(len(A))))
 T=A[train];Y=np.eye(3)[y[train]]
 w=np.zeros((T.shape[1],3))
 for _ in range(250):
  z=T@w;z-=z.max(axis=1,keepdims=True)
  prob=np.exp(z);prob/=prob.sum(axis=1,keepdims=True)
  w-=0.12*(T.T@(prob-Y)/len(T)+0.01*w)
 return (A@w).argmax(axis=1)
preds={'majority':np.full(len(y),np.bincount(y[train]).argmax()),'overlap':fit(list(range(5))),'overlap_numeric_negation':fit(list(range(11)))}
by=collections.defaultdict(list)
for i in np.flatnonzero(test):by[g[i]].append(i)
contrast=[v for v in by.values() if len(set(y[v]))>1]
def pairscore(v,pred):
 counts=collections.Counter(y[v]);correct=collections.Counter(y[i] for i in v if pred[i]==y[i])
 total=sum(counts[a]*counts[b] for a in range(3) for b in range(a))
 good=sum(correct[a]*correct[b] for a in range(3) for b in range(a))
 return good/total
res={}
for name,pred in preds.items():
 res[name]={'accuracy':round(float((pred[test]==y[test]).mean()),4),
 'contrast_group_mean_pair_both_correct':round(float(np.mean([pairscore(v,pred) for v in contrast])),4),
 'contrast_groups':len(contrast)}
print(json.dumps({'train':int(train.sum()),'test':int(test.sum()),'test_claim_groups':len(by),'results':res},indent=2))

# Evaluate opposing-label evidence pairs with high token overlap within claims.
ev=[tokens(item['input'].rsplit(chr(10)+'Claim: ',1)[0]) for item in examples]
strata={}
for name,pred in preds.items():
 n=ok=collide=0
 for v in contrast:
  for pos,i in enumerate(v):
   for j in v[pos+1:]:
    if y[i]==y[j]:continue
    sim=len(ev[i]&ev[j])/max(1,len(ev[i]|ev[j]))
    if sim<0.8:continue
    n+=1;ok+=int(pred[i]==y[i] and pred[j]==y[j])
    cols=5 if name=='overlap' else 11
    collide+=int(np.array_equal(X[i,:cols],X[j,:cols]))
 strata[name]={'pairs':n,'both_correct':ok,'both_correct_rate':round(ok/max(1,n),4),'identical_feature_pairs':collide if name!='majority' else n}
diff=np.array([float((preds['overlap_numeric_negation'][v]==y[v]).mean()-(preds['overlap'][v]==y[v]).mean()) for v in by.values()])
rng=np.random.default_rng(42)
boot=np.array([rng.choice(diff,len(diff),replace=True).mean() for _ in range(1000)])
print(json.dumps({'high_overlap_pairs':strata,'claim_macro_accuracy_difference':round(float(diff.mean()),4),'claim_bootstrap_95pct':np.quantile(boot,[.025,.975]).round(4).tolist()},indent=2))
