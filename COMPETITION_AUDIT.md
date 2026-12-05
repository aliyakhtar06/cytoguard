# Cytoguard competition audit: 100 evidence-backed checks and upgrades

This is a release ledger, not a promise of a prize. `Added` means the competition revision introduced or materially expanded the item; `Retained` means an earlier working feature was checked and kept. Documentation controls are distinct from implemented functionality. Clinical studies, actual human outcomes, public hosting and final entry are not counted as completed technical achievements.

| # | Competitive distinction | Status | Evidence / why a judge should care |
|---:|---|---|---|
| 1 | Narrow the intended use to retrospective supplementary review research | Added | MODEL_CARD.md; a defined target rather than a generic healthcare chatbot |
| 2 | Ground scope in current NHS breast-assessment guidance | Added | MODEL_CARD.md, SOURCES.md and methods section; FNAC is not a stand-alone diagnostic pathway |
| 3 | Name the initial audience (researchers and biomedical students) | Retained | README.md; no invented clinician deployment |
| 4 | State the counterfactual use case: binary labelling versus review | Retained | README.md; same classifier compared under multiple decisions |
| 5 | Specify where a specialist would review and document discrepancies | Added | Model card and methods handover proposal; proposed, not tested integration |
| 6 | Separate sampled-mass cytology from population screening | Added | MODEL_CARD.md; avoids an unjustified screening claim |
| 7 | State what the model cannot process (raw slides) | Retained | README and methods; avoids claiming imaging AI |
| 8 | Name the exact errors that could harm people | Retained | MODEL_CARD.md hazard register; false reassurance, anxiety and delay |
| 9 | Distinguish simulated review from actual clinical decisions | Added | Queue UI and model card; acknowledgments have no clinical effect |
| 10 | Define new-data/reader-study prerequisites before deployment | Added | MODEL_CARD.md; a testable path beyond the hackathon |
| 11 | Use a real, attributed public biomedical benchmark | Retained | UCI WDBC DOI and CC BY 4.0; SOURCES.md |
| 12 | Fingerprint the exact numerical source dataset | Added | audit.json checks.data_sha256; detects data drift during reproduction |
| 13 | Verify exact feature-row duplicates | Added | audit.py; zero duplicates found, not proof of patient independence |
| 14 | Audit missing feature values | Added | audit.json; zero missing values found |
| 15 | Audit non-finite values | Added | audit.json; zero non-finite values found |
| 16 | Report the label encoding and reference counts | Retained | train.py and README; malignant=1, benign=0 |
| 17 | Keep validation separate from held-out testing | Retained | train.py; 341/114/114 records |
| 18 | Explicitly verify disjoint split indices | Added | audit.json checks.split_disjoint; check rather than assumption |
| 19 | Verify training-only feature scaling against training means | Added | audit.json checks.scaler_training_mean_matches |
| 20 | Export split fingerprints and class counts | Added | audit.json checks.split_sha256 and split_malignant; reproducible sampling |
| 21 | Prefer a transparent fitted model over an opaque LLM classifier | Retained | train.py; standardised L2 logistic regression |
| 22 | Bundle fitted weights, means, scales and intercept | Retained | model.js; actual client-side inference |
| 23 | Provide all 114 archived feature vectors, not five showcase examples | Added | model.js and test_extended.py; no selected-case-only demo |
| 24 | Recalculate every one of the 114 scores in the browser | Added | test_browser.py, test_extended.py; max absolute difference 2.22e-16 |
| 25 | Test exact inclusive/exclusive boundary semantics | Added | test_extended.py; 0.20 defers and 0.50 labels higher |
| 26 | Reject wrong-sized or non-array vectors | Added | app.js; negative-input checks |
| 27 | Reject non-finite and nonnumeric vectors | Added | app.js and test_extended.py; NaN/Infinity/string checks |
| 28 | Reject invalid scaler denominators | Added | app.js; explicit finite positive scale validation |
| 29 | Warn about feature values beyond training min/max | Added | enhancements.js and audit.json; four test records, not a validated OOD detector |
| 30 | Print intercept and total log-odds for a selected case | Added | case inspector; traceable mathematical calculation |
| 31 | Use the same model and test set for every primary policy | Retained | train.py, audit.json, comparison UI |
| 32 | Keep the conventional 0.50 baseline | Retained | results.json; establishes a concrete comparator |
| 33 | Keep a simpler 0.20 binary baseline | Retained | comparison UI; prevents misleading deferral-only claim |
| 34 | Independently select the binary threshold on validation | Added | audit.py binary(); selects 0.20, matching the lower baseline |
| 35 | Freeze the original review rule while inspecting costs | Added | cost controls use fixed results; no test-set threshold optimization |
| 36 | State missed-label rate per 100 malignant records | Added | dynamic ledger; class-specific denominator avoids misleading percentage |
| 37 | State review workload per 100 total records | Added | dynamic ledger; workload comparable across policies |
| 38 | Show coverage instead of counting abstentions as correct | Added | UI coverage; 108/114 automated |
| 39 | Report selective accuracy with its denominator | Added | interval table; 107/108, not accuracy on all records |
| 40 | Provide decision-by-reference counts for both classes | Added | reference-matrix table; complete accounting of all records |
| 41 | Report baseline malignant misses with a Wilson interval | Added | audit.json; uncertainty with small malignant sample |
| 42 | Report the deferral missed-label Wilson interval | Added | audit.json; 1/42 still has wide uncertainty |
| 43 | Report review-count Wilson intervals | Added | interval table; review burden is not a fixed population guarantee |
| 44 | Run 4,000 paired class-stratified bootstrap resamples | Added | audit.py; fixed model and policies, seed 20261202 |
| 45 | Report uncertainty in missed-label difference | Added | bootstrap CI -7 to 0 versus 0.50 |
| 46 | Report uncertainty in cost difference versus 0.50 | Added | bootstrap CI -58 to 2; does not establish superiority |
| 47 | Report cost uncertainty versus the tuned binary comparator | Added | bootstrap CI -5 to 5; no proven advantage |
| 48 | Report conditional ROC AUC interval | Added | bootstrap CI 0.981 to 1.000; conditional on fitted model |
| 49 | Keep all 20 repeated-split outcomes instead of reporting best run | Retained | results.json; original exploratory reruns |
| 50 | Display per-seed cost changes with both positive and negative bars | Added | seed-plot and table; failures not hidden |
| 51 | Add average precision to complement ROC AUC | Added | audit.json; 0.992 in the observed class mixture |
| 52 | Add log loss to inspect probability errors | Added | audit.json; 0.0861 |
| 53 | Compare Brier score with a training-prevalence-only forecast | Added | audit.json; 0.0239 versus 0.2327 |
| 54 | Show descriptive ten-bin ECE without claiming clinical calibration | Retained | app.js; ECE 0.0220 |
| 55 | Report every calibration bin including empty bins | Added | calibration-bins table; avoids concealment of sparse regions |
| 56 | Show bin counts, malignant counts and uncertainty | Added | calibration-bins; Wilson intervals for observed fractions |
| 57 | Stress-test perturbations at four amplitudes | Added | audit.py; 100 simulated perturbations each, training-SD units |
| 58 | Measure decision instability under feature perturbations | Added | noise-table; decision changes rise as perturbation increases |
| 59 | Evaluate mean, error and worst feature groups independently | Added | block-table; separates information in 3 morphology summaries |
| 60 | Preserve the original model despite a better exploratory block | Added | model card; worst-feature-only model is not selected using test outcomes |
| 61 | Make the assumed loss function explicit | Retained | cost 10 miss, 2 false positive, 1 review; not money |
| 62 | Export 60 alternative cost scenarios | Added | audit.json cost grid; tests sensitivity to arbitrary weights |
| 63 | Make miss, false-positive and review weights editable | Added | workload controls; live calculations using fixed decisions |
| 64 | Show ties rather than declaring a winner automatically | Added | cost-note; both alternatives equal 16 under initial weights |
| 65 | Show counterexample when review costs rise | Added | test_extended.py: review cost 3 favours binary 0.20 |
| 66 | Select capacity-constrained policies on validation only | Added | audit.py choose(); avoids tuning using observed test workload |
| 67 | Report nine capacity scenarios including zero review | Added | audit.json capacity; interpretable operational trade-offs |
| 68 | Expose validation-to-test cap mismatch | Added | capacity control; 5% validation cap yields 5.3% test reviews |
| 69 | Simulate imperfect human-review sensitivity | Added | review-sensitivity selector and scenarios; no assumed perfect clinician |
| 70 | Simulate imperfect human-review specificity | Added | review-specificity selector and 15 scenario combinations |
| 71 | Provide a real six-case review queue | Added | enhancements.js; derived from actual model decisions |
| 72 | Permit per-case review acknowledgment without diagnosis | Added | queue button, case inspector and audit export |
| 73 | Prevent repeated acknowledgements | Added | Set-based queue state; verified in browser test |
| 74 | Keep benchmark unchanged after acknowledging review | Added | test_extended.py; separation of simulated workflow and evidence |
| 75 | Allow reset of session-only queue state | Added | queue-reset; no persistent patient records |
| 76 | Export machine-readable case evidence | Added | JSON case audit with model version, score, threshold, terms and status |
| 77 | Export the entire benchmark with case IDs and decisions | Added | browser CSV and case_results.csv; 114 rows verified |
| 78 | Separate reference reveal from inference | Retained | case selector and reveal control; not a blinded clinician study |
| 79 | Show the residual malignant miss explicitly | Retained | case 066, score 0.0514; no selective presentation of successes |
| 80 | Prevent stale reference or export when selecting another case | Added | test_extended.py; guards against mismatched case evidence |
| 81 | Preserve the dual-pane clinical-style workstation | Retained | index.html; inspect while keeping metrics accessible |
| 82 | Make tile filtering and case selection operational | Added | grid-filter, inspect-selected; highlight actual reviews or errors |
| 83 | Show signed contribution bars, not causal explanations | Added | enhancements.js; magnitude and direction for top features |
| 84 | Allow inspection of all 30 values, z-scores and terms | Added | all-factors; judge can inspect exact inputs |
| 85 | Align score markers and numeric ticks at real thresholds | Added | CSS and extended alignment test; no misleading score scale |
| 86 | Make case grid status understandable without colour | Retained | text symbols, aria labels and legend |
| 87 | Verify layout at four viewport widths | Added | 390, 768, 1024 and 1440 px; no page-level horizontal overflow |
| 88 | Preserve keyboard controls and visible focus | Retained | native buttons/selects and CSS focus-visible |
| 89 | Provide skip link and semantic table headings | Added | index.html, makeTable; aids navigation and screen readers |
| 90 | Verify offline execution and no external network calls | Added | test_extended.py; no paid inference service or API key needed |
| 91 | Pin numerical and browser-test dependency versions | Added | requirements*.txt; exact Python version in REPRODUCE.md |
| 92 | Provide deterministic one-command-per-stage reproduction | Added | REPRODUCE.md and package.py; no hidden notebook state |
| 93 | Publish local automated test evidence, not an invented CI badge | Added | test_report.json; 62 named checks plus original integration test |
| 94 | Produce artifact checksums for archive integrity | Added | SHA256SUMS.txt; independently verify downloaded source |
| 95 | Provide a single-file offline fallback | Retained | standalone.html; bundled scripts, no installation for judge |
| 96 | Provide a focused judge walkthrough and criterion mapping | Added | JUDGE_START.md; each official 25% judging dimension covered |
| 97 | Create a clinical hazard register and deployment boundary | Added | MODEL_CARD.md; explicit controls and residual risks |
| 98 | Document the research limitations and authentic source trail | Added | SOURCES.md and MODEL_CARD.md; UCI, NHS and TRIPOD+AI plus comparable winner recaps |
| 99 | Replace screenshot slideshow with continuous operating video | Added | Narrated MP4; actual policy switching, case inference and cost interaction |
| 100 | Make the spoken demo understandable with captions and transcript | Added | MP4, DEMO_CAPTIONS.srt, DEMO_SCRIPT.txt; synthetic narration disclosed |

## Outstanding external gates (not counted as implemented)

- Entrant must personally understand the project, check the current official rules and make any required declarations.
- Publish the complete matching source in the GitHub repository and verify the public website. At audit time the remote branch contained only the initial README. A local ZIP is not a published repository.
- Upload the narrated video to an accessible public/unlisted host, check playback, add the links to the Devpost entry, and personally submit before the official deadline.
- No external clinical validation, specialist endorsement, clinical integration, demographic fairness assessment or clinical utility is claimed. These are research prerequisites, not features that can honestly be completed using this dataset alone.
