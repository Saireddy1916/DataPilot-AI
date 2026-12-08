import json
import logging

from pathlib import Path
from datetime import datetime
from html import escape

import pandas as pd
import numpy as np
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go

from utils import (
    load_dataset,
    clean_dataset,
    dataframe_to_csv
)

from analytics import (
    dataset_overview,
    data_quality_report,
    statistical_summary,
    correlation_analysis
)

from agents import generate_dataset_report
from workflow import analytics_workflow


# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="DataPilot AI | Business Intelligence",
    layout="wide",
    initial_sidebar_state="expanded"
)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("DataPilotAI")

BASE_DIR = Path(__file__).resolve().parent

COLORS = [
    "#10B981",
    "#06B6D4",
    "#8B5CF6",
    "#F59E0B",
    "#3B82F6",
    "#EC4899",
    "#14B8A6"
]


# =====================================================
# PREMIUM DESIGN SYSTEM
# =====================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

:root {
    --background: #070D19;
    --surface: #111827;
    --border: #253247;
    --primary: #10B981;
    --secondary: #06B6D4;
    --violet: #8B5CF6;
    --text: #F8FAFC;
    --muted: #94A3B8;
}

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: radial-gradient(
        ellipse at top right,
        #10283A 0%,
        #070D19 45%,
        #070D19 100%
    );
}

.block-container {
    max-width: 1550px;
    padding: 2.5rem 3rem;
}

header[data-testid="stHeader"] {
    background: transparent;
}

#MainMenu, footer {
    visibility: hidden;
}


/* SIDEBAR */

[data-testid="stSidebar"] {
    background: #0C1423;
    border-right: 1px solid #253247;
}

.brand-logo {
    width: 54px;
    height: 54px;
    border-radius: 15px;
    background: linear-gradient(
        135deg, #059669, #0891B2
    );
    display: flex;
    align-items: center;
    justify-content: center;
    color: white;
    font-size: 27px;
    font-weight: 800;
    margin-bottom: 16px;
    box-shadow: 0 8px 25px #10B98130;
}

.brand-name {
    font-size: 27px;
    font-weight: 800;
    color: #F8FAFC;
    letter-spacing: -1.2px;
}

.brand-subtitle {
    color: #94A3B8;
    font-size: 10px;
    letter-spacing: 1.6px;
    margin-top: 6px;
    margin-bottom: 30px;
}

.sidebar-label {
    color: #94A3B8;
    font-size: 10px;
    letter-spacing: 2px;
    font-weight: 700;
    margin-bottom: 12px;
}

[data-testid="stSidebar"] [role="radiogroup"] {
    gap: 7px;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    padding: 12px;
    border-radius: 10px;
    font-size: 14px;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
    background: #17263A;
}


/* HERO */

.hero {
    position: relative;
    overflow: hidden;
    padding: 45px;
    border-radius: 24px;
    background: linear-gradient(
        115deg,
        #052E2B,
        #065F46,
        #0E7490
    );
    border: 1px solid #10B98140;
    box-shadow: 0 16px 40px #00000025;
    margin-bottom: 26px;
}

.hero::after {
    content: "";
    position: absolute;
    width: 360px;
    height: 360px;
    border: 65px solid #FFFFFF09;
    border-radius: 50%;
    top: -140px;
    right: -100px;
    pointer-events: none;
}

.hero-tag {
    display: inline-block;
    color: #D1FAE5;
    background: #FFFFFF12;
    border: 1px solid #FFFFFF20;
    padding: 8px 15px;
    border-radius: 30px;
    font-size: 10px;
    letter-spacing: 1.7px;
    font-weight: 700;
}

.hero h1 {
    color: #FFFFFF;
    font-size: 43px;
    line-height: 1.2;
    font-weight: 800;
    letter-spacing: -1.8px;
    margin: 22px 0 14px;
}

.hero p {
    color: #D1FAE5;
    font-size: 15px;
    line-height: 1.9;
    max-width: 720px;
    margin-bottom: 0;
}


/* TYPOGRAPHY */

h1, h2, h3, h4 {
    color: #F8FAFC;
    letter-spacing: -0.6px;
}

.eyebrow {
    font-size: 10px;
    color: #10B981;
    font-weight: 700;
    letter-spacing: 2px;
    margin-bottom: 9px;
}

.page-title {
    color: #F8FAFC;
    font-size: 36px;
    font-weight: 800;
    letter-spacing: -1.2px;
}

.section-title {
    font-size: 23px;
    font-weight: 700;
    color: #F8FAFC;
    margin-top: 28px;
    margin-bottom: 7px;
}

.section-description {
    color: #94A3B8;
    font-size: 14px;
    line-height: 1.7;
    margin-bottom: 23px;
}


/* METRIC CARDS */

.metric-card {
    position: relative;
    overflow: hidden;
    background: linear-gradient(
        145deg, #111827, #101D30
    );
    border: 1px solid #253247;
    padding: 23px;
    border-radius: 18px;
    min-height: 155px;
    transition: all 0.2s ease;
}

.metric-card:hover {
    border-color: #10B98170;
    transform: translateY(-3px);
}

.metric-accent {
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 3px;
}

.metric-label {
    color: #94A3B8;
    font-size: 11px;
    font-weight: 650;
    letter-spacing: 0.8px;
}

.metric-value {
    font-size: 36px;
    font-weight: 800;
    letter-spacing: -1.5px;
    margin: 13px 0 6px;
    overflow-wrap: anywhere;
}

.metric-description {
    color: #94A3B8;
    font-size: 12px;
    line-height: 1.6;
}


/* FEATURE CARDS */

.feature-card {
    background: #111827;
    border: 1px solid #253247;
    border-radius: 18px;
    padding: 24px;
    min-height: 210px;
}

.feature-card:hover {
    border-color: #10B98170;
}

.feature-number {
    display: inline-block;
    color: #34D399;
    background: #10B98115;
    border: 1px solid #10B98130;
    border-radius: 8px;
    padding: 8px 13px;
    font-size: 12px;
    font-weight: 700;
}

.feature-card h3 {
    color: #F8FAFC;
    font-size: 18px;
    font-weight: 700;
    margin-top: 18px;
}

.feature-card p {
    color: #94A3B8;
    font-size: 13px;
    line-height: 1.8;
}


/* INPUTS */

.stTextArea textarea,
.stTextInput input {
    background: #0F172A;
    border: 1px solid #334155;
    color: #F8FAFC;
    border-radius: 11px;
    font-size: 14px;
}

.stTextArea textarea:focus,
.stTextInput input:focus {
    border-color: #10B981;
    box-shadow: 0 0 0 3px #10B98115;
}

[data-baseweb="select"] > div {
    background: #0F172A;
    border-color: #334155;
    border-radius: 10px;
}

[data-testid="stFileUploaderDropzone"] {
    background: #0F172A;
    border: 2px dashed #10B98155;
    border-radius: 14px;
    padding: 24px;
}


/* BUTTONS */

.stButton > button,
.stDownloadButton > button {
    border-radius: 10px;
    min-height: 46px;
    font-weight: 650;
    transition: all 0.2s;
}

.stButton > button[kind="primary"] {
    background: linear-gradient(
        100deg, #047857, #0E7490
    );
    border: 1px solid #10B98145;
    color: white;
    box-shadow: 0 5px 20px #10B98120;
}

.stButton > button[kind="primary"]:hover {
    background: linear-gradient(
        100deg, #059669, #0891B2
    );
    color: white;
    transform: translateY(-1px);
}

.stButton > button[kind="secondary"],
.stDownloadButton > button {
    background: #111827;
    border: 1px solid #334155;
    color: #E2E8F0;
}

.stButton > button[kind="secondary"]:hover,
.stDownloadButton > button:hover {
    border-color: #10B981;
    color: #34D399;
}


/* CONTAINERS */

[data-testid="stVerticalBlockBorderWrapper"] {
    background: #111827;
    border-radius: 17px;
    border-color: #253247;
}

[data-testid="stMetric"] {
    padding: 18px;
    background: #111827;
    border: 1px solid #253247;
    border-radius: 12px;
}

[data-testid="stMetricValue"] {
    color: #34D399;
}


/* TABS */

.stTabs [data-baseweb="tab-list"] {
    background: #111827;
    border: 1px solid #253247;
    padding: 9px;
    border-radius: 12px;
    gap: 12px;
}

.stTabs [data-baseweb="tab"] {
    color: #94A3B8;
    font-size: 13px;
    font-weight: 600;
    min-height: 42px;
}

.stTabs [aria-selected="true"] {
    color: #34D399;
}


/* STATUS */

.workspace-panel {
    background: #111827;
    border: 1px solid #253247;
    border-radius: 13px;
    padding: 18px;
    color: #CBD5E1;
    font-size: 12px;
    line-height: 1.9;
}

.status-dot {
    display: inline-block;
    background: #10B981;
    height: 8px;
    width: 8px;
    border-radius: 50%;
    margin-right: 7px;
}

.footer-text {
    color: #94A3B8;
    text-align: center;
    padding: 20px;
    font-size: 11px;
}

@media (max-width: 768px) {

    .block-container {
        padding: 1rem;
    }

    .hero {
        padding: 25px;
    }

    .hero h1 {
        font-size: 30px;
    }

    .page-title {
        font-size: 28px;
    }

    .metric-value {
        font-size: 27px;
    }

}

</style>
""", unsafe_allow_html=True)


# =====================================================
# SESSION STATE
# =====================================================

defaults = {
    "navigation": "Overview",
    "dataset": None,
    "dataset_name": None,
    "dataset_version": 0,
    "analysis_result": None,
    "analysis_history": [],
    "dataset_report": None
}

for key, value in defaults.items():

    if key not in st.session_state:
        st.session_state[key] = value


# =====================================================
# REUSABLE COMPONENTS
# =====================================================

def navigate(page):

    st.session_state.navigation = page


def section(title, description=""):

    st.markdown(
        f'<div class="section-title">'
        f'{escape(title)}</div>',
        unsafe_allow_html=True
    )

    if description:

        st.markdown(
            f'<div class="section-description">'
            f'{escape(description)}</div>',
            unsafe_allow_html=True
        )


def page_header(label, title, description):

    st.markdown(
        f"""
        <div class="eyebrow">{escape(label)}</div>
        <div class="page-title">{escape(title)}</div>
        <div class="section-description">
            {escape(description)}
        </div>
        """,
        unsafe_allow_html=True
    )


def metric_card(label, value, description, color):

    st.markdown(
        f"""
        <div class="metric-card">

            <div class="metric-accent"
                 style="background:{color}">
            </div>

            <div class="metric-label">
                {escape(str(label))}
            </div>

            <div class="metric-value"
                 style="color:{color}">
                {escape(str(value))}
            </div>

            <div class="metric-description">
                {escape(description)}
            </div>

        </div>
        """,
        unsafe_allow_html=True
    )


def feature_card(number, title, description):

    st.markdown(
        f"""
        <div class="feature-card">

            <div class="feature-number">
                {escape(str(number))}
            </div>

            <h3>{escape(title)}</h3>

            <p>{escape(description)}</p>

        </div>
        """,
        unsafe_allow_html=True
    )


def format_value(value):

    if isinstance(value, (float, np.floating)):
        return f"{value:,.2f}"

    if isinstance(value, (int, np.integer)):
        return f"{value:,}"

    return str(value)


def require_dataset():

    if st.session_state.dataset is None:

        st.info(
            "Load a dataset from Data Workspace "
            "to access this feature."
        )

        st.button(
            "Open Data Workspace",
            type="primary",
            on_click=navigate,
            args=("Data Workspace",)
        )

        return False

    return True


def activate_dataset(df, name):

    if df.empty:
        raise ValueError("The dataset is empty.")

    st.session_state.dataset = df.copy()
    st.session_state.dataset_name = name
    st.session_state.dataset_version += 1

    st.session_state.analysis_result = None
    st.session_state.analysis_history = []
    st.session_state.dataset_report = None


# =====================================================
# SAMPLE DATASET
# =====================================================

def get_sample_dataset():

    sample_path = BASE_DIR / "data" / "sample_sales.csv"

    if sample_path.exists():

        try:

            df = pd.read_csv(sample_path)

            expected_columns = {
                "Date",
                "Product",
                "Region",
                "Revenue",
                "Quantity",
                "Profit"
            }

            if (
                not df.empty
                and expected_columns.issubset(df.columns)
                and pd.api.types.is_numeric_dtype(
                    df["Revenue"]
                )
            ):

                return df

        except Exception:

            logger.warning(
                "Sample CSV unavailable or invalid."
            )

    # Built-in synthetic dataset fallback

    return pd.DataFrame({

        "Date": [
            "2026-01-01", "2026-01-05",
            "2026-02-01", "2026-02-05",
            "2026-03-01", "2026-03-05",
            "2026-04-01", "2026-04-05",
            "2026-05-01", "2026-05-05",
            "2026-06-01", "2026-06-05"
        ],

        "Product": [
            "Laptop", "Phone",
            "Tablet", "Monitor",
            "Laptop", "Phone",
            "Tablet", "Monitor",
            "Laptop", "Phone",
            "Tablet", "Monitor"
        ],

        "Region": [
            "Hyderabad", "Bengaluru",
            "Chennai", "Mumbai",
            "Pune", "Delhi",
            "Hyderabad", "Bengaluru",
            "Chennai", "Mumbai",
            "Pune", "Delhi"
        ],

        "Revenue": [
            50000, 25000, 15000, 22000,
            75000, 45000, 28000, 35000,
            85000, 55000, 42000, 48000
        ],

        "Quantity": [
            2, 5, 3, 4, 5, 8,
            6, 7, 7, 9, 7, 9
        ],

        "Profit": [
            8000, 5000, 3000, 4500,
            15000, 9000, 5500, 7000,
            17000, 11000, 8400, 9600
        ]

    })


# =====================================================
# CHART DESIGN
# =====================================================

def style_chart(fig, height=400):

    fig.update_layout(
        template="plotly_dark",
        height=height,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",

        font=dict(
            family="Inter",
            color="#CBD5E1",
            size=12
        ),

        margin=dict(
            l=20,
            r=20,
            t=40,
            b=20
        ),

        colorway=COLORS,

        legend=dict(
            orientation="h"
        )
    )

    fig.update_xaxes(
        gridcolor="#253247",
        zeroline=False
    )

    fig.update_yaxes(
        gridcolor="#253247",
        zeroline=False
    )

    return fig


def show_chart(fig):

    st.plotly_chart(
        style_chart(fig),
        use_container_width=True,
        config={
            "displaylogo": False,
            "displayModeBar": True
        }
    )


def show_correlation(df):

    corr = correlation_analysis(df)

    if corr.empty:

        st.info(
            "At least two numerical columns "
            "are required."
        )

        return

    fig = go.Figure(

        go.Heatmap(

            z=corr.to_numpy(),

            x=corr.columns.tolist(),

            y=corr.index.tolist(),

            colorscale=[
                [0, "#DC2626"],
                [0.5, "#172033"],
                [1, "#10B981"]
            ],

            zmin=-1,

            zmax=1,

            text=np.round(
                corr.to_numpy(),
                2
            ),

            texttemplate="%{text}",

            hovertemplate=(
                "%{x} / %{y}<br>"
                "Correlation: %{z:.2f}"
                "<extra></extra>"
            )

        )

    )

    show_chart(fig)


# =====================================================
# SIDEBAR
# =====================================================

with st.sidebar:

    st.markdown("""
    <div class="brand-logo">D</div>

    <div class="brand-name">
        DataPilot
        <span style="color:#10B981">AI</span>
    </div>

    <div class="brand-subtitle">
        BUSINESS INTELLIGENCE
    </div>

    <div class="sidebar-label">
        ANALYTICS WORKSPACE
    </div>
    """, unsafe_allow_html=True)

    page = st.radio(

        "Navigation",

        [
            "Overview",
            "Data Workspace",
            "AI Analytics",
            "Visualization Studio",
            "Data Quality",
            "Statistical Intelligence",
            "Reports",
            "About Platform"
        ],

        key="navigation",

        label_visibility="collapsed"

    )

    st.divider()

    st.markdown(
        '<div class="sidebar-label">'
        'ACTIVE WORKSPACE</div>',
        unsafe_allow_html=True
    )

    dataset_name = (
        st.session_state.dataset_name
        or "No dataset selected"
    )

    st.markdown(
        f"""
        <div class="workspace-panel">

            <strong>{escape(dataset_name)}</strong>

            <br><br>

            Agent architecture: LangGraph<br>

            Analytics operations: 12<br>

            Completed analyses:
            {len(st.session_state.analysis_history)}

        </div>
        """,
        unsafe_allow_html=True
    )

    if st.session_state.dataset is not None:

        st.caption(

            f"{len(st.session_state.dataset):,} records "
            f"and {len(st.session_state.dataset.columns)} columns"

        )

    st.divider()

    st.caption("DataPilot AI | Enterprise Analytics")

    st.caption("Version 1.0")


# =====================================================
# DATASET METRICS
# =====================================================

def show_dataset_metrics(df):

    overview = dataset_overview(df)

    a, b, c, d = st.columns(4)

    cards = [

        (
            "TOTAL RECORDS",
            f"{overview['total_rows']:,}",
            "Dataset observations",
            "#10B981"
        ),

        (
            "TOTAL COLUMNS",
            overview["total_columns"],
            "Available data attributes",
            "#06B6D4"
        ),

        (
            "MISSING VALUES",
            f"{overview['missing_values']:,}",
            "Incomplete data cells",
            "#F59E0B"
        ),

        (
            "DUPLICATE ROWS",
            overview["duplicate_rows"],
            "Repeated observations",
            "#8B5CF6"
        )

    ]

    for column, card in zip(
        [a, b, c, d], cards
    ):

        with column:

            metric_card(*card)


# =====================================================
# LANGGRAPH EXECUTION
# =====================================================

def execute_ai_analysis(df, question):

    st.session_state.analysis_result = None

    state = {

        "dataframe": df,

        "question": question,

        "status": "Running"

    }

    final_state = dict(state)

    completed = set()

    labels = {

        "profiler": "Data Profiling Agent",

        "planner": "Query Planning Agent",

        "analytics": "Analytics Execution Agent",

        "insights": "Business Insights Agent",

        "unsupported": "Unsupported Query Handler"

    }

    progress = st.progress(
        0,
        text="Initializing analytics engine"
    )

    with st.status(
        "Analytics workflow running",
        expanded=True
    ) as status:

        try:

            for event in analytics_workflow.stream(

                state,

                stream_mode="updates"

            ):

                for node, update in event.items():

                    if isinstance(update, dict):

                        final_state.update(update)

                    if node in labels:

                        completed.add(node)

                        st.write(
                            f"{labels[node]}: Completed"
                        )

                        progress.progress(

                            min(
                                len(completed) / 4,
                                1.0
                            ),

                            text=(
                                f"{labels[node]} completed"
                            )

                        )

            final_state.pop(
                "dataframe",
                None
            )

            result_status = final_state.get(
                "status"
            )

            if result_status == "Unsupported":

                status.update(

                    label="Question not supported",

                    state="complete",

                    expanded=False

                )

                progress.progress(
                    100,
                    text="Workflow completed"
                )

                st.warning(

                    final_state.get(
                        "message",
                        "This operation is not supported."
                    )

                )

                st.session_state.analysis_result = (
                    final_state
                )

                return

            if result_status != "Completed":

                raise ValueError(
                    "The analytics workflow did not complete."
                )

            st.session_state.analysis_result = (
                final_state
            )

            st.session_state.analysis_history.append({

                "question": question,

                "dataset": st.session_state.dataset_name,

                "date": datetime.now().strftime(
                    "%d %b %Y, %H:%M"
                ),

                "result": final_state

            })

            progress.progress(
                100,
                text="Analysis completed successfully"
            )

            status.update(

                label="Analytics completed successfully",

                state="complete",

                expanded=False

            )

            st.success(
                "Your analytics report is ready."
            )

        except Exception as error:

            logger.exception(
                "Analytics workflow failed"
            )

            status.update(

                label="Analytics execution failed",

                state="error"

            )

            st.error(

                f"Analysis failed: "
                f"{type(error).__name__}"

            )

            st.info(
                "Check the VS Code terminal for "
                "the detailed error message."
            )


# =====================================================
# AI RESULT VISUALIZATION
# =====================================================

def display_analysis(result):

    if result.get("status") != "Completed":

        return

    analysis = result.get("analysis", {})

    plan = result.get("plan", {})

    value = analysis.get("result")

    chart_type = plan.get("chart_type") or "table"

    section(
        "Analytics Intelligence",
        result.get("question", "")
    )

    tab1, tab2, tab3, tab4 = st.tabs([

        "Calculated Results",

        "Business Insights",

        "AI Execution Plan",

        "Export Analysis"

    ])

    with tab1:

        with st.container(border=True):

            st.markdown("### Analytical Results")

            if isinstance(value, (int, float)):

                st.metric(

                    label=(
                        analysis.get("column")
                        or "Calculated Result"
                    ),

                    value=format_value(value)

                )

            elif (
                isinstance(value, dict)
                and value
            ):

                nested = all(
                    isinstance(item, dict)
                    for item in value.values()
                )

                if nested:

                    matrix = pd.DataFrame(value)

                    st.dataframe(
                        matrix,
                        use_container_width=True
                    )

                    if chart_type == "heatmap":

                        fig = go.Figure(

                            go.Heatmap(

                                z=matrix.to_numpy(),

                                x=matrix.columns.tolist(),

                                y=matrix.index.tolist(),

                                colorscale="RdBu",

                                zmin=-1,

                                zmax=1

                            )

                        )

                        show_chart(fig)

                else:

                    chart_df = pd.DataFrame({

                        "Category": list(value.keys()),

                        "Value": list(value.values())

                    })

                    st.dataframe(

                        chart_df,

                        hide_index=True,

                        use_container_width=True

                    )

                    plot_df = chart_df.copy()

                    plot_df["Value"] = pd.to_numeric(

                        plot_df["Value"],

                        errors="coerce"

                    )

                    plot_df = plot_df.dropna(
                        subset=["Value"]
                    )

                    if not plot_df.empty:

                        if (

                            chart_type == "pie"

                            and (
                                plot_df["Value"] >= 0
                            ).all()

                            and plot_df["Value"].sum() > 0

                        ):

                            fig = px.pie(

                                plot_df,

                                names="Category",

                                values="Value",

                                hole=0.55,

                                color_discrete_sequence=COLORS

                            )

                        else:

                            fig = px.bar(

                                plot_df,

                                x="Category",

                                y="Value",

                                color="Category",

                                color_discrete_sequence=COLORS

                            )

                        show_chart(fig)

            elif isinstance(value, list):

                st.dataframe(

                    pd.DataFrame({
                        "Value": value
                    }),

                    hide_index=True,

                    use_container_width=True

                )

            else:

                st.write(value)

    with tab2:

        with st.container(border=True):

            st.markdown(

                result.get("insights", ""),

                unsafe_allow_html=False

            )

    with tab3:

        with st.container(border=True):

            st.markdown("### Structured Execution Plan")

            st.json(plan)

            st.caption(
                "The AI selects an analytical operation. "
                "Pandas performs the actual calculation."
            )

    with tab4:

        a, b = st.columns(2)

        with a:

            st.download_button(

                "Download JSON Analysis",

                data=json.dumps(

                    result,

                    indent=4,

                    ensure_ascii=False,

                    default=str

                ),

                file_name="DataPilot_Analysis.json",

                mime="application/json",

                use_container_width=True

            )

        with b:

            st.download_button(

                "Download Business Insights",

                data=result.get("insights", ""),

                file_name="DataPilot_Insights.md",

                mime="text/markdown",

                use_container_width=True

            )

    st.caption(
        "Calculated results come from the selected dataset "
        "and operation. AI interpretations require review."
    )


# =====================================================
# OVERVIEW PAGE
# =====================================================

if page == "Overview":

    st.markdown("""
    <div class="hero">

        <div class="hero-tag">
            NEXT-GENERATION BUSINESS INTELLIGENCE
        </div>

        <h1>
            Turn data into decisions.
        </h1>

        <p>
            Explore your data, uncover meaningful insights
            and transform business information into actionable
            intelligence through coordinated AI agents and
            advanced analytics.
        </p>

    </div>
    """, unsafe_allow_html=True)

    a, b, c = st.columns(3)

    with a:

        st.button(

            "Open Data Workspace",

            type="primary",

            use_container_width=True,

            on_click=navigate,

            args=("Data Workspace",)

        )

    with b:

        st.button(

            "Launch AI Analytics",

            use_container_width=True,

            on_click=navigate,

            args=("AI Analytics",)

        )

    with c:

        st.button(

            "Visualization Studio",

            use_container_width=True,

            on_click=navigate,

            args=("Visualization Studio",)

        )

    section(

        "Executive Overview",

        "Monitor your dataset and analytics activity."

    )

    df = st.session_state.dataset

    if df is not None:

        show_dataset_metrics(df)

    else:

        columns = st.columns(4)

        cards = [

            (
                "ACTIVE DATASETS",
                "0",
                "Load your first dataset",
                "#10B981"
            ),

            (
                "AGENT STAGES",
                "04",
                "Analytics workflow",
                "#06B6D4"
            ),

            (
                "OPERATIONS",
                "12",
                "Controlled analytics",
                "#8B5CF6"
            ),

            (
                "VISUALIZATIONS",
                "05",
                "Interactive chart types",
                "#F59E0B"
            )

        ]

        for column, card in zip(
            columns, cards
        ):

            with column:

                metric_card(*card)

    section(

        "Intelligence Architecture",

        "Four coordinated stages power your analytics workspace."

    )

    features = [

        (

            "01",

            "Data Profiling",

            "Understand dataset structure, numerical statistics "
            "and data quality indicators."

        ),

        (

            "02",

            "AI Query Planning",

            "Translate natural language questions into "
            "structured analytical operations."

        ),

        (

            "03",

            "Analytics Engine",

            "Execute controlled numerical calculations "
            "using actual dataset values."

        ),

        (

            "04",

            "Business Intelligence",

            "Transform analytical results into understandable "
            "business insights and recommendations."

        )

    ]

    columns = st.columns(4)

    for column, feature in zip(
        columns, features
    ):

        with column:

            feature_card(*feature)


# =====================================================
# DATA WORKSPACE
# =====================================================

elif page == "Data Workspace":

    page_header(

        "DATA MANAGEMENT",

        "Data Workspace",

        "Upload, inspect and prepare your datasets."

    )

    a, b = st.columns(2)

    with a:

        with st.container(border=True):

            st.markdown("### Upload Dataset")

            uploaded_file = st.file_uploader(

                "Select CSV file",

                type=["csv"]

            )

            if st.button(

                "Activate Uploaded Dataset",

                type="primary",

                use_container_width=True

            ):

                if uploaded_file is None:

                    st.warning("Select a CSV file.")

                else:

                    try:

                        df = load_dataset(uploaded_file)

                        activate_dataset(

                            df,

                            uploaded_file.name

                        )

                        st.success(

                            "Dataset loaded successfully."

                        )

                    except Exception as error:

                        st.error(str(error))

    with b:

        with st.container(border=True):

            st.markdown("### Demonstration Dataset")

            st.write(

                "Explore the application using a "
                "synthetic retail sales dataset."

            )

            st.caption(

                "Includes product, region, revenue, "
                "quantity, profit and transaction dates."

            )

            if st.button(

                "Load Sample Sales Dataset",

                use_container_width=True

            ):

                activate_dataset(

                    get_sample_dataset(),

                    "Sample Sales Dataset"

                )

                st.success(

                    "Sample dataset activated."

                )

    if st.session_state.dataset is not None:

        df = st.session_state.dataset

        section("Active Dataset Overview")

        show_dataset_metrics(df)

        section("Dataset Preview")

        with st.container(border=True):

            st.dataframe(

                df.head(200),

                use_container_width=True,

                hide_index=True

            )

            st.caption(
                "Preview displays up to 200 records."
            )

        section("Dataset Management")

        a, b, c = st.columns(3)

        with a:

            if st.button(

                "Remove Duplicates and Empty Rows",

                use_container_width=True

            ):

                cleaned = clean_dataset(df)

                if cleaned.empty:

                    st.warning(

                        "Cleaning would remove all records. "
                        "The original dataset was preserved."

                    )

                else:

                    activate_dataset(

                        cleaned,

                        st.session_state.dataset_name

                    )

                    st.rerun()

        with b:

            st.download_button(

                "Download Active Dataset",

                data=dataframe_to_csv(df),

                file_name="DataPilot_Dataset.csv",

                mime="text/csv",

                use_container_width=True

            )

        with c:

            if st.button(

                "Clear Workspace",

                use_container_width=True

            ):

                st.session_state.dataset = None

                st.session_state.dataset_name = None

                st.session_state.analysis_result = None

                st.session_state.analysis_history = []

                st.session_state.dataset_report = None

                st.rerun()


# =====================================================
# AI ANALYTICS
# =====================================================

elif page == "AI Analytics":

    page_header(

        "AGENTIC INTELLIGENCE",

        "AI Analytics Studio",

        "Ask questions about your data using natural language."

    )

    if require_dataset():

        df = st.session_state.dataset

        with st.container(border=True):

            st.markdown("### Ask Your Data")

            question = st.text_area(

                "Analytics Question",

                height=140,

                placeholder=(
                    "What is the total revenue? "
                    "Which product performs best?"
                )

            )

            st.caption(
                "Available columns: "
                + ", ".join(df.columns.astype(str))
            )

            consent = st.checkbox(

                "I consent to sending the question, "
                "dataset profile and calculated results "
                "to Azure OpenAI.",

                key="analytics_consent"

            )

            if st.button(

                "Execute AI Analytics",

                type="primary",

                use_container_width=True

            ):

                if not question.strip():

                    st.warning(

                        "Enter an analytical question."

                    )

                elif not consent:

                    st.warning(

                        "Confirm external data processing."

                    )

                else:

                    execute_ai_analysis(

                        df,

                        question

                    )

        section("Suggested Questions")

        numeric_columns = df.select_dtypes(
            include="number"
        ).columns.tolist()

        categorical_columns = df.select_dtypes(

            include=[
                "object",
                "string",
                "category"
            ]

        ).columns.tolist()

        suggestions = [

            "How many records are in the dataset?",

            "Are there missing values?"

        ]

        if numeric_columns:

            suggestions.append(

                f"What is the total "
                f"{numeric_columns[0]}?"

            )

            suggestions.append(

                f"What is the average "
                f"{numeric_columns[0]}?"

            )

        if numeric_columns and categorical_columns:

            suggestions.append(

                f"Show total {numeric_columns[0]} "
                f"by {categorical_columns[0]}."

            )

        if len(numeric_columns) >= 2:

            suggestions.append(

                "Show correlations between "
                "numerical variables."

            )

        for suggestion in suggestions:

            st.write(suggestion)

        if st.session_state.analysis_result:

            display_analysis(

                st.session_state.analysis_result

            )


# =====================================================
# VISUALIZATION STUDIO
# =====================================================

elif page == "Visualization Studio":

    page_header(

        "VISUAL INTELLIGENCE",

        "Visualization Studio",

        "Create interactive visualizations from your dataset."

    )

    if require_dataset():

        df = st.session_state.dataset

        numeric_columns = df.select_dtypes(
            include="number"
        ).columns.tolist()

        if not numeric_columns:

            st.warning(

                "The dataset does not contain "
                "numerical columns."

            )

        else:

            with st.container(border=True):

                a, b, c = st.columns(3)

                with a:

                    chart_type = st.selectbox(

                        "Chart Type",

                        [

                            "Bar Chart",

                            "Line Chart",

                            "Pie Chart",

                            "Scatter Plot",

                            "Histogram"

                        ]

                    )

                with b:

                    x_column = st.selectbox(

                        "Horizontal Axis",

                        df.columns.tolist()

                    )

                with c:

                    y_column = st.selectbox(

                        "Numerical Column",

                        numeric_columns

                    )

                aggregation = st.selectbox(

                    "Aggregation",

                    [

                        "Sum",

                        "Mean",

                        "Count"

                    ]

                )

                st.caption(

                    "Aggregations are used for bar, "
                    "line and pie charts."

                )

                if st.button(

                    "Generate Visualization",

                    type="primary",

                    use_container_width=True

                ):

                    try:

                        if chart_type == "Scatter Plot":

                            fig = px.scatter(

                                df,

                                x=x_column,

                                y=y_column,

                                color_discrete_sequence=COLORS

                            )

                        elif chart_type == "Histogram":

                            fig = px.histogram(

                                df,

                                x=y_column,

                                color_discrete_sequence=COLORS

                            )

                        else:

                            # Use internal names to handle
                            # selecting the same X and Y column.

                            chart_df = pd.DataFrame({

                                "Category": df[x_column],

                                "Value": df[y_column]

                            })

                            chart_df["Value"] = (

                                chart_df["Value"]

                                .replace(

                                    [np.inf, -np.inf],

                                    np.nan

                                )

                            )

                            grouped = (

                                chart_df

                                .groupby(
                                    "Category",
                                    dropna=False
                                )["Value"]

                                .agg(aggregation.lower())

                                .reset_index()

                            )

                            if chart_type == "Bar Chart":

                                fig = px.bar(

                                    grouped,

                                    x="Category",

                                    y="Value",

                                    color="Category",

                                    color_discrete_sequence=COLORS

                                )

                            elif chart_type == "Line Chart":

                                grouped = grouped.sort_values(
                                    "Category"
                                )

                                fig = px.line(

                                    grouped,

                                    x="Category",

                                    y="Value",

                                    markers=True,

                                    color_discrete_sequence=COLORS

                                )

                            else:

                                if (

                                    (grouped["Value"] < 0).any()

                                    or grouped["Value"].sum() <= 0

                                ):

                                    raise ValueError(

                                        "Pie charts require "
                                        "non-negative values "
                                        "with a positive total."

                                    )

                                fig = px.pie(

                                    grouped,

                                    names="Category",

                                    values="Value",

                                    hole=0.5,

                                    color_discrete_sequence=COLORS

                                )

                            fig.update_layout(

                                xaxis_title=x_column,

                                yaxis_title=(
                                    f"{aggregation} of {y_column}"
                                )

                            )

                        show_chart(fig)

                    except Exception as error:

                        st.error(str(error))


# =====================================================
# DATA QUALITY PAGE
# =====================================================

elif page == "Data Quality":

    page_header(

        "DATA RELIABILITY",

        "Data Quality Intelligence",

        "Evaluate completeness and identify data quality issues."

    )

    if require_dataset():

        df = st.session_state.dataset

        show_dataset_metrics(df)

        quality = data_quality_report(df)

        total_cells = df.shape[0] * df.shape[1]

        missing_cells = int(
            df.isna().sum().sum()
        )

        completeness = (

            100 * (1 - missing_cells / total_cells)

            if total_cells else 0

        )

        section("Dataset Completeness")

        a, b = st.columns([1, 2])

        with a:

            with st.container(border=True):

                fig = go.Figure(

                    go.Indicator(

                        mode="gauge+number",

                        value=completeness,

                        number={

                            "suffix": "%",

                            "valueformat": ".1f"

                        },

                        gauge={

                            "axis": {
                                "range": [0, 100]
                            },

                            "bar": {
                                "color": "#10B981"
                            },

                            "bgcolor": "#172033",

                            "steps": [

                                {
                                    "range": [0, 50],
                                    "color": "#7F1D1D"
                                },

                                {
                                    "range": [50, 80],
                                    "color": "#78350F"
                                },

                                {
                                    "range": [80, 100],
                                    "color": "#064E3B"
                                }

                            ]

                        }

                    )

                )

                st.plotly_chart(

                    style_chart(fig, 280),

                    use_container_width=True,

                    config={"displayModeBar": False}

                )

        with b:

            with st.container(border=True):

                fig = px.bar(

                    quality,

                    x="Column",

                    y="Missing Percentage",

                    color="Column",

                    color_discrete_sequence=COLORS,

                    title="Missing Values by Column"

                )

                st.plotly_chart(

                    style_chart(fig, 280),

                    use_container_width=True

                )

        section("Column Quality Assessment")

        st.dataframe(

            quality,

            use_container_width=True,

            hide_index=True

        )

        st.download_button(

            "Download Data Quality Report",

            data=dataframe_to_csv(quality),

            file_name="DataPilot_Data_Quality.csv",

            mime="text/csv"

        )


# =====================================================
# STATISTICAL INTELLIGENCE
# =====================================================

elif page == "Statistical Intelligence":

    page_header(

        "ADVANCED ANALYTICS",

        "Statistical Intelligence",

        "Explore descriptive statistics and numerical relationships."

    )

    if require_dataset():

        df = st.session_state.dataset

        summary = statistical_summary(df)

        tab1, tab2, tab3 = st.tabs([

            "Descriptive Statistics",

            "Correlation Analysis",

            "Distribution Analysis"

        ])

        with tab1:

            if summary.empty:

                st.info(

                    "No numerical statistics available."

                )

            else:

                st.dataframe(

                    summary.round(3),

                    use_container_width=True

                )

                st.download_button(

                    "Download Statistical Summary",

                    data=dataframe_to_csv(

                        summary.reset_index().rename(

                            columns={"index": "Column"}

                        )

                    ),

                    file_name="DataPilot_Statistics.csv",

                    mime="text/csv"

                )

        with tab2:

            show_correlation(df)

            st.caption(

                "Correlation measures statistical "
                "association, not causation."

            )

        with tab3:

            numeric_columns = df.select_dtypes(

                include="number"

            ).columns.tolist()

            if numeric_columns:

                column = st.selectbox(

                    "Select Numerical Column",

                    numeric_columns

                )

                fig = px.histogram(

                    df,

                    x=column,

                    nbins=20,

                    color_discrete_sequence=COLORS,

                    marginal="box"

                )

                show_chart(fig)

            else:

                st.info(

                    "No numerical columns available."

                )


# =====================================================
# REPORTS PAGE
# =====================================================

elif page == "Reports":

    page_header(

        "INTELLIGENCE LIBRARY",

        "Reports and Analysis History",

        "Generate and export your business intelligence reports."

    )

    if require_dataset():

        df = st.session_state.dataset

        with st.container(border=True):

            st.markdown("### Dataset Intelligence Report")

            consent = st.checkbox(

                "I consent to sending the dataset profile "
                "to Azure OpenAI for report generation.",

                key="report_consent"

            )

            if st.button(

                "Generate Dataset Report",

                type="primary",

                use_container_width=True

            ):

                if not consent:

                    st.warning(

                        "Confirm external data processing."

                    )

                else:

                    try:

                        with st.spinner(

                            "Generating intelligence report..."

                        ):

                            st.session_state.dataset_report = (

                                generate_dataset_report(df)

                            )

                    except Exception as error:

                        logger.exception(
                            "Report generation failed"
                        )

                        st.error(

                            f"Report generation failed: "
                            f"{type(error).__name__}"

                        )

        if st.session_state.dataset_report:

            with st.container(border=True):

                st.markdown(

                    st.session_state.dataset_report,

                    unsafe_allow_html=False

                )

                st.download_button(

                    "Download Intelligence Report",

                    data=st.session_state.dataset_report,

                    file_name="DataPilot_Report.md",

                    mime="text/markdown"

                )

    section("Analysis History")

    history = st.session_state.analysis_history

    if not history:

        st.info("No completed analyses yet.")

    else:

        for index, item in enumerate(
            reversed(history)
        ):

            with st.container(border=True):

                st.write(item["question"])

                st.caption(

                    f"{item['dataset']} | "
                    f"{item['date']}"

                )

                with st.expander(
                    "View Business Insights"
                ):

                    st.markdown(

                        item["result"].get(
                            "insights", ""
                        ),

                        unsafe_allow_html=False

                    )

                st.download_button(

                    "Export Analysis",

                    data=json.dumps(

                        item["result"],

                        indent=4,

                        default=str

                    ),

                    file_name=f"analysis_{index}.json",

                    mime="application/json",

                    key=f"export_history_{index}"

                )

        if st.button("Clear Analysis History"):

            st.session_state.analysis_history = []

            st.session_state.analysis_result = None

            st.rerun()

    st.caption(

        "Reports and analysis history are stored "
        "during the current application session."

    )


# =====================================================
# ABOUT PLATFORM
# =====================================================

elif page == "About Platform":

    st.markdown("""
    <div class="hero">

        <div class="hero-tag">
            AGENTIC ANALYTICS ENGINEERING
        </div>

        <h1>
            Intelligence grounded in data.
        </h1>

        <p>
            DataPilot AI combines large language models,
            controlled analytical operations and conditional
            agent orchestration to deliver understandable
            business intelligence.
        </p>

    </div>
    """, unsafe_allow_html=True)

    section("Technology Architecture")

    technologies = [

        (
            "01",
            "Python",
            "Core application and analytics engineering."
        ),

        (
            "02",
            "Azure OpenAI",
            "Natural language query planning and business insights."
        ),

        (
            "03",
            "LangGraph",
            "Agent orchestration and conditional routing."
        ),

        (
            "04",
            "Pandas",
            "Data processing and numerical calculations."
        ),

        (
            "05",
            "NumPy",
            "Numerical operations and statistical support."
        ),

        (
            "06",
            "Pydantic",
            "Structured AI query plan validation."
        ),

        (
            "07",
            "Plotly",
            "Interactive data visualizations."
        ),

        (
            "08",
            "Streamlit",
            "Enterprise business intelligence dashboard."
        ),

        (
            "09",
            "DuckDB",
            "Local analytical SQL capability in the backend."
        )

    ]

    for start in range(
        0, len(technologies), 3
    ):

        columns = st.columns(3)

        for column, technology in zip(

            columns,

            technologies[start:start + 3]

        ):

            with column:

                feature_card(*technology)

        st.write("")

    section("Agentic Workflow Architecture")

    st.code("""

User Dataset
       |
Data Profiling Agent
       |
AI Query Planning Agent
       |
Conditional Routing
       |
       +--- Unsupported ---> Safe Response
       |
       +--- Supported
                |
        Analytics Execution Agent
                |
        Business Insights Agent
                |
        Interactive Dashboard
                |
        Downloadable Reports

    """, language="text")

    section("Security and Reliability")

    st.write("""

    The application uses predefined analytical operations
    instead of executing arbitrary AI-generated Python or SQL.

    Pydantic validates structured query plans, while
    Pandas performs numerical calculations using actual data.

    Azure OpenAI generates analytical explanations based
    on the calculated results.

    """)

    section("Current Limitations")

    st.write("""

    The current application supports CSV datasets
    and predefined analytical operations.

    Advanced forecasting, arbitrary SQL queries,
    complex filtering and machine learning model training
    are not currently supported.

    AI-generated interpretations require review.
    The application does not include authentication
    or persistent report storage.

    """)


# =====================================================
# FOOTER
# =====================================================

st.divider()

st.markdown("""
<div class="footer-text">

    DataPilot AI &nbsp; | &nbsp;
    Enterprise Business Intelligence &nbsp; | &nbsp;
    Version 1.0

</div>
""", unsafe_allow_html=True)
