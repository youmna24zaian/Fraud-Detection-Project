# Interactive Dashboard

This folder contains the Streamlit application used to present selected Network IDS project results.

## Components

- `app.py` — Streamlit application entry point.
- `dashboard_logic.py` — supporting data-processing and presentation logic.
- `Data/` — reviewed data assets required by the dashboard, such as the verified project summary.
- `Tests/` — dashboard logic tests and UI smoke checks.
- `.streamlit/` — Streamlit configuration, including `config.toml`.

## Running the dashboard

From this folder, after installing the project dependencies, run:

```bash
streamlit run app.py
```

Confirm the actual dependency list and required data files before running. Do not upload Python cache files or local environment directories.
