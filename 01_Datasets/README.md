# Datasets

This section contains the source data used by the Network Intrusion Detection System project.

## Structure

- `02_Network_IDS/` — Network IDS dataset files.
  - `Raw_Data/` — original source files, retained without modification.
  - `Sample_Data/` — small, documented samples created for lightweight inspection or demonstration.

## Data handling

- Preserve raw files as received.
- Do not silently rename, overwrite, relabel, or merge source files.
- Document the origin, selection method, and any transformation applied to derived samples.
- Large files may be tracked with Git LFS; retrieve the LFS objects before attempting to read the data.

Dataset provenance and label limitations are documented under `05_Documentation/`.
