# Judge start: a 90-second technical inspection

1. Open index.html on the live static site (once hosted) or standalone.html locally. No install, sign-in or API key.
2. At the benchmark select binary 0.50, binary 0.20 and deferral. Inspect the missed, false-positive and deferred counts. Highlight deferred cases. Read the same model and same test set throughout.
3. Select case 017, inspect it, run inference and reveal the reference. Acknowledge the simulated review. Notice that the review queue count changes, but the research result does not.
4. Inspect case 066. The malignant reference is missed by every primary policy. This is a known failure, not hidden.
5. Go to review capacity and costs. Set review cost to 3; the lower binary threshold becomes cheaper. Set the cap to 5% and observe six test reviews. Change review sensitivity: the hypothetical missed count changes.
6. For evidence, read audit.json, case_results.csv, test_report.json, MODEL_CARD.md and REPRODUCE.md. Download the benchmark CSV or a case JSON directly from the interface. No patient upload.

## Competition alignment

- Technical depth: train-only scaling, a fitted logistic model, explicit selective rule, actual browser inference, review simulation, feature contributions and robustness analysis.
- Rigor and reproducibility: held-out split, validation-selected policies, explicit costs, seed list, split/data fingerprints, bootstrap, test evidence, rerunnable source. Acknowledged exploratory use of viewed test data.
- Clinical relevance and honesty: restricted research scope, reference-label denominators, known failure, imperfect-review scenarios, NHS pathway and missing metadata.
- Demo quality: continuous screen recording with real changes in first minute, captions, synthetic narration; no install for web demo after hosting.

Official judging criteria: https://ai-for-medicine.devpost.com/ . Ties favour stronger held-out evaluation according to the rules. See https://ai-for-medicine.devpost.com/rules .

Additional evidence: EVIDENCE.md (random review, conformal control), TECHNICAL_DEFENCE.md, WORKFLOW_TEST.md. The core demo is unchanged.
