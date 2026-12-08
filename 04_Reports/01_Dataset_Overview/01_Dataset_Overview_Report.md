# Network IDS Dataset Overview Report

**Project:** Network Intrusion Detection System (Network IDS)  
**Report stage:** Dataset Overview  
**Prepared from:** `02_Notebooks/01_Dataset_Overview_Audited.ipynb` and its recorded profiling outputs  
**Reference snapshot:** 2026-12-08

## 1. Purpose and scope

This report summarizes the structure and initial characteristics of the raw Network IDS dataset before data preparation, exploratory analysis, feature engineering, or model development.

The source data is preserved separately under `01_Datasets/Raw_Data/`. No original dataset files are stored in this reports folder.

## 2. Dataset composition

The audited inventory contains **23 source files**:

| Format | File count | Recorded total size |
|---|---:|---:|
| CSV | 21 | 2,041.63 MB |
| PCAP | 2 | 158.61 MB |
| **Total** | **23** | **2,200.24 MB (about 2.20 GB)** |

The files are organized into:
- **Benign:** one CSV file, `normal_data.csv`.
- **Malicious:** 20 CSV files and 2 PCAP files, arranged under 15 attack-specific subdirectories.

The CSV profiling covered **4,543,916 records** across all 21 CSV files. The single benign CSV contains 1,259,470 records; the 20 malicious CSV files contain 3,284,446 records in total. These are counts grouped by source-folder organization, not a verified row-level binary class distribution for every file: most malicious CSV files do not contain an explicit label column.

## 3. CSV dimensions and record distribution

- CSV files contain between **59 and 61 columns**.
- The smallest CSV contains **271 records** (`SQL Injection.csv`).
- The largest CSV contains **1,259,470 records** (`normal_data.csv`).
- All 21 CSV files were successfully profiled in the recorded notebook run.
- The recorded actual-versus-sampled schema dimension check matched the column count for all 21 files.

A complete per-file inventory is provided in [Dataset File Inventory and Schema Findings](02_Dataset_Inventory_and_Schema_Findings.md).

## 4. Initial schema findings

The schema investigation identified:
- **62 unique column names** across the 21 CSV files.
- **59 columns** present in every CSV file.
- Three columns with inconsistent file-level presence: `label`, `deltatime`, and `frame number`.
- The `label` column is present in only **4 of 21 CSV files**.
- The `deltatime` column appears as an additional column in four files.
- `frame number` is absent from one file.
- The shared columns retain a consistent relative order across the files, although full schemas are not identical.
- The recorded type comparison found inferred data-type variation in **42 columns**. Some packet fields are represented as numeric values in some files and strings in others; this requires deliberate type normalization rather than blind concatenation.

The notebook grouped the files into four schema-compatibility groups. This supports a staged integration strategy rather than assuming that all CSVs can be concatenated safely without alignment and validation.

## 5. Label availability and limitations

Only four CSV files contain an explicit `label` column in the audited data:

| File | Observed label | Records |
|---|---|---:|
| `normal_data.csv` | `normal` | 1,259,470 |
| `MITM-ARP Spoofing.csv` | `MITM-ARP-Spoofing` | 96,895 |
| `5.csv` | `Exploiting-FTP` | 135,729 |
| `Fuzzing.csv` | `fuzzing` | 117,558 |

The recorded scan found no missing values in the label columns of these four files. The remaining **17 CSV files have no explicit label column**.

The attack-specific directory names provide contextual information about the files, but they do not independently establish row-level ground-truth labels. The original dataset source and labeling methodology were not verified from the local documentation inspected by the notebook. Therefore, labels inferred from folder names or filenames must not be described as independently validated ground truth.

## 6. Data quality observations requiring follow-up

The Dataset Overview stage identified issues to carry into Data Preparation and Data Quality:

1. **Schema differences:** missing and additional columns must be reconciled explicitly before integration.
2. **Mixed inferred types:** 42 columns showed type variation across files; parsing and normalization rules should be justified and validated.
3. **Sparse protocol-specific fields:** the notebook's sampled inspection found many file-column combinations with no non-null values in the inspected samples. These may reflect protocol-dependent fields rather than universally invalid data; full-file missingness analysis belongs in the data-quality stage.
4. **Label coverage:** 17 CSV files need a documented labeling decision before supervised learning.
5. **Capture/session independence:** timestamps and packet metadata alone do not prove independent capture sessions. A random row-level split must not be presented as evidence of generalization to unseen capture sessions.
6. **PCAP processing:** the two PCAP files are inventoried but are not included in the CSV row/column profiling.

## 7. Interpretation and recommended handoff

The source collection is substantial and contains both benign and multiple attack-related traffic sources. However, the files are not yet a single model-ready table. The main blockers before reliable model development are explicit label coverage, schema alignment, mixed data types, and defensible validation boundaries.

The next stage should document:
- the approved source files and integration groups;
- how labels will be obtained or whether files without labels will be excluded from supervised training;
- type conversion and missing-value handling rules;
- checks that preserve source provenance and avoid leakage;
- the split strategy and its limitations, especially where capture/session identifiers are unavailable.

## 8. Method and reproducibility note

The figures in this report are transcribed from the recorded outputs of the audited Dataset Overview notebook. The notebook's profiling run reported successful inspection of all 21 CSV files with no profiling errors. This report does not claim that the notebook was re-executed against the current GitHub-hosted LFS objects during report generation. The raw files are tracked separately, and GitHub may display LFS pointer text rather than the underlying dataset bytes when browsing the repository.

Re-run the Dataset Overview notebook against the intended local Git LFS data if the source files change, then update this report and the companion inventory together.
