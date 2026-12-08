# Source Traceability — Dashboard and Final Handoff

This file maps the principal dashboard and final-report content to the actual notebooks stored in `02_Notebooks/`.

| Dashboard/report content | Primary source notebook |
|---|---|
| Raw CSV inventory, row totals, file sizes, schema variation, label provenance, integration readiness | `02_Notebooks/01_Dataset_Overview_Audited.ipynb` |
| Full CSV audit totals, missingness, inferred dtype flags, chunk-level duplicate scope, preparation decisions | `02_Notebooks/02_Data_Preparation_and_Data_Quality_Audited.ipynb` |
| EDA sample size, per-file sampling, explicit-label coverage, sample class counts, plots | `02_Notebooks/03_Network_IDS_Exploratory_Data_Analysis_Audited.ipynb` |
| Feature inventory, duplicate pairs, structural absence, constants, high missingness, feature review | `02_Notebooks/04_Network_IDS_Feature_Engineering_and_Selection_Audited.ipynb` |
| Labeled sample, source-group audit, eligible/excluded features, train/test split, baseline metrics, saved model | `02_Notebooks/05_Network_IDS_Model_Development_Audited_Corrected.ipynb` |
| Recalculated metric cross-check, per-class evaluation, all-model confusion matrices, Decision Tree error analysis, evaluation limits | `02_Notebooks/Step_6_Model_Evaluation_Comparison.ipynb` |

## Source interpretation rules

- Reported numerical values are transcribed from the saved outputs of the corresponding audited notebooks; this mapping does not claim that the notebooks were re-executed during dashboard packaging.
- Folder categories are not treated as independently verified labels.
- Sample-level results are not described as full-dataset results.
- Feature/file combination counts are not described as globally unique feature counts.
- The Step 5/6 random row split is not described as independent-source or unseen-capture validation.
- Step 4 is a feature-readiness assessment, not a completed transformation pipeline.
- Dashboard smoke tests are not described as browser-based or production tests.
