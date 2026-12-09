# Dashboard Guide

## 1. Purpose and scope

The Network IDS dashboard is an offline Streamlit analytics interface for presenting selected project summaries. It is not a live packet monitor, network sensor, real-time IDS, or deployed intrusion-prevention system.

The dashboard reads the packaged summary file:

\`03_Dashboard/Data/verified_project_summary.json\`

It does not load the raw CSV files, PCAP packets, or row-level traffic records.

## 2. Application structure

| File / folder | Responsibility |
|---|---|
| \`03_Dashboard/app.py\` | Streamlit entry point, data loading, page layout, sidebar controls, charts, tables, and KPIs |
| \`03_Dashboard/dashboard_logic.py\` | Pure filtering functions separated from the Streamlit presentation layer |
| \`03_Dashboard/Data/verified_project_summary.json\` | Aggregated project counts, metrics, confusion matrix, errors, and limitations |
| \`03_Dashboard/Tests/\` | Logic unit tests and lightweight page/selection smoke runner |
| \`03_Dashboard/.streamlit/config.toml\` | Streamlit theme and server configuration |
| \`03_Dashboard/SOURCE_TRACEABILITY.md\` | Mapping between dashboard claims and workflow notebooks |

The application uses Streamlit, pandas, Plotly Express, Plotly Graph Objects, and Python's JSON/pathlib functionality. The visual theme uses dark navy, blue, and violet accents.

## 3. Dashboard pages

### 3.1 Executive Overview

Shows raw dataset records, original CSV count, explicitly labeled records, holdout size, leading model, Macro F1, Balanced Accuracy, model comparison, and labeled traffic composition. An evaluation warning explains that the scores do not establish independent-capture performance.

### 3.2 Dataset & Traffic

Shows raw dataset size, EDA sample size, explicit-label file coverage, and the class distribution of the labeled sample. It warns that 17 of the 21 CSV files were not assigned inferred labels.

The packaged data is aggregated; this page does not support row-level or source-file drill-down.

### 3.3 Model Performance

Compares the four baseline classifiers. The metric selector supports:
- Macro F1
- Accuracy
- Balanced Accuracy
- Weighted F1

The model selector filters the displayed model chart and table. Decision Tree ranked first by Macro F1 in the recorded comparison. The page notes that the same holdout was used for model comparison and selection.

### 3.4 Error Analysis

Displays the Decision Tree confusion matrix and visible misclassification pairs. Class filters are applied consistently to matrix rows/columns and error pairs.

The full-test Decision Tree error KPI remains fixed at 30 errors (1.7637% error rate), even when the visible class selection changes. The KPI describes the full holdout, not only the currently displayed subset.

### 3.5 Methodology & Limits

Summarizes the labeled dataset, stratified train/test split, number of classes and models, data coverage, and limitations from the bundled summary. It provides interpretation and provenance guidance.

## 4. Sidebar controls

| Control | Behavior |
|---|---|
| Workspace | Navigates among the five dashboard pages |
| Traffic type | Shows all labeled traffic, normal only, or attacks only |
| Attack class | Selects one or more explicitly labeled attack classes |
| Include Normal traffic | Includes or excludes the normal class where applicable |
| Models to compare | Filters model comparison displays |
| Performance metric | Selects the metric used to rank and plot models on the Model Performance page |

There is no source-file slicer because the dashboard package contains aggregate summary values rather than reliable row-level source-file records for every view.

## 5. Launch the dashboard

From the repository root:

\`\`\`bash
python -m pip install -r requirements.txt
python -m streamlit run 03_Dashboard/app.py
\`\`\`

Open the local URL printed by Streamlit. The bundled summary JSON must remain at its expected relative path and retain its filename.

## 6. Automated tests

Run logic unit tests:

\`\`\`bash
python -m pytest -q 03_Dashboard/Tests
\`\`\`

Run page/selection smoke scenarios:

\`\`\`bash
python 03_Dashboard/Tests/run_ui_smoke.py
\`\`\`

Recorded validation reports nine logic tests passed and ten page/selection smoke scenarios passed. The smoke scenarios execute page-script branches with a lightweight Streamlit stub. They do not validate actual browser rendering or real Streamlit widget behavior.

## 7. Manual browser acceptance checklist

After launching the application locally:

- Confirm that the app opens without a Python traceback.
- Confirm that the sidebar and all five pages render.
- Navigate through Executive Overview, Dataset & Traffic, Model Performance, Error Analysis, and Methodology & Limits.
- Change Traffic type among all labeled traffic, normal only, and attacks only.
- Select one attack class and then clear the attack selection.
- Toggle Include Normal traffic.
- Select one model and then clear the model selection.
- Change the performance metric and confirm that the chart/table update.
- Confirm that the full-test Decision Tree error KPI remains fixed while class-filtered error views change.
- Confirm that evaluation warnings and limitations remain visible.

**Status:** a real local browser launch and manual acceptance run remain pending. Do not mark browser validation as passed based only on the stub-based smoke tests.
