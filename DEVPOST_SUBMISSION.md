# Cytoguard | Devpost draft

**Tagline:** A breast cytology classifier with a review option, evaluated against two binary decision policies.

**Built with:** Python, NumPy, scikit-learn, HTML, CSS, JavaScript, Playwright

**Repository:** https://github.com/aliyakhtar06/cytoguard

**Demo video:** [Add your uploaded video link.]

## Inspiration

A model can assign a binary label even when its score falls close to a decision threshold. In breast cytology, a missed malignant label and an unnecessary referral have different consequences. Cytoguard tests a simple alternative: defer selected cases instead of forcing a label. The project is a retrospective research experiment. NHS England guidance uses cytology only in a supplementary role in most breast-assessment settings; this prototype does not replace clinical examination, imaging or histology.

## What it does and how it was built

The prototype uses 569 records from the public Wisconsin Diagnostic Breast Cancer dataset. Each record has 30 numeric features extracted from digitised fine-needle aspirates. Standardisation and logistic regression were fitted on 341 training records. A further 114 records were used to select a review interval by minimising an assumed cost of 10 for a missed malignant label, 2 for a false positive and 1 for review. The final 114 records were held out. The browser calculates a score from the archived feature vector, applies the selected policy and displays the largest feature contributions to the model's log-odds. It can be run offline and does not accept patient uploads.

## Evaluation

At the conventional 0.50 threshold, four of 42 malignant test records were missed. At a lower binary threshold of 0.20, one was missed and three benign records received a higher-score label. Deferring scores from 0.20 to below 0.50 left one missed malignant label, no false positives and six deferred cases (three malignant, three benign). Both alternatives had an illustrative cost of 16, compared with 40 for the conventional threshold. The model's ROC AUC was 0.994, Brier score was 0.0239 and descriptive ten-bin expected calibration error was 0.0220. No post-hoc calibrator was fitted. The interactive grid compares all 114 held-out cases and can recompute every score from its 30-feature vector. A simulated review queue produces a case-level audit without changing any reference label or benchmark outcome. Review-policy coverage was 94.7%. The lower-threshold comparator matters: deferral changed the kind of error and workload rather than uniquely improving missed-label counts.

An exploratory analysis across 20 different stratified splits repeated fitting and validation threshold selection. Compared with the 0.50 baseline, missed malignant labels decreased in nine splits and were unchanged in eleven. Assumed cost decreased in eight, increased in nine and tied in three. The overlapping splits are not independent validation. An independently validation-selected binary threshold was also 0.20. In 4,000 paired, class-stratified bootstrap resamples the 95% percentile interval for the difference in missed labels versus 0.50 was -7 to 0, and the cost difference versus the tuned binary rule was -5 to 5. These intervals condition on the fitted model and selected policies. A 5% validation review cap produced 6/114 (5.3%) test reviews. Increasing the assumed review cost makes the tuned binary rule preferable. Noise simulations and feature-block ablations are included; the worst-feature-only model performed better on this test split but is not selected post hoc. All these additional analyses are exploratory. Browser integration tests matched all 114 feature-vector scores to the Python model (maximum absolute error 2.22e-16).

Additional exploratory controls: across 20 overlapping Wisconsin splits, deferral had lower assumed cost than a separately validation-tuned binary policy in 15, equal cost in two and higher cost in three. A six-slot random-review control and class-specific conformal comparison are documented in EVIDENCE.md. No clinician feedback or real workflow performance has been measured.

## Who benefits and who could be harmed?

Researchers and students can examine the trade-off between a missed label, a false positive and additional review. The remaining missed malignant case is shown in the demo. If someone treated the software as a diagnostic tool, a low score could cause false reassurance, a high score could cause anxiety and deferral could delay care. A review acknowledgement is not a diagnosis or completed clinical review. The tool is restricted to archived examples and is not for patient decisions. Human review is not assumed to be correct.

## What would be done with another month?

The priority would be a prespecified evaluation on a separate, contemporary dataset, followed by calibration and subgroup analysis where metadata permit. Clinical specialists would need to assess actual review workload and the consequences of errors before a deployment study. The current costs are illustrative and the historical benchmark cannot establish clinical benefit.

## Sources and development disclosure

Dataset: Wolberg, Mangasarian and Street (1993), UCI Wisconsin Diagnostic Breast Cancer, https://doi.org/10.24432/C5DW2B, CC BY 4.0. Accessed through scikit-learn. Development: OpenAI ChatGPT assisted coding, evaluation, testing, documentation and demo preparation. The video uses synthetic narration. No private patient data or pretrained external model was used.
