# Network Intelligence — Interactive IDS Analytics Dashboard

## Run locally (Windows)
1. Extract this folder.
2. Open Command Prompt or PowerShell in this folder.
3. Install dependencies:
   `python -m pip install -r requirements.txt`
4. Start the dashboard:
   `python -m streamlit run app.py`
5. Open the local URL shown in the terminal (usually http://localhost:8501).

Keep the terminal open while using the dashboard. Press Ctrl+C in the terminal to stop it.

## What is interactive
- **Traffic type** slicer: All labeled traffic / Normal only / Attacks only.
- **Attack class** slicer: select the explicitly labeled attack classes.
- **Include Normal traffic** toggle.
- **Models to compare** slicer: filters model comparison charts and tables.
- **Performance metric** selector: switches among Macro F1, Accuracy, Balanced Accuracy, and Weighted F1.
- The Error Analysis confusion matrix and error-pair chart respond to the traffic/class slicers.

## Data integrity notes
This package contains verified summary-level JSON only. It does not contain row-level traffic records, per-source-file records, detailed EDA outputs, feature tables, or confusion matrices for models other than Decision Tree.
Accordingly:
- No Source File slicer is presented.
- Traffic slicers filter the labeled class summaries and the Decision Tree class-level error views only.
- The total Decision Tree error KPI remains fixed at the full test-set total.
- Model metrics remain fixed evaluation results and are not recomputed by traffic slicers.
- This is an offline analytical dashboard, not live network monitoring.

## Visual system
Deep Navy `#080D20`, Midnight Blue `#14264A`, Royal Blue `#315A9B`,
Electric Blue `#647FEA`, Soft Violet `#9275D8`, Lavender `#B69AEF`.
No green or teal palette is used.


## Automated checks (developer verification)
Install development dependencies:
`python -m pip install -r requirements-dev.txt`

Run the filter/data unit tests:
`python -m pytest -q`

Run the page/selection smoke scenarios:
`python tests/run_ui_smoke.py`

The smoke runner uses a lightweight Streamlit API stub to execute every page and selected filter branches. It verifies Python page flow, not browser rendering or real Streamlit widget behavior. A real local browser check is still required for final runtime sign-off.
