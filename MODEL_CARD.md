# Cytoguard model card

## Intended use
Retrospective educational evaluation of selective classification using archived tabular nuclear morphology features. Intended readers: researchers, biomedical students and technical evaluators. A possible future application is a supplementary review research tool for trained pathology readers; no such deployment has been evaluated. Not for patient decisions, screening, image interpretation, treatment, referral or reassurance.

NHS England breast-screening assessment guidance (updated 22 January 2026) uses imaging, clinical examination and histological sampling when indicated. Fine-needle aspiration cytology may supplement core biopsy, with exceptional circumstances where core biopsy is not possible. Cytoguard must never replace this pathway. https://www.gov.uk/government/publications/breast-screening-clinical-guidelines-for-screening-management/clinical-guidance-for-breast-cancer-screening-assessment

## Data and model
UCI WDBC (1993), 569 archived breast-mass records, 30 derived numeric features, 212 malignant and 357 benign. No images, identifiers or new patients. Source: https://doi.org/10.24432/C5DW2B (CC BY 4.0). Historical population and specimen acquisition do not establish current relevance. Age, ethnicity and other subgroup metadata not supplied in this benchmark, so equity cannot be assessed. Reference labels are dataset labels, not newly verified clinical diagnoses.

341 train, 114 validation, 114 test, stratified seed 42. Training-only scaling and L2 logistic regression C=1. Fixed logistic sigmoid; not an LLM or a neural image classifier. Decision lower label below 0.20, defer from 0.20 inclusive to 0.50 exclusive, higher label at 0.50 or above. Thresholds selected by assumed cost on validation, and an independently optimized binary rule also selects 0.20. No post-hoc calibration. See train.py, audit.py and audit.json.

## Evaluation boundary
The original test data were examined before enhancements. The additional bootstrap, scenarios, repeated splits, feature-group models and perturbations are exploratory; no new external holdout. Report differences in missed labels per malignant reference record, not patient harm or reduction in mortality. Deferral is a third outcome and is not counted as correct. Six cases are deferred, including three malignant and three benign; one malignant reference remains incorrectly assigned a lower score. The lower binary rule ties on assumed cost. Review costs are arbitrary. No clinical cost, time-saving, human accuracy or capacity measured. The 10-feature worst-feature model performs better on the observed test split; this does not justify replacing the model using test results.

## Safety register
| Hazard | Consequence | Existing control | Residual limitation |
|---|---|---|---|
| Low score despite malignant reference | False reassurance | Case 066 visible; research-only labels | Model can still miss a malignant record |
| Higher score for benign reference | Anxiety or unnecessary investigation | Compare policies explicitly | No outcome data |
| Deferred review not completed | Delay | Session-only acknowledgment; queue shows remaining | No live routing, escalation or scheduling |
| Human reviewer incorrect | Miss or unnecessary follow-up | Simulated sensitivity and specificity scenarios | Real reader performance unknown |
| New population or acquisition method | Shift in model performance | Range warning based on training min/max | Not a validated shift detector |
| Missing or non-finite feature | Invalid inference | Reject nonnumeric/nonfinite/wrong length vectors | Not a clinical input-validation system |
| Label leakage or duplicate rows | Inflated evaluation | Disjoint split, exact duplicate check, training-only scaler audit | No patient linkage or site metadata |
| Automation bias | Reader defers to software | Reference reveal separated; terms labeled noncausal | No clinician usability testing |
| Data disclosure | Privacy loss | Public benchmark only; no patient-upload or telemetry | Future deployment needs formal governance |
| Assumed cost misread as currency | Misleading efficiency claim | Scenario units and no currency label | Costs and workload not measured |

## Further validation plan
Prespecify acceptable missed-label rates and review capacity with clinicians before new data. Collect a separate, contemporary multi-site dataset with permitted demographic and acquisition metadata. Use patient-level grouping, test calibration and subgroup performance with uncertainty intervals, then compare with a simpler fixed-threshold policy. Conduct a blinded reader study with and without support; track review time, errors and workload. Only after governance, clinical safety, and regulatory assessment could a live integration be considered. No clinician endorsement, medical device clearance or patient outcome improvement is claimed.

## Development
OpenAI ChatGPT assisted implementation, evaluation, testing, documentation and synthetic narration. No external model is used in inference.
