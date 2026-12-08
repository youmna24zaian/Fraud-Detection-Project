import json
from pathlib import Path

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

from dashboard_logic import (
    filter_confusion_matrix,
    filter_error_pairs,
    filter_records,
    get_visible_classes,
)

ROOT = Path(__file__).parent
DATA = json.loads((ROOT / "data" / "verified_project_summary.json").read_text(encoding="utf-8"))

# ----------------------------- Page setup -----------------------------------
st.set_page_config(
    page_title="Network Intelligence | IDS Analytics",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ----------------------------- Design system -------------------------------
COLORS = {
    "deep": "#080D20",
    "midnight": "#14264A",
    "royal": "#315A9B",
    "electric": "#647FEA",
    "violet": "#9275D8",
    "lavender": "#B69AEF",
    "white": "#F4F6FF",
    "muted": "#AAB4D0",
    "line": "rgba(182,154,239,.20)",
    "panel": "rgba(20,38,74,.72)",
}
CHART_COLORS = [COLORS["electric"], COLORS["violet"], COLORS["lavender"], COLORS["royal"]]

st.markdown(
    f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
    :root {{
      --deep:{COLORS['deep']}; --midnight:{COLORS['midnight']};
      --royal:{COLORS['royal']}; --electric:{COLORS['electric']};
      --violet:{COLORS['violet']}; --lavender:{COLORS['lavender']};
      --white:{COLORS['white']}; --muted:{COLORS['muted']};
    }}
    html, body, [class*="css"] {{ font-family: Inter, sans-serif; }}
    .stApp {{
      background:
        radial-gradient(ellipse at 12% 0%, rgba(49,90,155,.26), transparent 34%),
        radial-gradient(ellipse at 92% 8%, rgba(146,117,216,.17), transparent 30%),
        linear-gradient(135deg, #080D20 0%, #0B1430 48%, #101936 100%);
      color: var(--white);
    }}
    [data-testid="stHeader"] {{ background: rgba(8,13,32,.72); }}
    [data-testid="stSidebar"] {{
      background: linear-gradient(180deg, #101B3A 0%, #0B1430 100%);
      border-right: 1px solid rgba(182,154,239,.18);
    }}
    [data-testid="stSidebar"] > div {{ padding-top: 1.4rem; }}
    .block-container {{ max-width: 1540px; padding-top: 1.6rem; padding-bottom: 3rem; }}
    h1,h2,h3,h4 {{ color: #F4F6FF !important; letter-spacing: -.025em; }}
    p, label, .stMarkdown, [data-testid="stCaptionContainer"] {{ color: #D7DDF1; }}
    [data-testid="stMetric"] {{
      background: linear-gradient(145deg, rgba(31,54,101,.78), rgba(17,29,61,.86));
      border: 1px solid rgba(146,117,216,.27);
      border-radius: 18px; padding: 17px 19px;
      box-shadow: 0 12px 34px rgba(0,0,0,.18);
      transition: transform .22s ease, border-color .22s ease, box-shadow .22s ease;
      min-height: 118px;
    }}
    [data-testid="stMetric"]:hover {{
      transform: translateY(-3px); border-color: rgba(182,154,239,.65);
      box-shadow: 0 16px 38px rgba(52,73,145,.25);
    }}
    [data-testid="stMetricLabel"] {{ color: #B8C3E2 !important; font-size: .84rem; }}
    [data-testid="stMetricValue"] {{ color: #FFFFFF !important; font-weight: 800; }}
    [data-testid="stMetricDelta"] {{ color: #B69AEF !important; }}
    div[data-testid="stPlotlyChart"], div[data-testid="stDataFrame"] {{
      background: rgba(15,27,57,.58); border: 1px solid rgba(146,117,216,.20);
      border-radius: 18px; padding: 9px;
      box-shadow: 0 10px 30px rgba(0,0,0,.12);
    }}
    div[data-testid="stVerticalBlockBorderWrapper"] {{
      border-color: rgba(146,117,216,.23) !important; border-radius: 18px;
      background: rgba(20,38,74,.32);
    }}
    .hero {{
      position:relative; overflow:hidden; border-radius:24px; padding:28px 30px;
      background: linear-gradient(115deg, rgba(20,38,74,.96), rgba(49,90,155,.60) 58%, rgba(146,117,216,.34));
      border:1px solid rgba(182,154,239,.35);
      box-shadow: 0 18px 50px rgba(0,0,0,.22);
      animation: riseIn .65s ease both;
    }}
    .hero:after {{
      content:""; position:absolute; width:270px; height:270px; right:-70px; top:-145px;
      border-radius:50%; border:1px solid rgba(182,154,239,.25);
      box-shadow:0 0 0 24px rgba(182,154,239,.035),0 0 0 52px rgba(182,154,239,.025);
    }}
    .eyebrow {{ color:#C9B9F4; text-transform:uppercase; letter-spacing:2.5px; font-size:.72rem; font-weight:800; }}
    .hero-title {{ font-size:clamp(1.8rem,3vw,2.7rem); font-weight:800; color:#fff; margin:.35rem 0; }}
    .hero-copy {{ color:#D7DDF1; max-width:760px; font-size:.98rem; }}
    .section-tag {{ color:#B69AEF; text-transform:uppercase; letter-spacing:2px; font-size:.72rem; font-weight:800; margin-bottom:.25rem; }}
    .muted {{ color:#AAB4D0; font-size:.88rem; }}
    .pill {{
      display:inline-block; border:1px solid rgba(182,154,239,.35);
      color:#D7CCFF; background:rgba(146,117,216,.13); padding:5px 10px;
      border-radius:99px; font-size:.72rem; font-weight:700; letter-spacing:.04em;
    }}
    .side-brand {{ font-size:1.1rem; font-weight:800; letter-spacing:.08em; color:#fff; }}
    .side-sub {{ color:#AAB4D0; font-size:.68rem; letter-spacing:.17em; }}
    .filter-note {{
      padding:10px 12px; border-radius:12px; background:rgba(100,127,234,.10);
      border:1px solid rgba(100,127,234,.24); color:#C9D2F3; font-size:.78rem;
    }}
    .stButton button, .stDownloadButton button {{
      border-radius:12px; border:1px solid rgba(182,154,239,.35);
      background:linear-gradient(110deg,#315A9B,#647FEA); color:white;
      font-weight:700; transition:all .2s ease;
    }}
    .stButton button:hover, .stDownloadButton button:hover {{
      border-color:#B69AEF; box-shadow:0 0 22px rgba(100,127,234,.3); transform:translateY(-1px);
    }}
    div[data-baseweb="select"] > div, .stMultiSelect [data-baseweb="select"] > div {{
      background-color:rgba(20,38,74,.88); border-color:rgba(146,117,216,.35);
    }}
    [data-testid="stRadio"] label, [data-testid="stCheckbox"] label {{ color:#D7DDF1 !important; }}
    hr {{ border-color:rgba(182,154,239,.16); margin:1.3rem 0; }}
    @keyframes riseIn {{ from {{opacity:0; transform:translateY(10px)}} to {{opacity:1; transform:translateY(0)}} }}
    @media (prefers-reduced-motion: reduce) {{ *, *:before, *:after {{ animation:none !important; transition:none !important; }} }}
    </style>
    """,
    unsafe_allow_html=True,
)

# ----------------------------- Data frames ----------------------------------
MODEL_DF = pd.DataFrame(DATA["models"])
CLASS_DF = pd.DataFrame(DATA["labeled_class_counts"])
CLASS_ORDER = DATA["decision_tree_confusion_matrix"]["labels"]
CM_FULL = pd.DataFrame(
    DATA["decision_tree_confusion_matrix"]["values"],
    index=CLASS_ORDER,
    columns=CLASS_ORDER,
)
ERROR_DF = pd.DataFrame(DATA["decision_tree_errors"])

# ----------------------------- Helpers --------------------------------------
def plot_theme(fig, title=None, height=390):
    fig.update_layout(
        title=dict(text=title, x=0.02, xanchor="left", font=dict(size=16, color=COLORS["white"])),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Inter, sans-serif", color="#D7DDF1", size=12),
        margin=dict(l=18, r=22, t=62, b=22),
        height=height,
        transition=dict(duration=450, easing="cubic-in-out"),
        hoverlabel=dict(bgcolor="#14264A", bordercolor="#9275D8", font_color="#FFFFFF"),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
    )
    fig.update_xaxes(gridcolor="rgba(170,180,208,.10)", zerolinecolor="rgba(170,180,208,.12)")
    fig.update_yaxes(gridcolor="rgba(170,180,208,.10)", zerolinecolor="rgba(170,180,208,.12)")
    return fig

def fmt_pct(value):
    return f"{value:.2f}%"

def section_header(kicker, title, description=None):
    st.markdown(f'<div class="section-tag">{kicker}</div>', unsafe_allow_html=True)
    st.subheader(title)
    if description:
        st.markdown(f'<div class="muted">{description}</div>', unsafe_allow_html=True)

# ----------------------------- Sidebar --------------------------------------
with st.sidebar:
    st.markdown('<div class="side-brand">◈ NETWORK INTELLIGENCE</div>', unsafe_allow_html=True)
    st.markdown('<div class="side-sub">CYBER THREAT ANALYTICS</div>', unsafe_allow_html=True)
    st.markdown("---")
    page = st.radio(
        "WORKSPACE",
        ["Executive Overview", "Dataset & Traffic", "Model Performance", "Error Analysis", "Methodology & Limits"],
        label_visibility="visible",
    )
    st.markdown("---")
    st.markdown("**INTERACTIVE SLICERS**")
    st.caption("These filters update the relevant charts and tables.")
    traffic_scope = st.radio(
        "Traffic type",
        ["All labeled traffic", "Normal only", "Attacks only"],
        index=0,
        help="Applies to labeled traffic composition and class-focused error analysis, not to the fixed model holdout metrics.",
    )
    all_attack_classes = [c for c in CLASS_DF["class"].tolist() if c.lower() != "normal"]
    selected_attacks = st.multiselect(
        "Attack class",
        options=all_attack_classes,
        default=all_attack_classes,
        help="Choose one or more explicitly labeled attack classes.",
    )
    include_normal = st.checkbox("Include Normal traffic", value=True)
    selected_models = st.multiselect(
        "Models to compare",
        options=MODEL_DF["model"].tolist(),
        default=MODEL_DF["model"].tolist(),
        help="Filters model comparison charts and tables.",
    )
    st.markdown('<div class="filter-note">No source-file slicer is shown because the uploaded dashboard package contains summary metrics, not row-level source-file records.</div>', unsafe_allow_html=True)
    st.markdown("---")
    st.markdown('<span class="pill">OFFLINE ANALYTICS</span>', unsafe_allow_html=True)
    st.caption("This dashboard analyzes completed project results. It is not live network monitoring.")
    st.caption("STEP 7 · DASHBOARD & FINAL REPORTING")

# ----------------------------- Filter logic ---------------------------------
visible_classes = get_visible_classes(traffic_scope, selected_attacks, include_normal)
filtered_classes = pd.DataFrame(filter_records(CLASS_DF.to_dict("records"), "class", visible_classes))
filtered_models = pd.DataFrame(filter_records(MODEL_DF.to_dict("records"), "model", selected_models))
filtered_errors = pd.DataFrame(filter_error_pairs(ERROR_DF.to_dict("records"), visible_classes))

# ----------------------------- Hero -----------------------------------------
st.markdown(
    """
    <div class="hero">
      <div class="eyebrow">Network intrusion detection · Step 7</div>
      <div class="hero-title">Network Intelligence</div>
      <div class="hero-copy">An interactive analytics workspace for dataset composition, baseline model performance, and prediction error patterns.</div>
    </div>
    """,
    unsafe_allow_html=True,
)
st.write("")

# ----------------------------- Pages ----------------------------------------
if page == "Executive Overview":
    section_header("COMMAND CENTER", "Executive Overview", "Verified project indicators and baseline model highlights.")
    a, b, c, d = st.columns(4)
    a.metric("Raw dataset records", f'{DATA["raw_dataset"]["rows"]:,}')
    b.metric("Original CSV files", f'{DATA["raw_dataset"]["csv_files"]:,}')
    c.metric("Explicitly labeled records", f'{DATA["labeled_dataset"]["rows"]:,}')
    d.metric("Holdout observations", f'{DATA["evaluation"]["test_rows"]:,}')
    st.write("")
    best = MODEL_DF.sort_values("macro_f1", ascending=False).iloc[0]
    x, y, z = st.columns(3)
    x.metric("Top model · Macro F1", best["model"])
    y.metric("Best Macro F1", fmt_pct(best["macro_f1"]))
    z.metric("Best Balanced Accuracy", fmt_pct(best["balanced_accuracy"]))
    st.write("")
    left, right = st.columns([1.45, 1])
    with left:
        section_header("MODEL SNAPSHOT", "Baseline model comparison", "The model slicer in the sidebar controls the models shown.")
        if filtered_models.empty:
            st.info("Select at least one model in the sidebar to display the comparison.")
        else:
            chart_data = filtered_models.sort_values("macro_f1", ascending=True)
            fig = px.bar(
                chart_data, x="macro_f1", y="model", orientation="h", text="macro_f1",
                color="macro_f1", color_continuous_scale=[COLORS["royal"], COLORS["electric"], COLORS["lavender"]],
                range_x=[0, 103], labels={"macro_f1": "Macro F1 (%)", "model": ""},
            )
            fig.update_traces(texttemplate="%{text:.2f}%", textposition="outside", marker_line_width=0)
            fig.update_coloraxes(showscale=False)
            plot_theme(fig, "Macro F1 by selected model", 370)
            st.plotly_chart(fig, use_container_width=True)
    with right:
        section_header("TRAFFIC SNAPSHOT", "Labeled traffic mix", "Responds to the traffic and class slicers.")
        if filtered_classes.empty:
            st.info("The current traffic slicers exclude all classes.")
        else:
            fig = px.pie(
                filtered_classes, names="class", values="records", hole=.68,
                color_discrete_sequence=CHART_COLORS,
            )
            fig.update_traces(textposition="outside", textinfo="percent+label", pull=[.035] * len(filtered_classes))
            plot_theme(fig, "Selected labeled classes", 370)
            st.plotly_chart(fig, use_container_width=True)
    st.info("Evaluation scores are exploratory random-row holdout results. They do not establish performance on independent capture files.")

elif page == "Dataset & Traffic":
    section_header("DATA EXPLORER", "Dataset & Traffic Composition", "Use the sidebar slicers to explore the explicitly labeled portion of the dataset.")
    c1, c2, c3 = st.columns(3)
    c1.metric("Raw rows · 21 CSV files", f'{DATA["raw_dataset"]["rows"]:,}')
    c2.metric("EDA sample rows", f'{DATA["eda"]["sample_rows"]:,}')
    c3.metric("Files with explicit labels", f'{DATA["labeled_dataset"]["explicit_label_files"]} / {DATA["raw_dataset"]["csv_files"]}')
    st.write("")
    if filtered_classes.empty:
        st.warning("No classes are currently selected. Adjust the traffic slicers in the sidebar.")
    else:
        left, right = st.columns([1.25, 1])
        with left:
            fig = px.bar(
                filtered_classes.sort_values("records", ascending=True),
                x="records", y="class", orientation="h", text="records",
                color="class", color_discrete_sequence=CHART_COLORS,
                labels={"records": "Labeled records", "class": "Traffic class"},
            )
            fig.update_traces(textposition="outside")
            fig.update_layout(showlegend=False)
            plot_theme(fig, "Labeled records by selected class", 410)
            st.plotly_chart(fig, use_container_width=True)
        with right:
            fig = px.pie(filtered_classes, names="class", values="records", hole=.62,
                         color_discrete_sequence=CHART_COLORS)
            fig.update_traces(textinfo="percent+label", textposition="outside")
            plot_theme(fig, "Share of selected labeled traffic", 410)
            st.plotly_chart(fig, use_container_width=True)
        st.dataframe(
            filtered_classes.rename(columns={"class": "Traffic class", "records": "Records"})
            .sort_values("Records", ascending=False),
            use_container_width=True, hide_index=True,
        )
    st.warning("Only 4 of the 21 CSV files had explicit labels. The 17 unlabeled files were not assigned labels from folder or filename assumptions.")
    st.caption("The current package contains class-level summary counts, not individual traffic rows or source-file-level records. Therefore source-file and row-level slicers are not available in this build.")

elif page == "Model Performance":
    section_header("MODEL LAB", "Model Performance", "Compare the four baseline models using the same 1,701-row holdout partition.")
    metric_options = {
        "Macro F1": "macro_f1",
        "Accuracy": "accuracy",
        "Balanced Accuracy": "balanced_accuracy",
        "Weighted F1": "weighted_f1",
    }
    chosen_metric_label = st.selectbox("Performance metric", list(metric_options.keys()), index=0)
    chosen_metric = metric_options[chosen_metric_label]
    if filtered_models.empty:
        st.info("Select at least one model in the sidebar.")
    else:
        ranked = filtered_models.sort_values(chosen_metric, ascending=True)
        fig = px.bar(
            ranked, x=chosen_metric, y="model", orientation="h", text=chosen_metric,
            color=chosen_metric,
            color_continuous_scale=[COLORS["royal"], COLORS["electric"], COLORS["lavender"]],
            range_x=[0, 103], labels={chosen_metric: f"{chosen_metric_label} (%)", "model": ""},
        )
        fig.update_traces(texttemplate="%{text:.2f}%", textposition="outside")
        fig.update_coloraxes(showscale=False)
        plot_theme(fig, f"{chosen_metric_label} · selected models", 420)
        st.plotly_chart(fig, use_container_width=True)
        display = ranked.rename(columns={
            "model": "Model", "accuracy": "Accuracy (%)",
            "balanced_accuracy": "Balanced Accuracy (%)",
            "macro_f1": "Macro F1 (%)", "weighted_f1": "Weighted F1 (%)",
        })
        st.dataframe(
            display.style.format({c: "{:.4f}" for c in display.columns if c != "Model"}),
            use_container_width=True, hide_index=True,
        )
    st.caption("Decision Tree ranked first by Macro F1 in this comparison. The same holdout set was used to compare and select models, so the selected score is not an untouched final estimate.")

elif page == "Error Analysis":
    section_header("ERROR INTELLIGENCE", "Decision Tree · Error Analysis", "Filter the visible class combinations using the traffic slicers.")
    st.caption("Confusion matrix rows are actual classes; columns are predicted classes. The matrix is available for Decision Tree only in the supplied summary.")
    matrix_classes, matrix_values = filter_confusion_matrix(
        DATA["decision_tree_confusion_matrix"]["values"], CLASS_ORDER, visible_classes
    )
    if not matrix_classes:
        st.info("The current traffic slicers exclude all classes. Select Normal traffic or at least one attack class.")
    else:
        cm = pd.DataFrame(matrix_values, index=matrix_classes, columns=matrix_classes)
        fig = px.imshow(
            cm, text_auto=True, aspect="auto",
            color_continuous_scale=[[0, "#14264A"], [.45, "#315A9B"], [.78, "#647FEA"], [1, "#B69AEF"]],
            labels=dict(x="Predicted class", y="Actual class", color="Records"),
        )
        plot_theme(fig, "Filtered confusion matrix · Decision Tree", 450)
        fig.update_xaxes(side="bottom")
        st.plotly_chart(fig, use_container_width=True)
        st.markdown("#### Visible misclassification pairs")
        if filtered_errors.empty:
            st.info("No off-diagonal errors are present within the currently selected class combinations.")
        else:
            error_fig = px.bar(
                filtered_errors.sort_values("count", ascending=True),
                x="count", y="actual", color="predicted", orientation="h",
                text="count", barmode="group",
                color_discrete_sequence=CHART_COLORS,
                labels={"count": "Misclassified records", "actual": "Actual class", "predicted": "Predicted as"},
            )
            error_fig.update_traces(textposition="outside")
            plot_theme(error_fig, "Misclassification count by actual class", 350)
            st.plotly_chart(error_fig, use_container_width=True)
            st.dataframe(
                filtered_errors.rename(columns={"actual": "Actual class", "predicted": "Predicted as", "count": "Records"}),
                use_container_width=True, hide_index=True,
            )
    st.metric("Total Decision Tree errors on full test set", f'{DATA["evaluation"]["decision_tree_errors"]:,}',
              f'{DATA["evaluation"]["error_rate"]:.2f}% error rate', delta_color="off")
    st.caption("The total error KPI refers to the full test set and intentionally does not change with class slicers. The matrix and error-pair views do change.")

elif page == "Methodology & Limits":
    section_header("TRANSPARENCY CENTER", "Methodology, Validation & Limitations", "Interpret the dashboard results in the context of the project workflow.")
    left, right = st.columns(2)
    with left:
        st.markdown("#### Evaluation setup")
        st.write(f'- Labeled dataset: **{DATA["labeled_dataset"]["rows"]:,}** records')
        st.write(f'- Stratified random split: **{DATA["evaluation"]["train_rows"]:,}** training / **{DATA["evaluation"]["test_rows"]:,}** testing records')
        st.write(f'- Number of explicitly labeled classes: **{DATA["labeled_dataset"]["classes"]}**')
        st.write(f'- Models compared: **{len(DATA["models"])}**')
    with right:
        st.markdown("#### Data coverage")
        st.write(f'- Original CSV files: **{DATA["raw_dataset"]["csv_files"]}**')
        st.write(f'- Files with explicit labels: **{DATA["labeled_dataset"]["explicit_label_files"]}**')
        st.write(f'- EDA sample: **{DATA["eda"]["sample_rows"]:,}** rows')
        st.write('- Dashboard mode: **Offline analytical summary**')
    st.markdown("#### Important limitations")
    for item in DATA["limitations"]:
        st.warning(item)
    st.markdown("#### Interpretation")
    st.write("The displayed scores are useful for baseline comparison under the current dataset and split. They should not be presented as proof of generalization to unseen independent network captures.")
    st.markdown("#### Data provenance")
    st.write("This dashboard uses the verified summary values included in the uploaded package. Detailed Step 1–4 charts, quality tables, feature rankings, row-level records, source-file records, and original output-file links are not present in this package and have not been fabricated.")

st.markdown("---")
st.markdown(
    '<div class="muted">NETWORK INTELLIGENCE · STEP 7 &nbsp;|&nbsp; Offline project analytics · Blue / Navy / Violet visual system</div>',
    unsafe_allow_html=True,
)
