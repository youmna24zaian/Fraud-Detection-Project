# Model Development and Evaluation

## 1. Modeling objective and target

The objective was to develop and compare baseline classifiers for the four classes represented in the explicitly labeled portion of the EDA sample.

The target is the explicit \`label\` column. No target labels were inferred from folder names or filenames. The labeled modeling population contains 8,502 rows across four source groups:

| Class | Labeled sample rows | Original source-file count |
|---|---:|---:|
| normal | 5,000 | 1 |
| Exploiting-FTP | 1,357 | 1 |
| fuzzing | 1,176 | 1 |
| MITM-ARP-Spoofing | 969 | 1 |
| **Total** | **8,502** | **4** |

Label provenance has not been independently verified.

## 2. Source traceability and feature screening

Source metadata was retained for auditability and excluded from candidate model inputs. The documented screening also excluded target/metadata fields and selected identifier, time/sequence, endpoint, and topology-related fields pending justification.

| Feature-screen result | Count |
|---|---:|
| Eligible numeric features | 10 |
| Eligible categorical features | 15 |
| Excluded columns | 36 |

A methodological limitation must remain explicit: feature eligibility statistics were computed on the complete labeled sample before the train/test split. Although the screening was not target-based, the held-out partition influenced those unsupervised eligibility decisions.

Within the scikit-learn pipelines, imputers, encoders, and scalers were fitted using training data only and then applied to the test data. This does not remove the earlier full-sample feature-screening limitation.

## 3. Train/test design

| Partition | Rows | Share |
|---|---:|---:|
| Training | 6,801 | 80% |
| Test | 1,701 | 20% |
| Total | 8,502 | 100% |

The split was stratified and random at the row level, with \`random_state=42\`.

Each class is represented by only one original source file. Consequently, the available labeled structure did not support a class-complete source-group-aware holdout. The same four source groups appear in both partitions. The test observations are therefore not independent captures.

## 4. Baseline classifiers

Four baseline classifiers were fitted:

- Logistic Regression
- Decision Tree
- Random Forest
- Extra Trees

The comparison used Accuracy, Balanced Accuracy, Macro F1, and Weighted F1. Macro F1 was the primary ranking metric, with Balanced Accuracy used as a secondary ordering metric.

## 5. Baseline comparison

| Model | Accuracy | Balanced Accuracy | Macro F1 | Weighted F1 |
|---|---:|---:|---:|---:|
| Decision Tree | 98.2363% | 98.7527% | **97.9071%** | 98.2675% |
| Random Forest | 98.1188% | 98.0426% | 97.8452% | 98.1277% |
| Logistic Regression | 97.2957% | 97.4484% | 96.8676% | 97.3348% |
| Extra Trees | 97.2369% | 97.5193% | 96.8228% | 97.2818% |

Decision Tree ranked first by Macro F1 (0.979071). Random Forest was close (0.978452). This ranking applies only to the saved exploratory holdout.

## 6. Decision Tree per-class results

| Class | Precision | Recall | F1 | Support |
|---|---:|---:|---:|---:|
| Exploiting-FTP | 1.0000 | 0.9816 | 0.9907 | 272 |
| MITM-ARP-Spoofing | 0.9898 | 1.0000 | 0.9949 | 194 |
| fuzzing | 0.8996 | 0.9915 | 0.9433 | 235 |
| normal | 0.9980 | 0.9770 | 0.9874 | 1,000 |

The lowest Decision Tree class-level F1 was observed for fuzzing (0.9433). Per-class values are important because aggregate scores can conceal class-specific weaknesses.

## 7. Decision Tree confusion matrix and errors

Rows represent actual classes and columns represent predicted classes. Class order: Exploiting-FTP, MITM-ARP-Spoofing, fuzzing, normal.

| Actual \ Predicted | Exploiting-FTP | MITM-ARP-Spoofing | fuzzing | normal |
|---|---:|---:|---:|---:|
| Exploiting-FTP | 267 | 0 | 5 | 0 |
| MITM-ARP-Spoofing | 0 | 194 | 0 | 0 |
| fuzzing | 0 | 0 | 233 | 2 |
| normal | 0 | 2 | 21 | 977 |

The model made 30 errors out of 1,701 observations (1.7637%):

| Actual class | Predicted class | Errors |
|---|---|---:|
| normal | fuzzing | 21 |
| Exploiting-FTP | fuzzing | 5 |
| fuzzing | normal | 2 |
| normal | MITM-ARP-Spoofing | 2 |
| **Total** | | **30** |

The largest observed error pattern was normal traffic classified as fuzzing. This describes the current test partition only.

## 8. Step 6 evaluation controls

Step 6 recalculated metrics from saved actual/predicted labels and verified:
- The four expected models were present.
- Every model had 1,701 predictions.
- The ordered source-path and actual-label sequence was identical across models.
- Recalculated Accuracy, Balanced Accuracy, Macro F1, and Weighted F1 matched Step 5 within an absolute tolerance of 1e-10.
- Per-class metrics and confusion matrices were generated for all four models.
- The three principal Step 5 input artifacts were unchanged after Step 6 report generation.

The recorded run passed all six final validation checks. This is an internal artifact-consistency check, not a new independent experiment.

## 9. Probability-based metrics

ROC-AUC and PR-AUC were not calculated. The saved Step 5 prediction artifact contains predicted class labels, not per-class probability scores for every model. Probability metrics must not be fabricated or inferred from hard class predictions.

## 10. Model artifact

The serialized baseline pipeline was recorded at:

\`05_Model_Development/Saved_Models/best_network_ids_baseline.joblib\`

The exact repository-relative location should be checked against the current report tree before attempting to load it. Do not assume a model file is present in a checkout unless it is actually included.

## 11. Correct interpretation

The defensible statement is:

> Four baseline classifiers were compared on the same 1,701-row stratified random test partition. Decision Tree ranked first by Macro F1. These are exploratory within-dataset results; independent-capture generalization has not been established.

The results do not establish performance on unseen capture files, unseen networks, different collection environments, or production traffic.
