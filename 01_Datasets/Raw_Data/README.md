# Raw Network IDS Data

This folder stores the original Network IDS source files.

## Organization

- `Benign/` — files currently supplied as benign/normal traffic.
- `Malicious/` — files currently grouped by their supplied attack-category folders.

## Handling rules

- Treat these as source files and do not overwrite them with cleaned or transformed data.
- Preserve original filenames and folder organization unless a documented restructuring is approved.
- Do not assume that folder names alone independently validate packet-level labels.
- Large files may be stored using Git LFS. A small LFS pointer is not the actual dataset; Git LFS must be installed and the objects retrieved.

For derived or reduced-size data, use `../Sample_Data/` and document the sampling process.
