# Network Intrusion Detection (Network IDS)
## Project Overview

**Project:** Fraud Detection Project — Network Intrusion Detection workstream  
**Dataset:** LSNM2024 Network IDS, Mendeley Data Version 2  
**Project type:** Offline network-traffic analytics and exploratory multi-class classification  
**Documentation language:** English

## 1. Project purpose

This project investigates a network-traffic dataset, assesses its quality and label coverage, explores traffic patterns, evaluates candidate features, develops baseline classifiers on the explicitly labeled sample, and presents selected findings through an offline Streamlit dashboard.

The work is organized into seven stages:

1. Dataset Overview
2. Data Preparation & Data Quality
3. Exploratory Data Analysis (EDA)
4. Feature Engineering & Selection Readiness
5. Model Development
6. Model Evaluation & Comparison
7. Dashboard Development & Final Reporting

The project is an educational and analytical workflow. It is not a deployed network sensor, live intrusion-prevention system, or real-time alerting service.

## 2. Dataset at a glance

| Item | Recorded value |
|---|---:|
| CSV source files | 21 |
| CSV records | 4,543,916 |
| CSV size | Approximately 2,041.63 MB |
| Additional PCAP files | 2 |
| Benign-folder CSV records | 1,259,470 |
| Malicious-folder CSV records | 3,284,446 |
| Files with an explicit \`label\` column | 4 |
| Files without an explicit \`label\` column | 17 |
| Combined EDA sample | 47,336 rows |
| Explicitly labeled EDA sample records | 8,502 |
| Classes in the labeled sample | 4 |

Folder categories describe how the files are organized. They are not automatically verified ground-truth labels for every row.

## 3. Main analytical outcome

Four baseline classifiers were trained on the 8,502-row explicitly labeled sample using an 80/20 stratified random row split. Decision Tree ranked first by Macro F1 (97.9071%) on that exploratory holdout. Step 6 recalculated metrics from the saved predictions and confirmed consistency with Step 5.

These scores are **within-dataset exploratory results**. Source groups occur in both training and test partitions, and each observed class is represented by only one original labeled source file. Independent-capture generalization has therefore not been established.

## 4. What the project does and does not do

**It does:**
- Inventory and audit the CSV sources while preserving raw files.
- Measure missingness and flag inferred type inconsistencies.
- Create a bounded, reproducible EDA sample.
- Preserve source metadata and use only explicit labels as targets.
- Assess feature readiness and compare baseline models.
- Recalculate model metrics and inspect class-level errors.
- Present aggregated results in a five-page offline dashboard.

**It does not:**
- Infer labels from directory names or filenames.
- Treat the Step 4 readiness assessment as a completed feature-transformation pipeline.
- Establish unseen-capture or unseen-network model performance.
- Calculate ROC-AUC or PR-AUC from class predictions when probability scores are unavailable.
- Monitor live packets or provide production intrusion alerts.

## 5. Repository map

| Path | Purpose |
|---|---|
| \`01_Datasets/\` | Dataset source area and raw data |
| \`02_Notebooks/\` | Six analysis and modeling notebooks |
| \`03_Dashboard/\` | Streamlit application, summary data, configuration, and tests |
| \`04_Reports/\` | Stage-level reports and project-level report |
| \`05_Documentation/\` | Consolidated technical documentation |
| \`requirements.txt\` | Runtime dependencies |
| \`requirements-dev.txt\` | Notebook and testing dependencies |

See [Installation and Setup](02_Installation_and_Setup.md), [Dataset Documentation](03_Dataset_Documentation.md), and [Project Methodology](04_Project_Methodology.md) for details.

## 6. Project status

The repository contains the six workflow notebooks, their recorded outputs, the dashboard package, summary data, tests, and project reports. The documented analysis reflects the latest supplied/recorded outputs; a complete final rerun of the revised Steps 1–4 notebooks against the original data remains a validation requirement. A real local Streamlit browser launch is also pending final runtime sign-off.

Do not interpret notebook completion messages or automated test results as proof of independent-source model generalization or production readiness.
