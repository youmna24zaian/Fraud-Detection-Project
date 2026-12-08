# Source Traceability — Step 7

| Dashboard/report content | Primary source |
|---|---|
| Raw CSV count, row totals, file sizes, schema variation, label provenance, integration readiness | `01_Dataset_Overview_Audited(3).ipynb` |
| Full CSV audit totals, missingness, dtype flags, chunk-level duplicate scope, preparation decisions | `02_Data_Preparation_and_Data_Quality_Audited(3).ipynb` |
| EDA sample size, per-file sampling, explicit label coverage, sample class counts | `03_Network_IDS_Exploratory_Data_Analysis_Audited(4).ipynb` |
| Feature inventory, duplicate pairs, structural absence, constants, high missingness, feature review | `04_Network_IDS_Feature_Engineering_and_Selection_Audited(3).ipynb` |
| Labeled sample, source-group audit, eligible/excluded features, train/test split, model metrics, Decision Tree confusion matrix | `05_Network_IDS_Model_Development_Audited_Corrected(3).ipynb` |
| Recalculated metric cross-check, per-class evaluation, all-model confusion matrices, Decision Tree error analysis, evaluation limits | `Step_6_Model_Evaluation_Comparison(3).ipynb` |

## Source interpretation rules

- Notebook saved outputs are treated as the evidence for reported values.
- Folder categories are not treated as verified labels.
- Sample-level results are not described as full-dataset results.
- Feature/file combination counts are not described as globally unique feature counts.
- The Step 5/6 random row split is not described as independent-source validation.
- Step 4 is described as a feature assessment/selection register, not a completed transformation pipeline.
- Dashboard smoke tests are not described as browser or production tests.
