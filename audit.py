"""Additional retrospective analyses. Original test results were already viewed;
all additions are exploratory, not independent confirmation."""
import csv, hashlib, json, platform
from pathlib import Path
import numpy as np
import sklearn, scipy
from scipy.stats import norm
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.metrics import roc_auc_score, average_precision_score, brier_score_loss, log_loss
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from train import decision, measure, run
P=Path(__file__).resolve().parent
D=load_breast_cancer(); X=D.data; y=(D.target==0).astype(int)
tr,rest=train_test_split(np.arange(len(y)),test_size=.4,random_state=42,stratify=y)
va,te=train_test_split(rest,test_size=.5,random_state=42,stratify=y[rest]); Y=y[te]
model,test,p,lo,hi,policies=run(X,y,42); assert np.array_equal(test,te)
pv=model.predict_proba(X[va])[:,1]; V=y[va]
LOW=[.05,.10,.20,.30,.40,.50]; HIGH=[.50,.60,.70,.80,.90,.95]
def sha(b):return hashlib.sha256(b).hexdigest()
def wilson(k,n):
 if not n:return [None,None]
 z=norm.ppf(.975); q=k/n; a=1+z*z/n; c=(q+z*z/(2*n))/a; h=z*np.sqrt(q*(1-q)/n+z*z/(4*n*n))/a
 return [float(max(0,c-h)),float(min(1,c+h))]
def stats(yy,dd):
 m=measure(yy,dd); n=len(yy); mal=int(yy.sum()); ben=n-mal; tn=ben-m['fp']-m['review_benign']; tp=mal-m['fn']-m['review_malignant']; cov=n-m['review'];
 return {**m,'n':n,'tp':tp,'tn':tn,'malignant':mal,'benign':ben,'coverage':cov/n,'selective_accuracy':(tp+tn)/cov if cov else None,'miss_rate':m['fn']/mal,'miss_ci':wilson(m['fn'],mal),'review_ci':wilson(m['review'],n),'malignant_review_rate':m['review_malignant']/mal,'benign_review_rate':m['review_benign']/ben,'malignant_auto_positive_rate':tp/mal,'benign_auto_negative_rate':tn/ben,'review_per_100':100*m['review']/n,'miss_per_100_malignant':100*m['fn']/mal}
def choose(cap=1):
 opts=[]
 for a in LOW:
  for b in HIGH:
   m=measure(V,decision(pv,a,b))
   if m['review']/len(V)<=cap+1e-12:opts.append((m['cost'],m['fn'],m['review'],a,b))
 return min(opts)[-2:] if opts else (.5,.5)
def binary():
 return min((measure(V,decision(pv,t,t))['cost'],measure(V,decision(pv,t,t))['fn'],t) for t in sorted(set(LOW+HIGH)))[-1]
b=binary(); bounds=[(.5,.5),(lo,lo),(lo,hi),(b,b)]; names=['Binary 0.50','Binary 0.20','Deferral 0.20–0.50','Validation-selected binary']
S=[dict(name=name,lower=a,upper=h,**stats(Y,decision(p,a,h))) for name,(a,h) in zip(names,bounds)]
# Paired bootstrap: fixed fitted model and policies, stratified by reference label.
rng=np.random.default_rng(20261202); boot=[]; m_idx=np.where(Y==1)[0]; b_idx=np.where(Y==0)[0]
for _ in range(4000):
 ix=np.r_[rng.choice(m_idx,len(m_idx),replace=True),rng.choice(b_idx,len(b_idx),replace=True)]
 mm=[measure(Y[ix],decision(p[ix],a,h)) for a,h in bounds]
 boot.append([mm[2]['fn']-mm[0]['fn'],mm[2]['cost']-mm[0]['cost'],mm[2]['cost']-mm[1]['cost'],mm[2]['cost']-mm[3]['cost'],roc_auc_score(Y[ix],p[ix])])
ci=np.percentile(boot,[2.5,97.5],axis=0).T.tolist()
capacity=[]
for cap in [0,.025,.05,.075,.10,.15,.20,.30,1.0]:
 a,h=choose(cap); v=measure(V,decision(pv,a,h)); t=stats(Y,decision(p,a,h));capacity.append(dict(cap=cap,lo=a,hi=h,validation_reviews=v['review'],**t))
# Costs are scenarios, not monetary values. Apply fixed policies, do not optimize on test.
cost=[]
for fn in [2,5,10,20,50]:
 for fp in [1,2,5]:
  for review in [.5,1,2,5]:
   vals=[fn*s['fn']+fp*s['fp']+review*s['review'] for s in S];cost.append(dict(fn=fn,fp=fp,review=review,costs=vals))
bins=[]
for i in range(10):
 sel=(p>=i/10)&((p<(i+1)/10) if i<9 else (p<=1)); n=int(sel.sum()); k=int(Y[sel].sum());bins.append(dict(lo=i/10,hi=(i+1)/10,n=n,malignant=k,mean=float(p[sel].mean()) if n else None,fraction=k/n if n else None,ci=wilson(k,n)))
ece=sum(bi['n']*abs(bi['mean']-bi['fraction']) for bi in bins if bi['n'])/len(Y)
# Sensor perturbations in training-SD units; not realistic clinical noise.
noise=[]; scale=model.steps[0][1].scale_; base=decision(p,lo,hi)
for sd in [.05,.10,.25,.50]:
 rr=np.random.default_rng(20261202); scores=[]
 for _ in range(100):
  pp=model.predict_proba(X[te]+rr.normal(0,sd,X[te].shape)*scale)[:,1]; dd=decision(pp,lo,hi); m=measure(Y,dd);scores.append([np.mean(dd!=base),m['fn'],m['fp'],m['review']])
 noise.append(dict(sd=sd,mean=np.mean(scores,axis=0).tolist(),p95=np.percentile(scores,95,axis=0).tolist()))
# Compare feature blocks without tuning on held-out data; exploratory.
blocks=[]
for name,cols in [('Mean features',range(10)),('Standard error features',range(10,20)),('Worst features',range(20,30)),('All features',range(30))]:
 cols=list(cols); f=make_pipeline(StandardScaler(),LogisticRegression(C=1,max_iter=5000,random_state=42));f.fit(X[tr][:,cols],y[tr]); q=f.predict_proba(X[te][:,cols])[:,1];blocks.append(dict(name=name,n=len(cols),auc=roc_auc_score(Y,q),brier=brier_score_loss(Y,q),**measure(Y,decision(q,.5,.5))))
# Simulated imperfect review, conditional expectation only.
scenarios=[]
for sens in [0,.5,.75,.9,1]:
 for spec in [.5,.9,1]:
  d=S[2];scenarios.append(dict(review_sensitivity=sens,review_specificity=spec,expected_misses=d['fn']+(1-sens)*d['review_malignant'],expected_false_positives=d['fp']+(1-spec)*d['review_benign']))
# Case-level counterfactual-free explanations, reference and all policy decisions.
with (P/'case_results.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['case','reference_malignant','score','binary_050','binary_020','deferral','validation_binary']);
 for i,(q,t) in enumerate(zip(p,Y)):w.writerow([i+1,int(t),repr(float(q)),*[int(decision(np.array([q]),a,h)[0]) for a,h in bounds]])
# Store split hashes (no original identifiers), data fingerprints, checks and software versions.
checks=dict(rows=len(y),features=X.shape[1],missing=int(np.isnan(X).sum()),nonfinite=int((~np.isfinite(X)).sum()),duplicate_rows=len(X)-len(np.unique(X,axis=0)),class_counts={'malignant':int(y.sum()),'benign':int((y==0).sum())},split_counts=[len(tr),len(va),len(te)],split_malignant=[int(y[q].sum()) for q in [tr,va,te]],split_disjoint=not bool(set(tr)&set(va) or set(tr)&set(te) or set(va)&set(te)),scaler_training_mean_matches=bool(np.allclose(model.steps[0][1].mean_,X[tr].mean(axis=0))),data_sha256=sha(X.astype('<f8').tobytes()+y.astype('<i8').tobytes()),split_sha256=[sha(np.asarray(q,dtype='<i8').tobytes()) for q in [tr,va,te]],versions=dict(python=platform.python_version(),numpy=np.__version__,sklearn=sklearn.__version__,scipy=scipy.__version__))
assert checks['split_disjoint'] and checks['scaler_training_mean_matches'] and checks['nonfinite']==0
# Min/max check in training range: separate warning, not validated OOD detector.
mins=X[tr].min(axis=0);maxs=X[tr].max(axis=0);out=((X[te]<mins)|(X[te]>maxs)).sum(axis=1)
A=dict(checks=checks,policies=S,binary_threshold=b,bootstrap=dict(n=4000,seed=20261202,columns=['miss difference vs 0.50','cost difference vs 0.50','cost difference vs 0.20','cost difference vs tuned binary','ROC AUC'],ci=ci),capacity=capacity,cost=cost,calibration=dict(bins=bins,ece=ece,brier=brier_score_loss(Y,p),prevalence_brier=brier_score_loss(Y,np.full(len(Y),y[tr].mean())),log_loss=log_loss(Y,p),average_precision=average_precision_score(Y,p),prevalence=float(Y.mean())),noise=noise,blocks=blocks,review_scenarios=scenarios,train_min=mins.tolist(),train_max=maxs.tolist(),outside_training_range_cases=int((out>0).sum()),outside_counts=out.tolist(),seed_results=json.loads((P/'results.json').read_text())['exploratory_rows'])
(P/'audit.json').write_text(json.dumps(A,indent=2,allow_nan=False)+'\n');(P/'audit-data.js').write_text('window.AUDIT='+json.dumps(A,separators=(',',':'),allow_nan=False)+';\n')
print('Independent binary threshold:',b,'policies:',[(s['name'],s['fn'],s['fp'],s['review'],s['cost']) for s in S]);print('CIs:',ci);print('Data checks',checks);print('capacity',[(x['cap'],x['lo'],x['hi'],x['validation_reviews'],x['review']) for x in capacity])
