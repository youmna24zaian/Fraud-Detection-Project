# Network IDS Dataset

This folder contains the network-traffic data used by the project.

## Contents

- `Raw_Data/` — original benign and malicious traffic files, organized by their current source/folder labels.
- `Sample_Data/` — reviewed, reduced-size samples intended for quick inspection or demonstration.

## Important notes

The current folder names and labels describe how the supplied files are organized; they do not independently establish ground-truth correctness. Refer to the dataset provenance and capture-independence audit before using these labels or selecting a validation strategy.

Keep raw source files unchanged. Place transformed datasets or samples only in clearly identified derived-data locations and document how they were produced.
