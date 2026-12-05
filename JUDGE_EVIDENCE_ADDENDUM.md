# Cytoguard: additional comparative evidence

This addendum supplements the competition edition; it does not replace the model, website, primary split or video. All new analyses are exploratory because the dataset and original test results have already been examined.

## Why the comparator matters

The 0.50 baseline illustrates the conventional decision rule, but a cost-sensitive binary classifier can also improve missed-label counts. For each of seeds 0–19, independently select the binary threshold on that split's validation records from the same combined threshold grid (.05, .10, .20, .30, .40, .50, .60, .70, .80, .90, .95) using the stated costs (missed malignant label 10, false positive 2). Break ties by fewer missed malignant labels and then lower threshold. Compare with the original validation-selected deferral rule on the corresponding test records, without changing the fitted model. The code and per-seed rows accompany this note. Run `python compare_tuned_binary.py` beside the competition release's `train.py`.

| Outcome (deferral vs independently tuned binary) | Lower | Equal | Higher |
|---|---:|---:|---:|
| Illustrative cost | 15 | 2 | 3 |
| Missed malignant labels | 4 | 16 | 0 |

Mean illustrative cost across overlapping splits was 17.25 for deferral and 21.60 for independently tuned binary. These are descriptive results, not independent replications or a clinically measured economic benefit. The primary test split still ties at 16 units and one missed malignant label for both policies. No new independent external dataset has been evaluated.

## What happens if reviewers make errors?

On the primary split, six cases are deferred, three malignant and three benign. Let s be hypothetical review sensitivity, t review specificity, r the assumed cost per review. Counting the errors that occur after simulated review, expected final cost is `10 + 30*(1-s) + 6*(1-t) + 6*r`. The tuned binary comparator costs 16 units. With r=1 and perfect review, the policies tie; with imperfect review at r=1 the deferral policy has higher expected cost. For example, s=t=.90 gives 19.6 units, not 16. The original benchmark cost measures the automated labels and deferral cost only. It does not count subsequent human mistakes. No human-review performance was measured. The point is to quantify the trade-off rather than claim that deferral always helps.

## Related work and scope

Selective prediction and deferral are established research directions. Cytoguard is a transparent, small-scale teaching/research benchmark of decision-policy trade-offs, not a novel selective-learning algorithm or clinical decision tool. The use of FNA-derived tabular features limits generalisability; the software does not read slides, route patients or replace histology. It does not measure patient outcomes or real workload savings.

- Second opinion needed: communicating uncertainty in medical machine learning. npj Digital Medicine (2020). https://doi.org/10.1038/s41746-020-00367-3
- Incorporating uncertainty in learning to defer algorithms for safe computer-aided diagnosis. Scientific Reports (2022). https://doi.org/10.1038/s41598-022-05725-7
- Enhancing diagnostic accuracy of medical AI systems via selective deferral to clinicians. https://research.google/pubs/enhancing-diagnostic-accuracy-of-medical-ai-systems-via-selective-deferral-to-clinicians/
- NHS England, Clinical guidance for breast cancer screening assessment (updated January 2026). https://www.gov.uk/government/publications/breast-screening-clinical-guidelines-for-screening-management/clinical-guidance-for-breast-cancer-screening-assessment

## Release verification

A fresh extraction of the competition repository ZIP was checked against SHA256SUMS.txt. `python train.py --all-cases`, `python audit.py`, `python package.py`, `python test_browser.py`, and `python test_extended.py` all completed successfully in the local environment. The 114 browser inference scores agreed with Python (maximum absolute difference 2.22e-16); 62 extended checks passed. This is a local clean-directory rerun with the existing installed dependencies, not an external machine or hosted CI run. The 92.46-second MP4 contains H.264 video and AAC audio. Public repository publication, live deployment and hosted video playback remain separate submission checks.

Development disclosure: OpenAI ChatGPT assisted with code, analysis, testing, documentation and demo preparation.
