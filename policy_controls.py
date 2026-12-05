"""Exploratory controls on the original frozen test split."""
import json, math
from pathlib import Path
import numpy as np
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from scipy.stats import hypergeom
from train import run, decision, measure
D=load_breast_cancer(); X=D.data;y=(D.target==0).astype(int)
model,te,p,lo,hi,pol=run(X,y,42); Y=y[te]
# Equal review budget, no hindsight in selection: sample six cases uniformly
# from the 0.50 negative pool. Calculate exact hypergeometric distribution.
base=decision(p,.5,.5); negative=np.flatnonzero(base==0); N=len(negative); K=int(Y[negative].sum()); n=pol[2]['review']
selected=(p>=lo)&(p<hi); caught=int(Y[selected].sum()); assert np.all(base[selected]==0)
control={'negative_pool':N,'malignant_in_pool':K,'budget':n,'malignant_deferred':caught,'random_expected':float(n*K/N),'random_tail_at_least_observed':float(hypergeom.sf(caught-1,N,K,n))}
# Conformal alternative: use calibration set to construct class-specific sets.
# Alpha levels fixed for this exploratory comparison; no choice based on test.
tr,rest=train_test_split(np.arange(len(y)),test_size=.4,random_state=42,stratify=y)
va,te2=train_test_split(rest,test_size=.5,random_state=42,stratify=y[rest]);assert np.array_equal(te,te2)
pv=model.predict_proba(X[va])[:,1]; rows=[]
for alpha in [.05,.10,.20]:
    qs=[]
    for c in [0,1]:
        s=np.sort((pv if c==0 else 1-pv)[y[va]==c]); k=math.ceil((len(s)+1)*(1-alpha));qs.append(float(s[k-1]) if k<=len(s) else 1.)
    included=np.column_stack([p<=qs[0],1-p<=qs[1]])
    d=np.where(included.sum(axis=1)==1,included[:,1].astype(int),-1)
    covered=included[np.arange(len(Y)),Y]
    rows.append(dict(alpha=alpha,q_benign=qs[0],q_malignant=qs[1],coverage=float(covered.mean()),malignant_coverage=float(covered[Y==1].mean()),benign_coverage=float(covered[Y==0].mean()),empty_sets=int((included.sum(axis=1)==0).sum()),two_label_sets=int((included.sum(axis=1)==2).sum()),**measure(Y,d)))
result=dict(equal_budget_random=control,conformal=rows);Path(__file__).with_name('policy_controls.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
