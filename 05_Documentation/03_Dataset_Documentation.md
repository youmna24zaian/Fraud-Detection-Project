# Dataset Documentation

## 1. Dataset source and scope

**Dataset:** LSNM2024 Network IDS — Mendeley Data Version 2  
**Source:** [Mendeley Data record](https://data.mendeley.com/datasets/7pzyfvv9jn/2)

The inspected dataset contains 21 CSV files and two PCAP files. The CSV files were included in the tabular inventory, quality audit, EDA sampling, and feature-readiness workflow. The two PCAP files were inventoried but were not parsed as part of the CSV-based workflow.

Raw source files are treated as immutable inputs.

## 2. Inventory

| Inventory item | Recorded result |
|---|---:|
| CSV files | 21 |
| CSV records | 4,543,916 |
| Total CSV size | Approximately 2,041.63 MB |
| Additional PCAP files | 2 |
| Benign-folder CSV files | 1 |
| Malicious-folder CSV files | 20 |
| Benign-folder records | 1,259,470 |
| Malicious-folder records | 3,284,446 |

The benign/malicious totals describe directory organization. They must not be interpreted as verified labels for every record.

## 3. Schema compatibility

The source CSV schemas are not fully identical. Four structural groups were recorded:

| Group | Files | Records | Structural description |
|---|---:|---:|---|
| 1 | 4 | 1,609,652 | Matches the reference schema |
| 2 | 1 | 369,288 | Missing \`frame number\` and \`label\` |
| 3 | 12 | 1,766,477 | Missing \`label\` |
| 4 | 4 | 798,499 | Missing \`label\`; includes additional \`deltatime\` |
| **Total** | **21** | **4,543,916** | |

The schema groups describe structural compatibility, not label reliability. No uncontrolled concatenation was approved. Any future integration must align columns by verified meaning, preserve source paths, and distinguish a column absent from a source schema from a present column containing null values.

## 4. Explicit labels and provenance

Four CSV files contain an explicit \`label\` column; 17 do not. Full-file inspection recorded the following explicit-label totals:

| Explicit label | Records |
|---|---:|
| normal | 1,259,470 |
| MITM-ARP-Spoofing | 96,895 |
| Exploiting-FTP | 135,729 |
| fuzzing | 117,558 |
| **Total** | **1,609,652** |

The EDA/modeling sample contains 8,502 explicitly labeled rows:

| Class | Sample records |
|---|---:|
| normal | 5,000 |
| Exploiting-FTP | 1,357 |
| fuzzing | 1,176 |
| MITM-ARP-Spoofing | 969 |
| **Total** | **8,502** |

The full-file counts and sample counts refer to different populations and must not be mixed. The presence of an explicit label column does not independently verify how labels were assigned. No labels were inferred from folder names or filenames.

## 5. Data-quality audit

The recorded CSV audit covered all 21 files and 4,543,916 rows.

| Quality indicator | Recorded result |
|---|---:|
| Total cells | 274,673,823 |
| Missing cells | 108,561,142 |
| Missing-cell rate | 39.5237% |
| Column/file combinations with missing values | 878 |
| Entirely missing column/file combinations | 210 |
| Mixed inferred dtype flags | 115 |
| Audit errors | 0 |
| Explicit-label read errors | 0 |
| Within-chunk duplicate rows found | 0 |

The audit used chunk-aware reading. Duplicate checks were performed within individual chunks; they do not establish global uniqueness or rule out duplicates across chunk boundaries or across files. Mixed-type flags indicate columns for review, not necessarily invalid records. No raw values were imputed, coerced, deleted, or rewritten during the audit.

Missingness may be protocol-dependent. Replacing all missing values with zero without feature-level semantic review is not justified.

## 6. EDA sample

The EDA process sampled all 21 CSV files using chunk-based reading.

| Setting / result | Value |
|---|---:|
| Chunk size | 100,000 rows |
| Sampling fraction per chunk | 1% |
| Maximum sample per file | 5,000 rows |
| Random state | 42 |
| Combined sample | 47,336 rows |
| Sample columns in the consolidated project report | 66 |
| Sampling failures | 0 |

The EDA sample is a bounded analytical sample, not a replacement for the full dataset. Source metadata such as source file, source category, subdirectory, and relative path supports traceability; it is not automatically a model feature or target.

Numeric plotting eligibility required at least 80% of non-missing sampled values to parse numerically and at least two distinct values. Correlations and IQR outlier flags were examined within source files. Correlation does not prove redundancy, and statistical outliers are not automatically invalid network records.

## 7. Feature-readiness assessment

Step 4 assessed the 47,336-row EDA sample. It did not permanently remove features or implement a final transformation pipeline.

| Indicator | Recorded result |
|---|---:|
| Candidate feature columns | 61 |
| Feature inventory records | 1,281 |
| Exact duplicate feature pairs | 60 |
| Constant feature/file combinations | 225 |
| Present-feature combinations with at least 95% missingness | 391 |
| Structurally absent feature/file combinations | 18 |
| Present-but-all-missing combinations excluded from duplicate comparisons | 283 |
| Special-review rows | 246 |
| Features permanently removed in Step 4 | 0 |

These counts include feature/file-level combinations and should not be interpreted as globally unique feature counts. A field may be constant or highly incomplete in one source while useful in another. Duplicate candidates and special-review fields require semantic review before exclusion.

## 8. Dataset handling decisions

1. Preserve all raw source files.
2. Do not infer target labels from directory or filename semantics.
3. Preserve source-relative paths and source metadata for auditability.
4. Do not concatenate incompatible schemas without a documented alignment strategy.
5. Distinguish structural absence from actual null values.
6. Do not replace missing values uniformly without considering feature meaning.
7. Do not treat chunk-local duplicate checks as a global duplicate audit.
8. Keep PCAP extraction as a separate, documented workflow.
