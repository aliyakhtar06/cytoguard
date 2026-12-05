"""Exploratory check, after inspecting original test results. Run next to train.py.
No changes to the original fitted model or decision policy. No new external holdout.
"""
import csv
from pathlib import Path
import numpy as np
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from train import run, decision, measure
D=load_breast_cancer(); X=D.data; y=(D.target==0).astype(int)
grid=[.05,.10,.20,.30,.40,.50,.60,.70,.80,.90,.95]
rows=[]
for seed in range(20):
    model, te, p, lo, hi, policies = run(X,y,seed)
    tr,rest=train_test_split(np.arange(len(y)),test_size=.4,random_state=seed,stratify=y)
    va,te2=train_test_split(rest,test_size=.5,random_state=seed,stratify=y[rest]); assert np.array_equal(te,te2)
    pv=model.predict_proba(X[va])[:,1]
    t=min((measure(y[va],decision(pv,t,t))['cost'],measure(y[va],decision(pv,t,t))['fn'],t) for t in grid)[-1]
    binary=measure(y[te],decision(p,t,t)); defer=policies[2]
    rows.append([seed,t,lo,hi,binary['fn'],binary['fp'],binary['cost'],defer['fn'],defer['fp'],defer['review'],defer['cost']])
path=Path(__file__).with_name('tuned_binary_comparison.csv')
with path.open('w',newline='') as f:
    w=csv.writer(f);w.writerow(['seed','binary_threshold','defer_lower','defer_upper','binary_missed','binary_false_positive','binary_cost','defer_missed','defer_false_positive','defer_review','defer_cost']);w.writerows(rows)
a=np.array(rows)
for label,i,j in [('cost',10,6),('missed',7,4)]:
    print(label, 'lower/equal/higher:', int(sum(a[:,i]<a[:,j])),int(sum(a[:,i]==a[:,j])),int(sum(a[:,i]>a[:,j])))
print('Mean illustrative cost: binary', a[:,6].mean(), 'deferral',a[:,10].mean())
