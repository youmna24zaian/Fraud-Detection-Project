# Interactive Dashboard

This folder contains the Streamlit application used to present selected Network IDS project results.

## Components

- `app.py` — Streamlit application entry point.
- `dashboard_logic.py` — supporting data-processing and presentation logic.
- `Data/` — reviewed data assets required by the dashboard, such as the verified project summary.
- `Tests/` — dashboard logic tests and UI smoke checks.
- `.streamlit/` — Streamlit configuration, including `config.toml`.

## Install and run

Run these commands from the repository root:

```bash
python -m pip install -r requirements.txt
python -m streamlit run 03_Dashboard/app.py
```

## Development checks

Install development dependencies from the repository root:

```bash
python -m pip install -r requirements-dev.txt
```

Run the dashboard logic tests:

```bash
python -m pytest -q 03_Dashboard/Tests
```

Run the page/selection smoke scenarios:

```bash
python 03_Dashboard/Tests/run_ui_smoke.py
```

The smoke runner checks page-script execution and selected widget branches using a lightweight Streamlit stub. It is not a browser-based UI test; perform a local browser launch check before final runtime sign-off.

Do not upload Python cache files or local environment directories.
