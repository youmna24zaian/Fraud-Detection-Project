# Fraud Detection Project

A multi-dataset machine-learning project exploring financial fraud and cyberattack detection. The repository separates source datasets, analysis notebooks, reusable scripts, reports, and research material.

## Repository map

| Folder | What belongs here |
|---|---|
| `01_Datasets/` | Dataset storage. Preserve original source files; do not overwrite raw data. |
| `02_Notebooks/` | Exploratory analysis, preprocessing, and modeling notebooks, grouped by dataset. |
| `03_Scripts/` | Reusable Python utilities and repeatable processing scripts. |
| `04_Reports/` | Dataset inventories, EDA findings, evaluation results, and project reports. |
| `05_Research/` | Literature reviews, paper summaries, project references, and reusable learning guides. |

## Current workstreams

### IEEE-CIS
The original dataset is stored under `01_Datasets/01_IEEE_CIS/`. Keep raw data separate from samples and processed outputs.

### Network IDS (LSNM2024)
The original dataset is stored under `01_Datasets/02_Network_IDS/`. The repository includes an inventory, preliminary EDA findings, and baseline analysis artifacts under `04_Reports/Network_IDS/` and `02_Notebooks/Network_IDS/`.

**Important:** folder-derived attack labels are provisional until verified against the dataset documentation. Existing baseline results use a bounded sample and are not the final full-dataset model. Full-dataset auditing, label validation, leakage review, and capture-aware evaluation are still required.

### PaySim
The PaySim exploratory notebook is stored under `02_Notebooks/PaySim/`.

## Reproducibility and data handling

- Keep raw datasets unchanged.
- Do not commit credentials, private configuration, or local environment folders.
- CSV and PCAP files use Git LFS; retain the corresponding rules in `.gitattributes`.
- Record preprocessing choices, sampling methods, target definitions, and train/test split strategy in the relevant notebook or report.
- Treat samples and preliminary metrics as development artifacts, not final validation.

## Where to start

Choose the notebook and report folder matching the dataset you are working on. For Network IDS, start with the dataset inventory and preliminary findings before using the baseline notebook.
