# Cytoguard

A retrospective study of breast cytology classification with a review option. The question is whether a model can avoid some missed malignant labels by deferring cases, and what additional review burden that creates. This is a research prototype, not a clinical tool.

## Run

Open `standalone.html` directly or serve the repository root and open `index.html`. The latter loads the bundled JavaScript files. All 114 archived examples are included in the browser; the full 114-case test score/label set is used to recalculate the benchmark table. To regenerate the model and expose all 114 feature vectors:

```sh
python -m pip install -r requirements.txt
python train.py --all-cases
python -m pip install playwright
python -m playwright install chromium
python test_browser.py
```

The workstation includes all 114 archived test scores in a selectable grid, a comparison of three policies and a reliability diagram. The browser calculates each selected score from the actual feature vector. The test compares scores against Python and checks all three benchmark policies, deferral, the residual missed case and browser errors. In the full test the maximum score difference was 2.22e-16. Always use `--all-cases` for this release; the unflagged command is for the older five-example build. No network is needed to run the bundled interface.

## Method

The Wisconsin Diagnostic Breast Cancer dataset contains 569 records (212 malignant, 357 benign) and 30 numeric features derived from digitised fine-needle aspirates of breast masses. The model does not process raw images. A stratified 60/20/20 split (seed 42) yielded 341 training, 114 validation and 114 test records. StandardScaler and L2-regularised logistic regression (C=1) were fitted on training data only. Malignant is encoded as 1. Validation selected a lower and upper threshold from a fixed grid by minimising an illustrative cost: 10 per missed malignant label, 2 per false positive and 1 per deferred case. Ties favour fewer missed malignant labels and fewer reviews. The chosen thresholds were 0.20 and 0.50. A score below 0.20 receives a lower-score label, a score from 0.20 to below 0.50 is deferred, and a score at least 0.50 receives a higher-score label. A lower binary threshold is included as a comparator because threshold adjustment alone can reduce misses. The scores are not validated clinical probabilities.

## Results

Primary test set: 42 malignant and 72 benign records. All policies use the same model.

| Policy | Missed malignant | False positive | Deferred | Illustrative cost |
|---|---:|---:|---:|---:|
| Binary 0.50 | 4 | 0 | 0 | 40 |
| Binary 0.20 | 1 | 3 | 0 | 16 |
| Defer 0.20 to <0.50 | 1 | 0 | 6 | 16 |

The six deferred cases comprise three malignant and three benign records. The review policy classified 108/114 cases (94.7% coverage); 107 were correct. A lower threshold alone matched the missed-label count and illustrative cost. The review policy avoided assigning a higher-score label to three benign records, but deferred six cases instead. Deferred cases are not counted as correct diagnoses. ROC AUC of the model was 0.9940 and Brier score 0.02392 and descriptive ten-bin expected calibration error 0.02201. These are internal benchmark results.

After examining the original split, a separate exploratory sensitivity analysis repeated the whole training/validation/test procedure for seeds 0 through 19, selecting thresholds afresh without using each split's test labels. Missed malignant labels decreased in 9 splits and were unchanged in 11 compared with the 0.50 baseline. Illustrative cost was lower in 8, higher in 9 and equal in 3. Compared with the lower binary threshold, cost was lower in 15, higher in 3 and equal in 2. Review counts ranged from 0 to 19. The rows are in `results.json` (seed, lower threshold, upper threshold, baseline misses, review-policy misses, review count, baseline cost, lower-threshold cost, review-policy cost). Splits overlap and are not independent replications; no statistical significance or external validity is claimed.

## Intended use and risks

The intended audience is researchers and students investigating classifier deferral. The interface uses only archived benchmark examples and cannot accept live patient inputs. In case 017 a malignant record is deferred; in case 066 a malignant record is assigned a lower-score label. That remaining error matters. Misuse could lead to false reassurance, anxiety, unnecessary follow-up or delays. Real cytology decisions require professional assessment. Deferral does not guarantee a correct review outcome. This historical dataset has no demographic subgroup information, contemporary multi-site validation or clinical workflow measurements. The illustrative costs are not estimates of actual clinical harm or expenditure. Feature contributions describe the fitted model's log-odds, not causal biology. Before considering clinical use, independent multi-site validation, calibration, subgroup assessment and a prospective study of review workload and outcomes would be needed.

## Attribution

Wolberg, W., Mangasarian, O. and Street, N. (1993). Breast Cancer Wisconsin (Diagnostic) [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5DW2B. Licensed CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). The dataset is accessed through scikit-learn's `load_breast_cancer`; original identifiers are omitted. The exported browser payload contains derived scores, reference labels, selected feature vectors and fitted coefficients. NumPy and scikit-learn are used for the numerical work and model fitting.

Development disclosure: OpenAI ChatGPT assisted with implementation, evaluation, testing, documentation and demo preparation. No external pretrained model or private patient data were used.

The reliability diagram bins model scores into ten equal-width intervals and plots mean score versus observed malignant fraction. Empty bins are omitted; ECE weights absolute differences by bin count. No post-hoc calibration was fitted; small bins make the descriptive estimate unstable. The matrix uses the archived score and reference for each of 114 cases. All 114 cases have feature vectors for live inference.

## Competition revision

Start with [JUDGE_START.md](JUDGE_START.md). See [MODEL_CARD.md](MODEL_CARD.md) for clinical scope and safety, [REPRODUCE.md](REPRODUCE.md) for exact commands, [SOURCES.md](SOURCES.md) for the evidence base, and [audit.json](audit.json) for the expanded exploratory analyses. All 114 feature vectors are shipped; run `python train.py --all-cases` to regenerate them. The separate `audit.py` produces the validation-selected binary threshold, conditional bootstrap intervals, cost and capacity scenarios, calibration bins, noise perturbations and feature-group ablations. It does not choose a new final model based on the already-viewed test set. Run `python package.py` to regenerate the standalone file.

The local extended browser checks cover exports, simulated acknowledgements, exact boundaries, invalid vectors, 114 scores, cost scenarios, and layout. No external requests are made by the static inference path. Clinical context: NHS England breast screening assessment (2026) does not rely on cytology alone; this is a research tool, not a stand-alone diagnostic device. See the model card for limitations.

The demo uses synthetic narration.

## Additional evidence

See [EVIDENCE.md](EVIDENCE.md) for the equal-review-budget control and conformal comparison. An optional separate-modality experiment was excluded because source-data equality could not be verified. No external validation of the original model is claimed. [WORKFLOW_TEST.md](WORKFLOW_TEST.md) is a proposed, unconducted usability protocol. [TECHNICAL_DEFENCE.md](TECHNICAL_DEFENCE.md) is the entrant’s review guide.
