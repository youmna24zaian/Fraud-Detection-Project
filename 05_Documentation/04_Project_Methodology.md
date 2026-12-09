# Project Methodology

This document describes the implemented workflow and separates completed analysis from proposed future work.

## Workflow overview

| Stage | Objective | Main output |
|---|---|---|
| 1. Dataset Overview | Inventory files, schemas, labels, and integration constraints | Inventory and schema/readiness reports |
| 2. Data Preparation & Data Quality | Audit missingness, inferred types, and duplicate-check scope | Data-quality reports |
| 3. EDA | Create a bounded sample and explore distributions and relationships | EDA sample, figures, and reports |
| 4. Feature Engineering & Selection | Assess feature quality and readiness | Feature inventory and decision register |
| 5. Model Development | Fit baseline classifiers on explicitly labeled sample rows | Serialized baseline pipeline and model reports |
| 6. Model Evaluation & Comparison | Recalculate metrics from saved predictions and analyze errors | Evaluation reports, confusion matrices, and manifest |
| 7. Dashboard & Final Reporting | Communicate selected findings in an offline interface | Streamlit dashboard and project report |

## Step 1 — Dataset Overview

The notebook validated project paths, inventoried the source directory recursively, recorded file sizes and row counts, inspected CSV headers and data types, grouped files by schema, and assessed explicit-label availability.

The result was 21 CSV files (4,543,916 records) and two separately inventoried PCAP files. Four schema groups were identified. Only four CSV files contain an explicit \`label\` column. Schema compatibility does not establish label provenance or supervised-learning readiness.

No raw data was changed and no folder-derived labels were assigned.

## Step 2 — Data Preparation & Data Quality

The audit processed large CSV files in chunks (100,000 rows per chunk) to measure missingness, inspect inferred data types, flag mixed-type columns, and screen duplicates within processed chunks.

The audit recorded 108,561,142 missing cells out of 274,673,823 (39.5237%), 115 mixed inferred dtype flags, zero audit errors, and zero explicit-label read errors. Duplicate checking was chunk-local. No imputation, row deletion, or raw-data modification was performed. The PCAP files were outside this CSV audit.

## Step 3 — Exploratory Data Analysis

The notebook sampled each of the 21 CSV files independently using chunk-aware reading, a 1% per-chunk sampling fraction, a 5,000-row per-file cap, and random state 42. The combined sample contained 47,336 rows.

Analysis included numeric and categorical distributions, explicit-label coverage, within-file correlations, and preliminary IQR outlier screening. Numeric values were converted only in temporary analysis copies where needed. Source metadata was retained for traceability. No raw merge or label inference was performed.

All findings from this stage are sample-based, not exact population-wide conclusions.

## Step 4 — Feature Engineering & Selection Readiness

The notebook verified the EDA sample hash and source metadata, reconstructed source schemas, created a feature/file inventory, assessed missingness and constant values, detected exact duplicate feature pairs within source samples, and flagged identifier-like, time-related, high-cardinality, endpoint, and other special-review fields.

The output was a decision register and preliminary engineering plan. It did not permanently remove features or implement imputation, encoding, scaling, or a production feature-transformation pipeline. Recommendations are review evidence, not automatic deletion instructions.

## Step 5 — Model Development

The modeling notebook used the 8,502 rows with an explicit \`label\` value from the EDA sample. It retained source metadata for traceability and excluded metadata and selected identifier/time/endpoint/topology fields from model inputs.

The documented eligibility screen retained 10 numeric and 15 categorical features and excluded 36 columns. Feature eligibility statistics were calculated on the complete labeled sample before the split. This means the eventual test partition influenced unsupervised feature screening; imputers, encoders, and scalers were fitted within training-only scikit-learn pipelines.

The split was stratified and row-level: 80% training (6,801 rows) and 20% testing (1,701 rows), with random state 42. Four baseline classifiers were fitted: Logistic Regression, Decision Tree, Random Forest, and Extra Trees.

Only four original source groups were represented, with one source file per observed class. Therefore, a class-complete source-group holdout was not feasible. The actual evaluation remained a stratified random row split, and the source groups overlap across train and test.

## Step 6 — Model Evaluation & Comparison

Step 6 consumed saved Step 5 comparison metrics, test predictions, and final summary. It did not retrain models or create another split.

It validated the expected model set and required prediction fields, checked that every model had the same number and ordered identity of test observations, recalculated aggregate and per-class metrics, compared core metrics with Step 5 using an absolute tolerance of 1e-10, generated confusion matrices and error summaries, audited test-set source paths, and exported reports plus a run manifest.

All six recorded final validation checks passed. This establishes internal consistency of the saved prediction artifacts, not independent-source generalization. ROC-AUC and PR-AUC were not calculated because per-class probability outputs were not available in the saved prediction artifact.

## Step 7 — Dashboard & Final Reporting

The dashboard is a Streamlit application that loads an aggregated JSON summary and displays five analytical pages. It does not read raw packets or run inference on live traffic. Sidebar controls filter selected class and model views. The Methodology & Limits page keeps the evaluation caveats visible.

Reported automated checks include nine dashboard logic tests and ten page/selection smoke scenarios using a lightweight Streamlit stub. A real browser session was not established by those tests and remains a separate acceptance item.

## Evidence and status language

Use these distinctions in project communication:

- **Recorded output:** a value or status saved by a previous notebook/test run.
- **Recalculated check:** a result independently recomputed from saved artifacts within the same project workflow.
- **Pending validation:** a check that has not been completed in the current final handoff.
- **Exploratory result:** a result whose evaluation design does not support a broader generalization claim.

The final rerun of revised Steps 1–4 and real browser validation of the dashboard remain pending. Do not describe the project as production-ready.
