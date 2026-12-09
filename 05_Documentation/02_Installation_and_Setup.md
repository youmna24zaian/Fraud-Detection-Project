# Installation and Setup

This guide describes how to prepare the repository, retrieve the dataset, install dependencies, run the notebooks, and launch the dashboard.

## 1. Requirements

- Git
- Git LFS (required if retrieving large dataset objects through this repository)
- Python compatible with the dependency ranges in \`requirements.txt\`
- Jupyter support for notebook execution
- Internet access for the initial package installation and/or Mendeley dataset download

The repository does not currently provide a fully pinned lockfile. Exact package versions may therefore differ between environments.

## 2. Clone the repository

\`\`\`bash
git clone https://github.com/youmna24zaian/Network-IDs-Project.git
cd Network-IDs-Project
\`\`\`

If the repository has already been cloned, open a terminal at its root directory.

## 3. Retrieve the raw dataset

The original dataset is available from [Mendeley Data — LSNM2024 Network IDS, Version 2](https://data.mendeley.com/datasets/7pzyfvv9jn/2).

1. Download the dataset from the Mendeley record.
2. Extract the downloaded archive.
3. Place the source files under \`01_Datasets/Raw_Data/\`.
4. Preserve the expected \`Benign/\` and \`Malicious/\` directory organization.
5. Keep all original source files unchanged.

The repository may also track large source files with Git LFS. To retrieve those objects:

\`\`\`bash
git lfs install
git lfs pull
\`\`\`

If Git LFS objects have not been downloaded, a file may contain pointer text rather than the actual CSV or PCAP content. Do not run the analysis until the real dataset files are available.

## 4. Install dependencies

Install shared runtime dependencies from the repository root:

\`\`\`bash
python -m pip install -r requirements.txt
\`\`\`

For notebook-kernel and development/testing support:

\`\`\`bash
python -m pip install -r requirements-dev.txt
\`\`\`

The requirements files include NumPy, pandas, Matplotlib, scikit-learn, joblib, IPython, Plotly, Streamlit, ipykernel, and pytest.

## 5. Run the notebooks

Open Jupyter from the repository root and execute the notebooks in this order:

| Order | Notebook | Stage |
|---:|---|---|
| 1 | \`02_Notebooks/01_Dataset_Overview.ipynb\` | Dataset Overview |
| 2 | \`02_Notebooks/02_Data_Preparation_and_Data_Quality.ipynb\` | Data Preparation & Data Quality |
| 3 | \`02_Notebooks/03_Network_IDS_Exploratory_Data_Analysis.ipynb\` | EDA |
| 4 | \`02_Notebooks/04_Network_IDS_Feature_Engineering_and_Selection.ipynb\` | Feature readiness |
| 5 | \`02_Notebooks/05_Network_IDS_Model_Development.ipynb\` | Model Development |
| 6 | \`02_Notebooks/06_Model_Evaluation_Comparison.ipynb\` | Model Evaluation & Comparison |

Later stages depend on artifacts produced by earlier stages. Run the notebooks in sequence in a consistent project environment. The notebooks resolve project-relative paths and use report locations under \`04_Reports/\`.

**Validation note:** saved outputs document previous recorded runs. They are not a substitute for a fresh execution against the intended local source data. Steps 1–4 require a complete final rerun before their latest findings are treated as fully revalidated.

## 6. Run the dashboard

From the repository root:

\`\`\`bash
python -m streamlit run 03_Dashboard/app.py
\`\`\`

Open the local URL printed by Streamlit. The dashboard reads its bundled summary from \`03_Dashboard/Data/verified_project_summary.json\`; it does not load the raw CSV or PCAP files.

## 7. Run dashboard tests

Logic unit tests:

\`\`\`bash
python -m pytest -q 03_Dashboard/Tests
\`\`\`

Page/selection smoke scenarios:

\`\`\`bash
python 03_Dashboard/Tests/run_ui_smoke.py
\`\`\`

The smoke runner uses a lightweight Streamlit stub. It is not equivalent to testing the application in a real browser. Perform the local launch and manual acceptance checks described in [Dashboard Guide](06_Dashboard_Guide.md).

## 8. Reproducibility and safe handling

- Preserve raw files; store reports and derived outputs outside \`Raw_Data/\`.
- Do not commit virtual environments, caches, temporary notebook checkpoints, credentials, or machine-specific paths.
- Record Python and package versions when producing a final reproducibility run.
- Keep the source dataset version and notebook execution order documented.
