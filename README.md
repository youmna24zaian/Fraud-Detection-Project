# Fraud Detection & Network Intrusion Detection

This repository is being rebuilt as a clean, reproducible machine-learning project workspace. Existing datasets and earlier analysis are retained as source material; legacy notebooks and reports are references, not the new implementation.

## Repository structure

01_Datasets/
  01_IEEE_CIS/                  # IEEE-CIS fraud-detection dataset
  02_Network_IDS/               # LSNM2024 network intrusion dataset
  03_SQL_Injection_Reference/   # Additional SQL-injection reference dataset
02_Research/
  Banking_Fraud/                 # Banking-fraud literature review
  General_References/            # General project/reference documents
  Guides/                        # Project guides
  Papers/                        # Paper summaries
  source_links.txt
03_Reports/
  02_Network_IDS/                # Existing inventory, findings and baseline metrics
04_Notebooks/
  01_Fraud_Detection_References/ # PaySim EDA reference notebook
  02_Network_IDS/                # Earlier LSNM2024 EDA and baseline notebooks
05_Archive/
  Legacy_Configuration/          # Retained configuration from an older prototype

## Data handling

- Preserve original datasets in their existing folders; do not overwrite raw data.
- Large source files are tracked with Git LFS. Install Git LFS and pull the LFS objects to retrieve the actual data rather than the small pointer files.
- The Network IDS labels inferred from folder names are provisional and must be validated against the dataset documentation.
- The earlier Network IDS baseline is exploratory reference work, not a final or production-ready model.
- The PaySim notebook is a separate fraud-detection dataset reference; it is not the IEEE-CIS dataset analysis.

## Rebuilding the project

New implementation work should be added in clearly named folders rather than overwriting historical notebooks or reports. Dataset-specific work should remain separated so that IEEE-CIS fraud detection and Network IDS experiments are not mixed.

## Current status

Repository organization and historical-artifact preservation are in progress. The legacy materials are retained for traceability; the new end-to-end pipeline, validated experiments, and final deliverables will be developed separately.
