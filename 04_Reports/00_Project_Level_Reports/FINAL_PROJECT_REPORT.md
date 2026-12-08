# Network IDS — Final Project Report & Dashboard Handoff

## 1. Executive summary

The project completed an exploratory Network Intrusion Detection workflow covering source inventory, data-quality assessment, sample-based EDA, feature-readiness assessment, baseline model development, and evaluation of four classifiers. Step 7 packages the verified findings into an offline interactive analytics dashboard and this handoff report.

The dashboard is an analytical reporting interface. It is **not** a live packet monitor, real-time IDS, or deployed detection service.

## 2. Dataset overview (Step 1)

- 21 CSV files containing **4,543,916 rows** in total.
- Total CSV size reported by the notebook: **2,041.63 MB**.
- 1 Benign CSV: 1,259,470 rows.
- 20 Malicious-category CSVs: 3,284,446 rows.
- Two PCAP files were identified separately; they were not part of the CSV row audit.
- Individual CSVs contain 59–61 columns. Their schemas are not fully identical.
- The notebook found that shared column order was consistent for shared columns, but some files have missing or additional fields.

The folder/category names are source metadata. They are not treated as verified target labels.

## 3. Data preparation and quality (Step 2)

The audit processed all 21 CSV files successfully:
- Total rows audited: **4,543,916**.
- Audit errors: **0**.
- Label-read errors: **0**.
- Missing cells: **108,561,142**, or **39.5237%** of audited cells.
- 878 column/file combinations contained at least one missing value.
- 210 column/file combinations were entirely missing.
- 115 column/file combinations were flagged for mixed inferred data types.
- Duplicate rows detected within processed chunks: **0**.

**Important scope limitation:** duplicate checking was performed within individual chunks only. It does not rule out duplicates across chunks or across files. The notebook did not remove rows, impute values, modify raw data, or infer labels from folders. Two PCAP files were excluded from the CSV audit.

## 4. Exploratory data analysis (Step 3)

- All 21 CSV files were sampled successfully.
- Total rows read during sampling: **4,543,916**.
- Combined EDA sample: **47,336 rows × 66 columns**.
- Four files contain an explicit `label` column; 17 do not.
- Explicitly observed labels in the sampled labeled files:
  - `normal`: 5,000
  - `Exploiting-FTP`: 1,357
  - `fuzzing`: 1,176
  - `MITM-ARP-Spoofing`: 969

The EDA notebook did not create labels from folder names and did not modify raw data. Sample-based statistics and plots describe the bounded sample, not necessarily every row in the full dataset.

## 5. Feature engineering and selection assessment (Step 4)

This phase is a **feature-readiness assessment**, not a completed transformation pipeline:
- EDA sample: 47,336 rows, 66 columns.
- Source CSV files represented: 21.
- Candidate feature columns: 61.
- Feature inventory: 1,281 feature/file records.
- Exact duplicate feature pairs detected in the sample: 60.
- Structurally absent feature/file combinations: 18.
- Constant feature/file combinations: 225.
- Present feature/file combinations with very high missingness: 391.
- All-missing feature/file combinations excluded from duplicate comparison: 283.
- Features permanently removed: none.

The notebook explicitly retained candidate fields for further review and did not apply final encoding, imputation, feature deletion, or other transformations. The reported counts are file/feature-level assessments and should not be interpreted as counts of unique columns globally.

## 6. Model development (Step 5)

Only records with an explicit `label` were used for supervised baseline development:
- Full EDA sample: 47,336 rows.
- Labeled rows: **8,502**.
- Four observed classes.
- Four independent source groups, with **each class represented by only one source file**.
- Eligible features reported: 10 numeric and 15 categorical; 36 excluded.
- Stratified random 80/20 row split: 6,801 training rows and 1,701 test rows.
- Four baseline models were fitted.

### Model comparison

| Model | Accuracy | Balanced accuracy | Macro F1 | Weighted F1 |
|---|---:|---:|---:|---:|
| Decision Tree | 98.2363% | 98.7527% | **97.9071%** | 98.2675% |
| Random Forest | 98.1188% | 98.0426% | 97.8452% | 98.1277% |
| Logistic Regression | 97.2957% | 97.4484% | 96.8676% | 97.3348% |
| Extra Trees | 97.2369% | 97.5193% | 96.8228% | 97.2818% |

Decision Tree ranked first by Macro F1 on this exploratory holdout.

## 7. Model evaluation and comparison (Step 6)

Step 6 recalculated metrics from the saved test predictions and confirmed that the results matched Step 5. All four models were evaluated on the same ordered set of 1,701 test observations. The four model confusion matrices and per-class metrics were generated.

For the Decision Tree:
- Correct predictions: 1,671.
- Misclassifications: **30**.
- Error rate: **1.7637%**.

### Decision Tree confusion matrix

Rows are actual classes; columns are predicted classes.

| Actual \ Predicted | Exploiting-FTP | MITM-ARP-Spoofing | fuzzing | normal |
|---|---:|---:|---:|---:|
| Exploiting-FTP | 267 | 0 | 5 | 0 |
| MITM-ARP-Spoofing | 0 | 194 | 0 | 0 |
| fuzzing | 0 | 0 | 233 | 2 |
| normal | 0 | 2 | 21 | 977 |

The 30 Decision Tree errors break down as:
- normal → fuzzing: 21
- Exploiting-FTP → fuzzing: 5
- fuzzing → normal: 2
- normal → MITM-ARP-Spoofing: 2

Probability-based ROC-AUC and PR-AUC were not calculated because probability outputs were not saved in the Step 5 artifacts.

## 8. Evaluation boundaries and limitations

The high baseline scores must be interpreted cautiously:
1. Each labeled class is represented by only one original source file.
2. The random row split places the same source groups in both training and test partitions. This is not independent-capture or unseen-source validation.
3. Label provenance and the original labeling methodology have not been independently verified.
4. Feature eligibility screening was performed before the split using the full labeled sample, so the held-out partition influenced unsupervised eligibility screening.
5. The same holdout set was used to compare and select models; it is not an untouched final estimate.
6. The chunk-level duplicate audit does not rule out cross-chunk or cross-file duplicates.
7. Seventeen CSV files have no explicit label column. Their labels must not be inferred from directory names without verified provenance.

Accordingly, model metrics are exploratory within-dataset results, not evidence of production performance or generalization to unseen captures.

## 9. Step 7 dashboard

The included Streamlit dashboard contains five pages:
1. Executive Overview
2. Dataset & Traffic
3. Model Performance
4. Error Analysis
5. Methodology & Limits

It uses the agreed navy / blue / violet palette and includes interactive traffic, attack-class, normal-inclusion, model, and metric controls. Confusion-matrix and error-pair views are filtered consistently by visible classes. No source-file slicer is included because the dashboard's aggregated summary data does not provide a reliable per-record source-file filter for every visual.

The dashboard works from the bundled `03_Dashboard/Data/verified_project_summary.json` and does not require access to the original raw datasets.

### Run locally

From the repository root:

```bash
python -m pip install -r requirements.txt
python -m streamlit run 03_Dashboard/app.py
```

Open the local URL printed by Streamlit.

## 10. Validation performed for this handoff

- Dashboard summary values were checked against the six latest uploaded notebooks and their saved outputs.
- Dashboard logic unit tests: **9 passed**.
- Dashboard page/selection smoke scenarios: **10 passed** using a lightweight Streamlit API stub.
- Python syntax and source-level checks were previously performed on the dashboard.
- The smoke scenarios exercise page-script branches and widget selections; they are not browser-based UI tests.
- A real Streamlit server/browser session was **not** run in this environment because Streamlit is not installed here. The final package should therefore receive a final local launch check on the project machine.

## 11. Final handoff contents

- `03_Dashboard/app.py` — Streamlit dashboard.
- `03_Dashboard/dashboard_logic.py` — reusable filter logic.
- `03_Dashboard/Data/verified_project_summary.json` — verified project summary data.
- `03_Dashboard/Tests/test_dashboard_logic.py` — unit tests for filter logic and reconciliations.
- `03_Dashboard/Tests/run_ui_smoke.py` — page and selection smoke scenarios.
- `requirements.txt` / `requirements-dev.txt` — shared dependencies at the repository root.
- `03_Dashboard/README.md` — setup and usage notes.
- `04_Reports/00_Project_Level_Reports/FINAL_PROJECT_REPORT.md` — this report.
- `03_Dashboard/SOURCE_TRACEABILITY.md` — mapping from dashboard/report content to source notebook phases.

## 12. Completion status

**Step 7 deliverables are prepared:** interactive dashboard package, source-grounded final report, and validation scripts/results.

**Remaining environment-dependent check:** launch the packaged dashboard locally with Streamlit and confirm the rendered browser UI. This check is intentionally not marked as passed here.
