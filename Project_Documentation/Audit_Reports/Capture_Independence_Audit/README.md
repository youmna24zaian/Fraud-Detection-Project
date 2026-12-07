# Network IDS — Capture Independence Audit

This folder contains two complementary audit stages:

- `Initial_Audit/`: initial file inventory, candidate grouping fields, timestamp ranges, and label-column diagnostics.
- `Deep_Audit/`: full-file integrity checks, row-order temporal gaps, MAC/protocol/packet-info distributions, and minute-level timelines.

## Audit scope

The deep audit processed the four currently selected labeled CSV files:

| Source file | Rows | Current folder-derived label |
|---|---:|---|
| `Benign/normal_data.csv` | 1,259,470 | `normal` |
| `Malicious/ARP-spoof/MITM-ARP Spoofing.csv` | 96,895 | `MITM-ARP-Spoofing` |
| `Malicious/Exploiting FTP/5.csv` | 135,729 | `Exploiting-FTP` |
| `Malicious/Fuzzing/Fuzzing.csv` | 117,558 | `fuzzing` |

## Interpretation and limitations

- The deep audit confirms that the observed label values in each selected file match the expected folder-derived label for all rows. This is a file-integrity check, **not independent validation of ground-truth label semantics**.
- Frame Time and Frame Time (Epoch) are valid and agree within 0.5 seconds for all paired rows in the four files.
- The files cover different date/time windows. This is evidence of distinct recorded time windows, but does not establish independent capture sessions.
- MAC addresses, protocol distributions, packet descriptions, frame-number behavior, and temporal gaps are contextual clues only. None is accepted as a capture/session identifier.
- The Normal file spans 2023-12-07 through 2024-02-26 and contains five frame-number decreases. Its long time span and row-order behavior warrant checking whether it combines multiple capture periods or exported segments.
- The current audit does not prove capture independence and does not authorize a random row-level train/test split.
- Dataset documentation and collection provenance must be checked before treating folder-derived labels as validated ground truth.

## Readiness status

**Capture independence: unresolved. Label semantics: pending source-documentation validation.**

Do not use these audit reports alone to approve model training or claim generalization to unseen capture sessions.

## Report locations

- `Initial_Audit/`: initial diagnostic reports.
- `Deep_Audit/`: seven detailed CSV reports and `README_RESULTS.txt`.

Keep the repository private because reports include network identifiers. Do not upload original packet captures or raw datasets to this documentation folder.
