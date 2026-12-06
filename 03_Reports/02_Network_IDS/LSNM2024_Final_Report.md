# LSNM2024 Network IDS — Final Analysis Report

## 1. Project objective

The goal is to prepare the LSNM2024 network-traffic dataset for intrusion-detection modeling and establish reproducible baseline classification results.

## 2. Dataset overview

- CSV files: **21**
- Successfully parsed CSV rows: **4,543,916**
- CSV uncompressed size: approximately **2.14 GB**
- CSV schemas: **59–61 columns** depending on the file
- PCAP files present: **2**
- Benign / normal rows: **1,259,470 (27.72%)**
- Malicious rows: **3,284,446 (72.28%)**

The labels used for malicious traffic are derived from the dataset folder structure. They should therefore be treated as provisional until confirmed against the official dataset documentation.

## 3. Data-quality and preprocessing work

The analysis checks:

- inconsistent schemas across CSV files;
- missing values and protocol-specific sparsity;
- exact duplicate records in the modeling sample;
- class imbalance;
- identifier-like and potential leakage-prone fields;
- numeric feature suitability for baseline modeling.

Missing numeric values are handled during modeling with **training-set median imputation plus missingness indicators**. Missing protocol fields are not globally replaced with zero.

## 4. Feature selection

The baseline model uses the following packet-level numeric features:

- Length
- frame length
- IP Length
- IP TTL
- IP Fragment Offset
- IP Version
- TCP Source Port
- TCP Destination Port
- TCP Length
- TCP Window Size
- UDP Source Port
- UDP Destination Port
- UDP Length
- ICMP Type
- HTTP Response Code
- HTTP Content-Length

The baseline excludes fields such as packet/frame numbers, timestamps, TCP sequence/acknowledgment numbers, TCP stream identifiers, addresses, and free-text fields because they may behave as identifiers or reveal capture context.

## 5. Modeling strategy

Because the raw CSV collection is large, the notebook uses a bounded **5,000-row sample from each CSV**, giving **94,717 rows across all 21 CSV files**, for the baseline modeling stage.

Two tasks are evaluated:

1. **Binary classification:** Benign vs Malicious
2. **Multiclass classification:** Specific attack category

The baseline algorithm is logistic regression with median imputation, missingness indicators, and standardization.

## 6. Baseline results

| Task | Accuracy | Balanced Accuracy | Weighted F1 | Macro F1 |
|---|---:|---:|---:|---:|
| Binary | 0.9513 | 0.6093 | 0.9407 | 0.6522 |
| Multiclass | 0.4855 | 0.4591 | 0.4426 | 0.4466 |

### Interpretation

The binary accuracy is high, but the substantially lower balanced accuracy and macro F1 show that the class imbalance makes accuracy alone misleading. The multiclass baseline is considerably harder and should be treated as a starting point rather than a final IDS model.

## 7. Recommended next steps

1. Validate the folder-derived labels with the official dataset documentation.
2. Confirm whether the final project requirement is binary classification, multiclass classification, or both.
3. Compare stronger models such as Random Forest, Gradient Boosting, or another approved tree-based method.
4. Investigate class weighting and imbalance-aware sampling.
5. Add selected categorical protocol features after checking cardinality and leakage risk.
6. Prefer file/capture-aware or time-aware validation for the final model where possible.
7. Evaluate the final model on an unseen capture to test generalization.

## 8. Deliverables

- `LSNM2024_Network_IDS_Analysis_and_Baseline_Model_Executed.ipynb` — executable notebook containing the analysis, preprocessing decisions, and baseline models.
- `LSNM2024_Dataset_Inventory.csv` — full CSV inventory and row counts.
- `LSNM2024_modeling_sample_used.csv` — the exact bounded sample used by the baseline notebook.
- `LSNM2024_baseline_metrics.json` — machine-readable baseline metrics.

