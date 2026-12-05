# Technical defence: practise before submission

Close this file and answer each question aloud before checking the answer. Use case 017 and 066 in the browser. This is a personal understanding check, not a completed assessment.

1. What is the input? Thirty numeric measurements of nuclear shape/size/texture from digitised fine-needle aspirates, not slide images. The software cannot take a new patient.
2. What does logistic regression do? It standardises each measurement using training means and SDs, sums the weighted features plus intercept, then maps log-odds to a score using the sigmoid. A coefficient is not a causal effect.
3. Why three splits? Fit weights on 341, choose threshold(s) on 114, evaluate on 114 held-out rows. Later experiments reused those data and are exploratory.
4. Why 0.20 and 0.50? Validation grid search with assumed costs 10/2/1. Below 0.20 lower-score label; from 0.20 to below 0.50 review; 0.50 or higher higher-score label. Not a clinical threshold.
5. Why compare tuned binary? Lowering the threshold alone gets one miss, three false positives and cost 16; deferral gets one miss, zero false positives, six reviews, also cost 16. No unique reduction in misses versus tuned binary.
6. What is the worst case? Case 066 still gets a low score despite malignant reference. Case 017 is deferred, not diagnosed. A reviewer could make mistakes.
7. Is there external validation? No. An optional second-dataset experiment was excluded because its original source data could not be verified. The frozen cytology model still needs an independent compatible cohort.
8. How do conformal sets differ? They use calibration residuals to form candidate label sets; non-singletons go to review. At nominal 90% coverage, the observed coverage is 81.6% and 21 cases are reviewed; zero automated misses is not zero eventual misses.
9. What about clinical costs? All units are assumed. With 90% sensitivity and specificity for a simulated reviewer and cost 1 per review, expected cost is 19.6 on the original deferral split, higher than binary cost 16.
10. Where is the implementation? train.py fits; app.js evaluates scores and thresholds; enhancements.js controls simulations; audit.py runs internal checks; compare_tuned_binary.py and policy_controls.py add exploratory evidence. No network or generative model in the decision loop. Development assistance is disclosed.
11. What is genuinely original? A transparent interactive comparison of decision policies, audit/export and explicit workload trade-offs in a bounded research demo. Neither the dataset nor selective prediction is new.
12. What remains? A compatible, independent contemporary FNA cohort, prespecified analysis, specialist feedback and real review workload. No measured clinical adoption or impact yet.
