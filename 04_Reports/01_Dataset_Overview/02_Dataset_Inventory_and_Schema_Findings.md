# Dataset File Inventory and Schema Findings

**Source:** Recorded outputs from `02_Notebooks/01_Dataset_Overview_Audited.ipynb`  
**Scope:** 21 CSV files and 2 PCAP files in the raw Network IDS collection  
**Note:** File sizes and row/column counts below reflect the audited notebook snapshot. PCAP files were inventoried but not row-profiled.

## 1. CSV inventory

| Category | Source subdirectory | File name | Rows | Columns | Size (MB) |
|---|---|---|---:|---:|---:|
| Benign | — | `normal_data.csv` | 1,259,470 | 61 | 510.36 |
| Malicious | FTP Brute Force | `10.csv` | 121,916 | 60 | 62.46 |
| Malicious | SSH Brute Force | `12.csv` | 139,762 | 60 | 69.55 |
| Malicious | DDOS-UDP | `3.csv` | 318,209 | 60 | 144.66 |
| Malicious | Exploiting FTP | `5.csv` | 135,729 | 61 | 50.45 |
| Malicious | Port Scanning | `6.csv` | 162,319 | 60 | 84.06 |
| Malicious | Remote Code Execution | `7.csv` | 278,873 | 60 | 147.92 |
| Malicious | XSS | `9.csv` | 2,128 | 60 | 1.29 |
| Malicious | DDOS icmp | `DDOS ICMP.csv` | 199,991 | 61 | 73.36 |
| Malicious | DDOS RAW | `DDOSRAW.csv` | 326,485 | 61 | 175.40 |
| Malicious | DOS | `DOS_csvvvv.csv` | 369,288 | 59 | 142.95 |
| Malicious | Exploiting FTP | `FTP_EXP1.csv` | 72,074 | 61 | 36.33 |
| Malicious | Fuzzing | `Fuzzing.csv` | 117,558 | 61 | 50.43 |
| Malicious | ICMP Flood | `ICMP-Flood.csv` | 240,082 | 60 | 110.86 |
| Malicious | ARP-spoof | `MITM-ARP Spoofing.csv` | 96,895 | 61 | 25.46 |
| Malicious | SQL injection | `SQL Injection.csv` | 271 | 60 | 0.15 |
| Malicious | SQL injection | `SQL-Injection2.csv` | 17,868 | 60 | 9.96 |
| Malicious | SQL injection | `SQLinjection-UPDATED.csv` | 269,586 | 60 | 148.93 |
| Malicious | syn flood | `SYN-Flood.csv` | 199,949 | 61 | 81.27 |
| Malicious | XSS | `XSS-1.csv` | 2,318 | 60 | 1.25 |
| Malicious | XSS | `XSS-2.csv` | 213,145 | 60 | 114.53 |

## 2. PCAP inventory

| Category | Source subdirectory | File name | Size (MB) | CSV row profiling |
|---|---|---|---:|---|
| Malicious | DOS | `DOS.pcap` | 146.70 | Not applicable |
| Malicious | Exploiting FTP | `FTP-EXP1.pcap` | 11.90 | Not applicable |

## 3. Inventory totals

| Metric | Recorded value |
|---|---:|
| Total source files | 23 |
| CSV files | 21 |
| PCAP files | 2 |
| Benign source files | 1 |
| Malicious source files | 22 |
| CSV records | 4,543,916 |
| CSV storage size | 2,041.63 MB |
| PCAP storage size | 158.61 MB |
| Total inventoried size | 2,200.24 MB |

The benign/malicious file counts describe the source directory organization. They should not be treated as a complete verified row-level label distribution.

## 4. Schema compatibility findings

- Column counts: 59, 60, or 61.
- Unique column names across files: 62.
- Columns common to all 21 CSV files: 59.
- Files with an explicit `label` column: 4.
- Files without an explicit `label` column: 17.
- Files containing the additional `deltatime` column: 4.
- Files missing `frame number`: 1 (`DOS_csvvvv.csv`).
- Columns with varying inferred data types: 42.
- The shared columns' relative order matched across all 21 files.
- The audited notebook identified four schema-based integration groups.

### Label-bearing CSV files

| File | Observed label | Rows |
|---|---|---:|
| `normal_data.csv` | `normal` | 1,259,470 |
| `MITM-ARP Spoofing.csv` | `MITM-ARP-Spoofing` | 96,895 |
| `5.csv` | `Exploiting-FTP` | 135,729 |
| `Fuzzing.csv` | `fuzzing` | 117,558 |

The four observed label values each accounted for 100% of the records in their respective files in the recorded scan. The labeling methodology and provenance were not independently verified by the inspected local documentation.

## 5. Data integration caution

Do not concatenate all CSV files solely because most columns look similar. Integration must account for the missing `label` column, the additional `deltatime` column, the missing `frame number` field, column order, and mixed inferred types. Any labels assigned from directory names or filenames must be explicitly documented as inferred labels, not verified source labels.
