# Network Intrusion Detection System (Network IDS)

An end-to-end analytical project focused on understanding network traffic data, auditing data quality, exploring traffic patterns, assessing feature readiness, developing and evaluating baseline intrusion-detection classifiers, and presenting selected results through an interactive offline dashboard.

## Project workflow

1. **Dataset Overview** — inspect source files, record counts, schemas, explicit labels, and integration constraints.
2. **Data Preparation & Data Quality** — audit missingness, inferred data types, and duplicate-check coverage without modifying raw data.
3. **Exploratory Data Analysis (EDA)** — create a bounded sample and examine traffic distributions, class coverage, and feature relationships.
4. **Feature Engineering & Selection Readiness** — assess candidate features, structural absence, missingness, redundancy, and special-review fields. This is not a completed production transformation pipeline.
5. **Model Development** — train four baseline classifiers using only the explicitly labeled sample.
6. **Model Evaluation & Comparison** — recalculate metrics from saved predictions, compare models on the same holdout, and inspect class-level errors.
7. **Dashboard Development & Final Reporting** — communicate selected findings through an offline Streamlit dashboard and supporting reports.

## Documentation

The consolidated English technical documentation is available under [05_Documentation](05_Documentation/README.md).

| Document | Coverage |
|---|---|
| [Project Overview](05_Documentation/01_Project_Overview.md) | Scope, workflow, headline outcomes, and repository map |
| [Installation and Setup](05_Documentation/02_Installation_and_Setup.md) | Dataset retrieval, dependencies, notebooks, dashboard, and tests |
| [Dataset Documentation](05_Documentation/03_Dataset_Documentation.md) | Inventory, schemas, labels, quality, EDA, and feature readiness |
| [Project Methodology](05_Documentation/04_Project_Methodology.md) | Implementation summary for Steps 1–7 |
| [Model Documentation](05_Documentation/05_Model_Documentation.md) | Models, metrics, confusion matrix, and evaluation limitations |
| [Dashboard Guide](05_Documentation/06_Dashboard_Guide.md) | Dashboard pages, filters, usage, and validation |
| [Results and Reports](05_Documentation/07_Results_and_Reports.md) | Recorded findings and report/artifact locations |
| [Limitations and Future Work](05_Documentation/08_Limitations_and_Future_Work.md) | Risks, recommendations, and handoff checklist |

## Repository structure

| Path | Purpose |
|---|---|
| **01_Datasets/** | Network IDS source data, raw files, and carefully prepared samples |
| **02_Notebooks/** | Six notebooks covering the analytical and modeling workflow |
| **03_Dashboard/** | Streamlit dashboard, supporting logic, configuration, summary data, and tests |
| **04_Reports/** | Stage-level reports and approved project outputs |
| **05_Documentation/** | Consolidated technical documentation |
| **requirements.txt** | Shared runtime dependencies |
| **requirements-dev.txt** | Notebook-kernel and development/testing dependencies |

## Environment setup

Run commands from the repository root.

Install core dependencies:

~~~bash
python -m pip install -r requirements.txt
~~~

For notebook-kernel support and development/testing tools:

~~~bash
python -m pip install -r requirements-dev.txt
~~~

Run the dashboard:

~~~bash
python -m streamlit run 03_Dashboard/app.py
~~~

See [Installation and Setup](05_Documentation/02_Installation_and_Setup.md) and [Dashboard Guide](05_Documentation/06_Dashboard_Guide.md) for full instructions and test commands.

## Dataset download and setup

The raw Network IDS dataset is available from the original Mendeley Data record:

**[Download the Network IDS dataset (Mendeley Data, version 2)](https://data.mendeley.com/datasets/7pzyfvv9jn/2)**

Before running the notebooks:

1. Open the Mendeley Data link and download the dataset files.
2. Extract the downloaded archive, if provided as a ZIP file.
3. Place the raw dataset files in **01_Datasets/Raw_Data/**, preserving the expected **Benign/** and **Malicious/** folder structure.
4. Keep the original source files unchanged.

The raw CSV and PCAP files may also be tracked with Git LFS. To retrieve the actual objects:

~~~bash
git lfs install
git lfs pull
~~~

**Important:** If Git LFS has not downloaded the actual objects, files may contain only LFS pointer text and cannot be read as datasets.

## Dataset and evaluation considerations

- Folder-derived categories are not automatically verified target labels.
- Only explicit label values are used for supervised modeling; 17 of the 21 CSV files do not contain an explicit label column.
- The Step 2 duplicate check was performed within chunks and does not prove global uniqueness.
- Step 4 assesses feature readiness; it does not implement permanent feature removal or a final transformation pipeline.
- Step 5 used an 80/20 stratified random row split. Source groups occur in both training and test partitions.
- Each observed labeled class is represented by only one original source file. Independent-capture generalization has not been established.
- The same holdout was used for model comparison and selection; the selected score is not an untouched final estimate.
- ROC-AUC and PR-AUC were not calculated because probability outputs were not saved.
- The dashboard is an offline analytics interface, not live network monitoring.

## Project status

The repository contains the six workflow notebooks, dashboard package, aggregate dashboard summary, tests, reports, and consolidated documentation. A complete final rerun of the revised Steps 1–4 notebooks against the original data remains pending. A real local Streamlit browser launch and manual acceptance check also remain pending.

The recorded baseline results are exploratory and must not be represented as production performance or independent-source validation.

## Disclaimer

This project is intended for educational and defensive network-security research. It is not represented as a production-ready intrusion-detection system.
