"""Retrospective breast cytology benchmark; no clinical use."""
import argparse, json
from pathlib import Path
import numpy as np
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.metrics import roc_auc_score, brier_score_loss
ROOT = Path(__file__).resolve().parent

def decision(p, lo, hi):
    return np.where(p < lo, 0, np.where(p >= hi, 1, -1))

def measure(y, d):
    fn = int(((y == 1) & (d == 0)).sum())
    fp = int(((y == 0) & (d == 1)).sum())
    rm = int(((y == 1) & (d == -1)).sum())
    rb = int(((y == 0) & (d == -1)).sum())
    return dict(fn=fn, fp=fp, review=rm+rb, review_malignant=rm,
                review_benign=rb, cost=10*fn+2*fp+rm+rb)

def run(X, y, seed):
    tr, rest = train_test_split(np.arange(len(y)), test_size=.4, random_state=seed, stratify=y)
    va, te = train_test_split(rest, test_size=.5, random_state=seed, stratify=y[rest])
    assert not (set(tr)&set(va) or set(tr)&set(te) or set(va)&set(te))
    model = make_pipeline(StandardScaler(), LogisticRegression(C=1, max_iter=5000, random_state=seed))
    model.fit(X[tr], y[tr])
    pv = model.predict_proba(X[va])[:,1]
    candidates = []
    for lo in [.05,.10,.20,.30,.40,.50]:
        for hi in [.50,.60,.70,.80,.90,.95]:
            m = measure(y[va], decision(pv,lo,hi))
            candidates.append((m['cost'],m['fn'],m['review'],lo,hi))
    _,_,_,lo,hi = min(candidates)
    p = model.predict_proba(X[te])[:,1]
    policies = [measure(y[te], decision(p,a,b)) for a,b in [(.5,.5),(lo,lo),(lo,hi)]]
    return model, te, p, lo, hi, policies

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--all-cases', action='store_true', help='Export all held-out feature vectors')
    args = parser.parse_args()
    data = load_breast_cancer(); X = data.data; y = (data.target == 0).astype(int)
    model,te,p,lo,hi,policies = run(X,y,42)
    rows = []
    for seed in range(20):
        _,_,_,a,b,(base,lower,review) = run(X,y,seed)
        rows.append([seed,a,b,base['fn'],review['fn'],review['review'],base['cost'],lower['cost'],review['cost']])
    r = np.array(rows)
    stress = dict(seeds=list(range(20)), fewer_missed=int((r[:,4]<r[:,3]).sum()),
        same_missed=int((r[:,4]==r[:,3]).sum()), more_missed=int((r[:,4]>r[:,3]).sum()),
        cheaper_than_baseline=int((r[:,8]<r[:,6]).sum()), same_cost=int((r[:,8]==r[:,6]).sum()),
        costlier_than_baseline=int((r[:,8]>r[:,6]).sum()), cheaper_than_lower=int((r[:,8]<r[:,7]).sum()),
        same_as_lower=int((r[:,8]==r[:,7]).sum()), costlier_than_lower=int((r[:,8]>r[:,7]).sum()),
        review_range=[int(r[:,5].min()),int(r[:,5].max())])
    result = dict(n=114, malignant=int(y[te].sum()), benign=int((y[te]==0).sum()), low=lo, high=hi,
        auc=float(roc_auc_score(y[te],p)), brier=float(brier_score_loss(y[te],p)),
        policies=policies, stress=stress)
    sc,lr = model.steps[0][1],model.steps[1][1]
    # Fixed examples illustrate benign, malignant, deferral, and a residual error.
    examples = [i for i in range(len(te)) if args.all_cases or i+1 in (1,17,66,86) or (i+1==next(j+1 for j in range(len(te)) if y[te[j]]==1 and p[j]>=hi))]
    payload = dict(features=list(data.feature_names), mean=sc.mean_.tolist(), scale=sc.scale_.tolist(),
        coef=lr.coef_[0].tolist(), intercept=float(lr.intercept_[0]), result=result,
        scores=[[float(q),int(y[j])] for q,j in zip(p,te)],
        cases=[dict(id=i+1,x=X[te[i]].tolist(),label=int(y[te[i]]),p=float(p[i])) for i in examples])
    (ROOT/'model.js').write_text('window.MODEL = '+json.dumps(payload,separators=(',',':'))+';\n')
    (ROOT/'results.json').write_text(json.dumps(dict(primary=result, exploratory_rows=rows),indent=2)+'\n')
    print(json.dumps(result,indent=2))
if __name__ == '__main__': main()
