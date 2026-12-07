# Network IDS — Dataset Provenance and Label Validation Status

**Status date:** 2026-12-07  
**Dataset under review:** LSNM2024 — Large-Scale Network Cyberattacks Multiclass Dataset 2024  
**Current decision:** Model-training readiness remains blocked.

## 1. Purpose

This review separates three questions that must not be conflated:

1. **File integrity:** Do the selected CSV files contain internally consistent values?
2. **Label validity:** Do the labels represent the attack/benign ground truth described by the dataset authors?
3. **Capture independence:** Can evaluation be split by independent capture/session groups rather than by randomly splitting correlated rows?

Passing the first question does not establish the second or third.

## 2. Dataset source references

The project has previously identified the following source references:

- Mendeley Data, LSNM2024, Version 2: https://data.mendeley.com/datasets/7pzyfvv9jn/2
- IEEE Xplore paper, DOI 10.1109/ICICS63486.2024.10638287: https://doi.org/10.1109/ICICS63486.2024.10638287
- TechRxiv paper, DOI 10.36227/techrxiv.175459955.56010835/v1: https://doi.org/10.36227/techrxiv.175459955.56010835/v1

These are retained as source leads from the project record. Their current page contents and the exact correspondence between the published release and the local CSV files have **not yet been independently re-opened and verified in this review**. Do not treat dataset-level headline figures previously noted in project discussions (approximately 6 million records and 60 features) as verified properties of the four selected local files.

## 3. Selected local files

The Deep Capture Independence Audit processed these four files:

| File | Rows | Observed label value | Timestamp range (UTC) |
|---|---:|---|---|
| `Benign/normal_data.csv` | 1,259,470 | `normal` | 2023-12-07 11:40:57.663871 to 2024-02-26 13:00:15.924070 |
| `Malicious/ARP-spoof/MITM-ARP Spoofing.csv` | 96,895 | `MITM-ARP-Spoofing` | 2023-12-03 18:02:42.889130 to 18:17:34.291350 |
| `Malicious/Exploiting FTP/5.csv` | 135,729 | `Exploiting-FTP` | 2023-11-14 15:05:38.121041 to 15:14:52.306106 |
| `Malicious/Fuzzing/Fuzzing.csv` | 117,558 | `fuzzing` | 2023-11-20 17:07:45.527962 to 17:16:28.940110 |

The row counts and timestamp ranges above are from the repository's Deep Audit report `01_file_and_label_integrity.csv`.

## 4. What the audit establishes

- All four selected files were read completely by the audit.
- Every row's observed label value matched the audit's expected folder-derived label; no other or null label values were reported.
- Frame Time and Frame Time (Epoch) were valid for every row, and all paired timestamps were within 0.5 seconds.
- The four files have distinct recorded time windows.
- The Normal file spans a much longer calendar period than the three attack files and has five frame-number decreases.
- The two MAC addresses previously identified across all four files are contextual evidence of shared or recurring network infrastructure, not proof that the files belong to one capture or to independent captures.

## 5. What the audit does not establish

- It does not independently verify that the attack labels match the actual attack activity in the original packet captures.
- It does not prove that the folder-derived labels are the dataset authors' official ground-truth labels.
- It does not establish capture/session boundaries or prove independence between files.
- Temporal gaps, frame-number behavior, MAC addresses, protocol distributions, and TCP Stream values are not accepted as capture identifiers.
- A random row-level split would not resolve these uncertainties and could produce optimistic, capture-specific evaluation.

## 6. Current readiness decision

| Requirement | Status | Reason |
|---|---|---|
| Selected-file read/integrity checks | Pass | All four files fully processed; observed labels consistent within each file |
| Timestamp consistency | Pass | Frame Time and Epoch agree within 0.5 seconds |
| Official label semantics | Pending | Must be checked against the dataset documentation/paper and original labeling methodology |
| Local-file-to-release correspondence | Pending | Need to confirm these exact files are part of the cited LSNM2024 release and identify their official scenario names |
| Capture/session provenance | Unresolved | No trustworthy capture/session ID or metadata has been established |
| Group-aware evaluation split | Blocked | No defensible group identifier is currently available |
| Model training for defensible evaluation | Blocked | Training/evaluation design must not rely on an unverified random row split |

## 7. Required evidence to close the gate

The next review must obtain and record:

1. The official dataset description and release/version metadata.
2. The authors' definition of each class and the labeling procedure.
3. The mapping from the local filenames to official scenario/attack names.
4. The capture methodology: dates, devices/hosts, network topology, attack execution windows, and whether benign traffic is collected separately or continuously.
5. Original PCAP names, capture logs, scenario manifests, or other author-provided identifiers that can define independent groups.
6. If capture IDs are unavailable, an explicit limitation and a revised evaluation protocol justified by the available evidence. A random row split must not be presented as evidence of generalization to unseen captures.

## 8. Next action

Continue with source-document verification and file-to-release mapping. Once the official documentation is available for inspection, update this report with exact quotations/page references and a defensible label mapping. Only then decide whether additional metadata or independent captures are required.

---
**Important:** This is a status and evidence-tracking report, not a claim that the labels or capture independence have been validated.


## 9. Repository availability check (2026-12-07)

The current GitHub tree was inspected. The four selected CSVs are represented in GitHub by Git LFS pointer files, not readable CSV contents. The pointer metadata confirms the stored object sizes:

| File | LFS object size |
|---|---:|
| `Benign/normal_data.csv` | 535,153,489 bytes |
| `Malicious/ARP-spoof/MITM-ARP Spoofing.csv` | 26,697,203 bytes |
| `Malicious/Exploiting FTP/5.csv` | 52,896,670 bytes |
| `Malicious/Fuzzing/Fuzzing.csv` | 52,881,054 bytes |

This is consistent with the repository instruction to install Git LFS and pull the actual objects. The CSV data itself was analyzed locally for the prior audit; GitHub's pointer files cannot be used to independently re-run that analysis.

The repository tree currently contains the dataset folders and audit documentation, but does not contain the `02_Research/`, `04_Notebooks/`, or source-link file listed in the root README. No dataset README, author-provided scenario manifest, capture log, or source paper PDF was found in the tracked repository tree during this check.

**Implication:** the project record contains the source URLs, but the official dataset documentation and paper contents are not currently available as tracked files for evidence-based extraction. The provenance and label-validation gate therefore remains open.

## 10. Exact input needed to complete source verification

Obtain the Version 2 dataset description/README and the paper PDF associated with the Mendeley record. Save them locally (they do not need to be committed to the public repository). The next analysis should extract:

- official class names and definitions;
- per-scenario file names and label mapping;
- capture date/time and capture-session methodology;
- whether benign and malicious traffic were recorded in separate scenarios or mixed captures;
- PCAP/CSV correspondence and any provided session identifiers.

Do not upload raw PCAPs or sensitive network captures to GitHub. A PDF or README containing dataset documentation is sufficient for the next review.
