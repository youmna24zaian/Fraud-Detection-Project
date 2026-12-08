# Analysis and Modeling Notebooks

This folder contains the six Jupyter notebooks documenting the Network IDS workflow. The actual uploaded filenames and execution order are:

1. [Dataset Overview](01_Dataset_Overview_Audited.ipynb) — source inventory, structure, schema, labels, and initial suitability.
2. [Data Preparation and Data Quality](02_Data_Preparation_and_Data_Quality_Audited.ipynb) — full CSV audit, missingness, inferred types, and preparation decisions.
3. [Exploratory Data Analysis](03_Network_IDS_Exploratory_Data_Analysis_Audited.ipynb) — bounded sampling, explicit-label coverage, and exploratory plots.
4. [Feature Engineering and Selection](04_Network_IDS_Feature_Engineering_and_Selection_Audited.ipynb) — feature inventory, quality flags, and feature-readiness decisions.
5. [Model Development](05_Network_IDS_Model_Development_Audited_Corrected.ipynb) — labeled-sample preparation, baseline models, and saved predictions/model artifacts.
6. [Model Evaluation and Comparison](Step_6_Model_Evaluation_Comparison.ipynb) — independent metric recalculation, per-class evaluation, confusion matrices, and error analysis.

## Reproducibility

Install the shared dependencies from the repository root:

```bash
python -m pip install -r requirements.txt
python -m pip install -r requirements-dev.txt
```

Before running the notebooks for the first time, install Git LFS and retrieve the original source datasets from the repository root:

```bash
git lfs install
git lfs pull
```

Run the notebooks in the sequence above where later stages depend on earlier outputs. The notebooks now resolve the repository root and use the report locations under `04_Reports/`. Previous machine-specific path outputs were cleared from affected cells; rerun the notebooks locally to refresh those outputs. Avoid committing temporary checkpoints, execution caches, or machine-specific outputs.

## Interpretation boundaries

- Preserve source provenance and distinguish explicit labels from folder-derived categories.
- Do not treat random row-level train/test splitting as independent-capture validation.
- Step 4 is a feature-readiness assessment; it should not be described as a completed production transformation pipeline.
- Saved notebook outputs are evidence of the recorded runs; rerun notebooks against the intended local Git LFS data when source data or code changes.
