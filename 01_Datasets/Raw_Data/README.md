# Raw Network IDS Data

This folder stores the original Network IDS source files.

## Organization

- `Benign/` — files currently supplied as benign/normal traffic.
- `Malicious/` — files currently grouped by their supplied attack-category folders.

## Handling rules

- Treat these as source files and do not overwrite them with cleaned or transformed data.
- Preserve original filenames and folder organization unless a documented restructuring is approved.
- Do not assume that folder names alone independently validate packet-level labels.
- The CSV and PCAP source files in this folder are tracked using Git LFS. After cloning the repository, retrieve the actual source files before running the notebooks:

  ```bash
  git lfs install
  git lfs pull
  ```

  A small LFS pointer file is not the dataset itself.

For derived or reduced-size data, use `../Sample_Data/` and document the sampling process.
