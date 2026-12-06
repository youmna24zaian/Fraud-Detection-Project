# LSNM2024 Network IDS — Preliminary Dataset Findings

## Scope
This report summarizes a structural scan of the uploaded `LSNM2024 Dataset.zip`. CSV row counts were calculated by reading CSV files in chunks. It is a preliminary dataset inventory, not a claim that the data is ready for model training.

## Archive overview
- ZIP archive size: approximately 213.15 MiB.
- CSV files found: 21.
- Total successfully parsed CSV rows: 4,543,916.
- Total uncompressed size of CSV files: approximately 2.14 GB (decimal units).
- Column counts across CSV files: 59 columns in 1 file(s), 60 columns in 12 file(s), 61 columns in 8 file(s).
- PCAP files found: 2.
- `Dataset-Ready (Use This)/Malicious/Exploiting FTP/FTP-EXP1.pcap`
- `Dataset-Ready (Use This)/Malicious/DOS/DOS.pcap`

## Row counts by folder-derived category
| Category inferred from folder | Rows | Share of CSV rows |
|---|---:|---:|
| Benign / normal | 1,259,470 | 27.72% |
| DOS | 369,288 | 8.13% |
| DDOS RAW | 326,485 | 7.19% |
| DDOS-UDP | 318,209 | 7.00% |
| SQL injection | 287,725 | 6.33% |
| Remote Code Execution | 278,873 | 6.14% |
| ICMP Flood | 240,082 | 5.28% |
| XSS | 217,591 | 4.79% |
| Exploiting FTP | 207,803 | 4.57% |
| DDOS icmp | 199,991 | 4.40% |
| syn flood | 199,949 | 4.40% |
| Port Scanning | 162,319 | 3.57% |
| SSH Brute Force | 139,762 | 3.08% |
| FTP Brute Force | 121,916 | 2.68% |
| Fuzzing | 117,558 | 2.59% |
| ARP-spoof | 96,895 | 2.13% |

## Binary class balance (folder-derived)
- Benign / normal: 1,259,470 rows (27.72%).
- Malicious categories combined: 3,284,446 rows (72.28%).

## Initial data-quality observations
1. CSV schemas are not perfectly identical: files have between 59 and 61 columns. This means concatenating all files requires aligning columns by name.
2. The benign CSV includes a `label` column in the inspected header. The malicious CSV files do not consistently include a common target column, so the notebook derives a provisional `target_class` from the directory name.
3. Packet-level protocol fields are expected to be sparse when they do not apply to every packet. In a preliminary chunk scan of the CSVs, the most frequently missing fields included `HTTP Authorization`, `HTTP Location`, DNS query fields, HTTP cookies/referer, and several protocol-specific fields. Missingness must be interpreted semantically; it should not be filled with zero indiscriminately.
4. The class distribution is uneven. The benign/normal class is the largest single category, and attack categories have different row counts. Multiclass modeling may therefore require class-wise evaluation and possibly imbalance-aware methods.
5. Two `.pcap` files are present but are outside the CSV-focused notebook's current analysis scope.

## Methodological cautions
- Folder names are provisional labels, not independently validated ground truth.
- Some fields (packet numbers, frame numbers, timestamps, stream identifiers, addresses, and descriptive `Info` text) may act as identifiers or leak capture context. Review them before modeling.
- The row count reflects rows successfully parsed by pandas with malformed lines skipped; review parser warnings or malformed lines if strict accounting is required.
- Sample-based plots and numeric summaries in the notebook are not full-dataset estimates unless explicitly described otherwise.
- Duplicate packets may be legitimate repeated traffic or capture artifacts; do not remove them automatically.

## Files supplied alongside this report
- `LSNM2024_Network_IDS_EDA.ipynb` — annotated EDA notebook with executable code and plots.
- `LSNM2024_Dataset_Inventory.csv` — per-file row counts, column counts, size, and folder-derived category.
