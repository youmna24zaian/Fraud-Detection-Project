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
| `05_Documentation/` | Dataset references, methodology notes, and supporting documentation |
| `requirements.txt` | Shared runtime dependencies for notebooks and dashboard |
| `requirements-dev.txt` | Additional notebook-kernel and development/testing dependencies |

Each main folder contains a README describing its intended contents.

## Environment setup

Use Python and run the following commands from the repository root.

Install the core project dependencies:

```bash
python -m pip install -r requirements.txt
```

For notebook-kernel support and development/testing tools, install:

```bash
python -m pip install -r requirements-dev.txt
```

Run the dashboard:

```bash
python -m streamlit run 03_Dashboard/app.py
```

See `03_Dashboard/README.md` for dashboard test commands and validation notes.

## Dataset and audit considerations

The repository retains Network IDS source files and audit findings. These findings are important limitations, not evidence that capture sessions or label semantics have been independently validated.

In particular:
- Folder-derived labels must not automatically be treated as independently verified ground truth.
- Different timestamp ranges do not, by themselves, prove independent capture sessions.
- MAC addresses, protocol distributions, packet descriptions, and frame-number patterns are contextual clues, not confirmed capture identifiers.
- A random row-level train/test split must not be presented as evidence of generalization to unseen capture sessions.

## Data handling

- Keep original source data unchanged.
- The original CSV and PCAP files under `01_Datasets/Raw_Data/` are tracked with Git LFS. Install Git LFS and retrieve the source objects before running the notebooks:

  ```bash
  git lfs install
  git lfs pull
  ```

  LFS pointer files alone do not contain the dataset.
- Do not commit temporary files, local environment folders, cache directories, or credentials.
- Add only reviewed, project-relevant data and outputs to the repository.

## Dashboard

The interactive dashboard is implemented with Streamlit. Its application code, supporting logic, configuration, dashboard data assets, and tests are maintained under `03_Dashboard/`. It is an offline analytical reporting interface, not live network monitoring.

## Project status

The repository contains the six analysis notebooks and the dashboard package. Dependency files are maintained at the repository root so the notebooks and dashboard can share one reproducible environment. A final local browser launch check is still required for dashboard runtime sign-off.

## Disclaimer

This project is intended for educational and defensive network-security research. It is not represented as a production-ready intrusion-detection system.
