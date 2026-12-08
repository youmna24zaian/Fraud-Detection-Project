# Network Intrusion Detection System (Network IDS)

An end-to-end machine-learning project focused on preparing network traffic data, exploring network behavior, engineering features, developing and evaluating intrusion-detection models, and presenting results through an interactive dashboard.

## Project workflow

The project is organized around the following stages:

1. **Dataset Overview** — inspect the source data, its structure, labels, and initial suitability.
2. **Data Preparation & Data Quality** — validate, clean, and prepare the selected data for analysis.
3. **Exploratory Data Analysis (EDA)** — examine traffic patterns, class distributions, and relationships.
4. **Feature Engineering & Selection** — construct and select informative model features.
5. **Model Development** — build and train candidate intrusion-detection models.
6. **Model Evaluation & Comparison** — assess models using appropriate metrics and validation strategies.
7. **Dashboard Development & Final Reporting** — present verified results and project findings.

## Repository structure

| Path | Purpose |
|---|---|
| `01_Datasets/` | Network IDS source data, raw files, and carefully prepared samples |
| `02_Notebooks/` | The six notebooks covering the analytical and modeling workflow |
| `03_Dashboard/` | Streamlit dashboard, supporting logic, configuration, data assets, and tests |
| `04_Reports/` | Final project report and approved analysis outputs |
| `05_Documentation/` | Dataset references, methodology notes, audit reports, and supporting documentation |
| `requirements.txt` | Runtime dependencies |
| `requirements-dev.txt` | Development and testing dependencies |

Each main folder contains a README describing its intended contents.

## Dataset and audit considerations

The repository currently retains Network IDS source files and a capture-independence audit. The audit findings are important limitations, not evidence that capture sessions or label semantics have been independently validated.

In particular:
- Folder-derived labels must not automatically be treated as independently verified ground truth.
- Different timestamp ranges do not, by themselves, prove independent capture sessions.
- MAC addresses, protocol distributions, packet descriptions, and frame-number patterns are contextual clues, not confirmed capture identifiers.
- A random row-level train/test split must not be presented as evidence of generalization to unseen capture sessions.

See `05_Documentation/` for the supporting audit and methodology documentation.

## Data handling

- Keep original source data unchanged.
- Large data files may be managed with Git LFS. Install Git LFS and retrieve LFS objects to access the actual files; pointer files alone do not contain the dataset.
- Do not commit temporary files, local environment folders, cache directories, or credentials.
- Add only reviewed, project-relevant data and outputs to the repository.

## Dashboard

The interactive dashboard is implemented with Streamlit. Its application code, supporting logic, configuration, dashboard data assets, and tests are maintained under `03_Dashboard/`.

## Project status

The repository is being organized for a clear, reproducible handoff. Notebook, dashboard, report, dependency, and documentation files will be added from the reviewed local project version. No model-performance claims are made here until the corresponding evaluation results and validation limitations are documented.

## Disclaimer

This project is intended for educational and defensive network-security research. It is not represented as a production-ready intrusion-detection system.
