# Additional evidence: decision-policy controls

The frozen Cytoguard workstation, fitted Wisconsin model, primary split and narrated demonstration are unchanged. These experiments were added after inspecting the original results. None establishes clinical efficacy or novelty of selective prediction.

## Scope of additional experiments

The optional separate-modality experiment is excluded from this release because equality with the official source data could not be verified. No independent external validation of the frozen cytology model is claimed.

## Equal review budget: original Wisconsin split

The conventional rule labels 76 cases low-score, including four malignant references. Deferral identifies three of those four using six review slots. Uniform random allocation of six slots from those 76 would capture 0.316 malignant references on average. The exact hypergeometric probability of capturing at least three is 0.001103. This is a descriptive random-allocation control conditional on the observed pool, not a preregistered significance test or clinical performance estimate. The independently tuned binary baseline remains the more meaningful comparator.

## An explicit statistical alternative

For the same frozen model, compute class-specific split-conformal sets using validation nonconformity scores 1 minus the fitted score assigned to the true class. For class c with n_c calibration rows, use order statistic ceil((n_c+1)(1-alpha)); use threshold 1 if the rank exceeds n_c. Return a single label only for singleton sets; defer empty and two-label sets. The experiment reports all three alpha values, not a test-selected winner.

| Nominal class-wise coverage | Observed overall set coverage | Misses | False positives | Reviews | Cost |
|---|---:|---:|---:|---:|---:|
| 95% | 91.2% | 1 | 1 | 8 | 20 |
| 90% | 81.6% | 0 | 0 | 21 | 21 |
| 80% | 76.3% | 0 | 0 | 27 | 27 |

Coverage here means the true class is included in a prediction set, not the percentage of automatically labelled cases. Under appropriate within-class exchangeability, class-conditional conformal methods provide a repeated-sampling coverage property; they do not guarantee an individual decision, observed coverage on this test set, clinical safety, or validity under distribution shift. Calibration data were reused for this exploratory analysis. Empty sets do not imply a correct prediction. The alternative achieves zero automated misses at the price of far more reviews, with no evidence of perfect eventual diagnosis. See Angelopoulos and Bates, *A Gentle Introduction to Conformal Prediction and Distribution-Free Uncertainty Quantification*, https://arxiv.org/abs/2107.07511.

## Clinical workflow and adoption

The reviewer must acknowledge, inspect and independently resolve the deferred cases; acknowledgement alone cannot establish a correct diagnosis. See WORKFLOW_TEST.md for a bounded usability protocol. No clinician has participated in this study. See the earlier JUDGE_EVIDENCE_ADDENDUM.md for an explicit imperfect-review cost calculation. The evidence supports a research workstation, not a clinical deployment claim.

## Reproduction

From the repository root: `python policy_controls.py`, `python compare_tuned_binary.py`. The original workstation can be reproduced using REPRODUCE.md. These additional controls were executed locally. OpenAI ChatGPT assisted with development, testing and documentation.
