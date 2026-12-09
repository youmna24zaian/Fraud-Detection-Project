# Results and Reports

## 1. Dataset and quality results

| Result | Recorded value |
|---|---:|
| CSV files | 21 |
| CSV rows | 4,543,916 |
| PCAP files inventoried separately | 2 |
| CSV size | Approximately 2,041.63 MB |
| Missing cells | 108,561,142 |
| Total audited cells | 274,673,823 |
| Missing-cell rate | 39.5237% |
| Mixed inferred dtype flags | 115 |
| Within-chunk duplicate rows found | 0 |
| Audit errors | 0 |

The duplicate result is limited to within-chunk checks. It is not a global duplicate guarantee.

## 2. EDA and feature-readiness results

| Result | Recorded value |
|---|---:|
| EDA sample | 47,336 rows × 66 columns |
| CSV files represented | 21 |
| Explicitly labeled sample rows | 8,502 |
| Candidate feature columns | 61 |
| Feature inventory records | 1,281 |
| Exact duplicate feature pairs | 60 |
| Constant feature/file combinations | 225 |
| Present-feature combinations with at least 95% missingness | 391 |
| Structural-absence combinations | 18 |
| Special-review rows | 246 |
| Permanent feature removals in Step 4 | 0 |

Feature/file combination counts are not counts of globally unique features. Step 4 generated preliminary recommendations rather than a final feature transformation pipeline.

## 3. Model comparison results

| Model | Accuracy | Balanced Accuracy | Macro F1 | Weighted F1 |
|---|---:|---:|---:|---:|
| Decision Tree | 98.2363% | 98.7527% | **97.9071%** | 98.2675% |
| Random Forest | 98.1188% | 98.0426% | 97.8452% | 98.1277% |
| Logistic Regression | 97.2957% | 97.4484% | 96.8676% | 97.3348% |
| Extra Trees | 97.2369% | 97.5193% | 96.8228% | 97.2818% |

Decision Tree ranked first by Macro F1 on the recorded stratified random holdout. Random Forest was close behind. This is not independent-capture validation.

## 4. Evaluation results

- Four models were evaluated on the same ordered 1,701 test observations.
- Total saved prediction records: 6,804 (four models × 1,701 rows).
- Step 6 recalculated the metrics and matched the Step 5 core metrics within 1e-10.
- Per-class metrics and confusion matrices were generated for all four models.
- Decision Tree made 30 errors (1.7637%) on the 1,701-row test partition.
- ROC-AUC and PR-AUC were not calculated because probability outputs were not saved.

The detailed Decision Tree confusion matrix and per-class metrics are in [Model Documentation](05_Model_Documentation.md).

## 5. Repository report locations

| Stage | Repository report location |
|---|---|
| Project-level reports | \`04_Reports/00_Project_Level_Reports/\` |
| Step 1 — Dataset Overview | \`04_Reports/01_Dataset_Overview/\` |
| Step 2 — Data Preparation & Quality | \`04_Reports/02_Data_Preparation_Quality_Reports/\` |
| Step 3 — EDA | \`04_Reports/03_EDA_Reports/\` |
| Step 4 — Feature Engineering | \`04_Reports/04_Feature_Engineering_Reports/\` |
| Step 5 — Model Development | \`04_Reports/05_Model_Development/\` |
| Step 6 — Model Evaluation | \`04_Reports/06_Model_Evaluation/\` |

The project-level report is [FINAL_PROJECT_REPORT.md](../04_Reports/00_Project_Level_Reports/FINAL_PROJECT_REPORT.md). Stage folders contain machine-readable outputs and visualizations; consult the actual folder contents for exact filenames.

## 6. Key Step 5 and Step 6 artifacts

Step 5 documented a serialized baseline pipeline at:

\`05_Model_Development/Saved_Models/best_network_ids_baseline.joblib\`

The Step 5 report set includes model comparison metrics, test predictions, classification outputs, source/label audits, feature eligibility information, readiness checks, and a run manifest.

Step 6 report outputs include:
- \`01_Model_Evaluation_Comparison.csv\`
- \`02_Step5_Metric_Consistency_Check.csv\`
- \`03_Per_Class_Evaluation.csv\`
- \`04_Best_Model_Error_Patterns.csv\`
- \`05_Best_Model_Errors_By_Class.csv\`
- \`06_Test_Source_Group_Audit.csv\`
- One confusion-matrix CSV per model
- \`07_Model_Evaluation_Final_Summary.csv\`
- \`08_Model_Evaluation_Validation_Checks.csv\`
- \`09_Model_Evaluation_Run_Manifest.json\`
- Comparison and confusion-matrix figures

These names describe the documented Step 6 output contract. Verify that a particular file exists in the current checkout before referencing it as a delivered artifact.

## 7. Dashboard data

The dashboard summary is stored in \`03_Dashboard/Data/verified_project_summary.json\`. It contains aggregate dataset counts, labeled class counts, model metrics, the Decision Tree confusion matrix, error pairs, and evaluation limitations. It is not a row-level dataset.
