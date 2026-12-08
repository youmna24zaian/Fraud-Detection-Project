# Network IDS Dashboard

The Streamlit dashboard presents selected, source-grounded findings from the Network IDS project. It is an offline analytical reporting interface, not a live packet monitor or deployed intrusion-detection service.

## Contents

- `app.py` — Streamlit application entry point.
- `dashboard_logic.py` — reusable filtering helpers.
- `Data/verified_project_summary.json` — reviewed summary data used by the dashboard. Keep the directory capitalization exactly as shown; paths are case-sensitive on Linux.
- `Tests/` — dashboard logic tests and lightweight page/selection smoke checks.
- `.streamlit/config.toml` — Streamlit theme and server configuration.
- `SOURCE_TRACEABILITY.md` — mapping from dashboard/report claims to the source notebooks.

## Environment setup

Run commands from the repository root so that the shared dependency files are used:

```bash
python -m pip install -r requirements.txt
```

For notebook-kernel and development/testing tools:

```bash
python -m pip install -r requirements-dev.txt
```

## Run the dashboard

From the repository root:

```bash
python -m streamlit run 03_Dashboard/app.py
```

Open the local URL printed by Streamlit.

## Tests

Run dashboard logic tests:

```bash
python -m pytest -q 03_Dashboard/Tests
```

Run the lightweight UI smoke scenarios:

```bash
python 03_Dashboard/Tests/run_ui_smoke.py
```

The smoke runner executes page-script branches using a lightweight Streamlit stub. It is not a browser-based UI test. A real local browser launch remains necessary for final runtime sign-off.

## Data and interpretation notes

- The dashboard reads the bundled summary at `Data/verified_project_summary.json`; it does not load or process the raw network datasets.
- Only explicitly labeled records are represented in the supervised-learning summary. Directory names are not treated as independently verified labels.
- Model scores are exploratory random-row holdout results, not evidence of generalization to unseen independent captures.
- The dashboard is not live network monitoring.
- Do not commit Python cache files, local environments, credentials, or generated temporary artifacts.
