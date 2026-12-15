import streamlit as st
import pandas as pd
import plotly.express as px
import joblib
from pathlib import Path

# =========================================================
# PAGE CONFIGURATION
# =========================================================
st.set_page_config(
    page_title="Customer Churn & Retention Intelligence",
    page_icon="◈",
    layout="wide",
    initial_sidebar_state="collapsed"
)

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "processed" / "customer_churn_cleaned.csv"
MODEL_FILE = BASE_DIR / "reports" / "best_churn_model.pkl"

# =========================================================
# THEME
# =========================================================
BG = "#080A12"
PANEL = "#12141F"
PANEL_ALT = "#171927"
PURPLE = "#8B5CF6"
RED = "#F05265"
ORANGE = "#F59E0B"
GREEN = "#22C55E"
TEXT = "#F5F5FA"
MUTED = "#9295A8"

st.markdown(
    f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {{ font-family: 'Inter', sans-serif; }}
    .stApp {{
        background: radial-gradient(ellipse at 50% -20%, #21183D 0%, #0B0D18 43%, {BG} 78%);
        color: {TEXT};
    }}
    [data-testid="stHeader"] {{ background: rgba(8,10,18,0.92); }}
    .block-container {{ max-width: 1500px; padding-top: 1.1rem; padding-bottom: 2rem; }}
    .brandbar {{
        display:flex; align-items:center; justify-content:space-between;
        background:linear-gradient(100deg,#151323,#11131F 65%,#191326);
        border:1px solid #29243B; border-radius:14px;
        padding:15px 20px; margin-bottom:14px;
        box-shadow:0 8px 30px rgba(0,0,0,.24);
    }}
    .brandname {{ color:#F7F4FF; font-size:18px; font-weight:800; letter-spacing:.2px; }}
    .brandname span {{ color:{PURPLE}; }}
    .brandnote {{ color:#9290A5; font-size:10px; letter-spacing:1.2px; }}
    .hero-title {{ color:#F8F7FC; font-size:28px; font-weight:800; margin:8px 0 2px; }}
    .hero-caption {{ color:{MUTED}; font-size:12px; margin-bottom:16px; }}
    .section-title {{ color:#F1EEFA; font-size:15px; font-weight:750; margin:14px 0 9px 2px; }}
    .metric-card {{
        background:linear-gradient(145deg,#191B29,#11131D);
        border:1px solid #292B3B; border-radius:13px;
        padding:15px 16px 13px; min-height:111px;
        box-shadow:0 7px 22px rgba(0,0,0,.2);
    }}
    .metric-label {{ color:#A5A5B7; font-size:10px; font-weight:650; letter-spacing:.7px; }}
    .metric-value {{ color:#FFFFFF; font-size:27px; font-weight:800; margin-top:9px; letter-spacing:-.7px; }}
    .metric-accent {{ width:32px; height:3px; border-radius:4px; margin-top:9px; }}
    div[data-testid="stPlotlyChart"] {{
        background:linear-gradient(145deg,#141622,#10121C);
        border:1px solid #272A3A; border-radius:13px;
        padding:7px 7px 0; box-shadow:0 6px 20px rgba(0,0,0,.16);
    }}
    div[data-testid="stDataFrame"] {{
        background:#11131D; border:1px solid #292B3B; border-radius:12px;
    }}
    div[data-testid="stSelectbox"] label, div[data-testid="stMultiSelect"] label {{
        color:#B7B4C7 !important; font-size:11px; font-weight:650;
    }}
    div[data-testid="stSelectbox"] > div > div, div[data-testid="stMultiSelect"] > div > div {{
        background:#171927; border-color:#343247; color:#F5F5FA;
    }}
    div[data-testid="stMultiSelect"] [data-baseweb="tag"] {{ background:#563A93; }}
    div[data-testid="stRadio"] label {{ color:#D8D4E6 !important; }}
    div[data-testid="stRadio"] > div {{ gap:7px; }}
    div[data-testid="stRadio"] label {{
        background:#141622; border:1px solid #292B3B;
        border-radius:8px; padding:7px 11px; font-size:11px; font-weight:600;
    }}
    .stButton > button, .stFormSubmitButton > button {{
        background:linear-gradient(90deg,#7444D5,#9A69F2);
        color:white; border:1px solid #A78BFA; border-radius:8px; font-weight:700;
    }}
    .stButton > button:hover, .stFormSubmitButton > button:hover {{
        color:white; background:#6D43C2; border-color:#C4B5FD;
    }}
    [data-testid="stExpander"] {{ background:#12141F; border:1px solid #292B3B; border-radius:10px; }}
    hr {{ border-color:#292B3B; }}
    footer {{ visibility:hidden; }}
    </style>
    """,
    unsafe_allow_html=True
)

# =========================================================
# LOAD DATA AND MODEL
# =========================================================
@st.cache_data
def load_data():
    return pd.read_csv(DATA_FILE)

@st.cache_resource
def load_model():
    return joblib.load(MODEL_FILE)

try:
    df = load_data()
except FileNotFoundError:
    st.error(
        "Customer dataset not found. Expected: "
        "data/processed/customer_churn_cleaned.csv. "
        "Check that this file is committed to the GitHub repository."
    )
    st.stop()
except Exception as error:
    st.error(f"Could not load customer dataset: {error}")
    st.stop()

required = {"Churn", "MonthlyCharges", "Contract"}
missing = required - set(df.columns)
if missing:
    st.error(f"Dataset is missing required columns: {', '.join(sorted(missing))}")
    st.stop()

# Clean numeric columns where present
for col in ["MonthlyCharges", "TotalCharges", "tenure"]:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")

# =========================================================
# HELPERS
# =========================================================
def money(value):
    return f"${value:,.0f}"

def metric_card(label, value, accent=PURPLE):
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
            <div class="metric-accent" style="background:{accent};"></div>
        </div>
        """,
        unsafe_allow_html=True
    )

def format_fig(fig, height=285):
    fig.update_layout(
        template="plotly_dark",
        height=height,
        margin=dict(l=15, r=15, t=48, b=25),
        title=dict(font=dict(size=13, color="#F0EDF8"), x=.04, xanchor="left"),
        font=dict(family="Inter, sans-serif", color="#D8D5E4", size=10),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        legend=dict(
            orientation="h", yanchor="bottom", y=1.02,
            xanchor="right", x=1, font=dict(size=9, color="#C5C1D3")
        )
    )
    fig.update_xaxes(showgrid=False, zeroline=False, linecolor="#343347",
                     tickfont=dict(color="#B8B4C7"))
    fig.update_yaxes(gridcolor="#252638", zeroline=False,
                     tickfont=dict(color="#B8B4C7"))
    return fig

def show_chart(fig, height=285):
    st.plotly_chart(
        format_fig(fig, height),
        use_container_width=True,
        config={"displayModeBar": False}
    )

def category_filter(frame, column, selected):
    if column not in frame.columns:
        return frame
    if not selected:
        return frame.iloc[0:0]
    return frame[frame[column].astype(str).isin(selected)]

def churn_probability(model, frame):
    """Return probability for the churn class using the model's class labels."""
    features = frame.drop(
        columns=[c for c in ["customerID", "Churn"] if c in frame.columns],
        errors="ignore"
    ).copy()

    # Telco datasets sometimes store TotalCharges as text.
    if "TotalCharges" in features.columns:
        features["TotalCharges"] = pd.to_numeric(
            features["TotalCharges"], errors="coerce"
        )
        if features["TotalCharges"].isna().any():
            features["TotalCharges"] = features["TotalCharges"].fillna(
                features["TotalCharges"].median()
            )

    probabilities = model.predict_proba(features)
    classes = list(getattr(model, "classes_", []))

    if classes:
        churn_index = next(
            (i for i, label in enumerate(classes)
             if str(label).strip().lower() in {"yes", "1", "true"}),
            1 if len(classes) > 1 else 0
        )
    else:
        churn_index = 1 if probabilities.shape[1] > 1 else 0

    return probabilities[:, churn_index]

# =========================================================
# HEADER AND NAVIGATION
# =========================================================
st.markdown(
    """
    <div class="brandbar">
        <div class="brandname">◈ CHURN<span>GUARD</span></div>
        <div class="brandnote">CUSTOMER INTELLIGENCE &nbsp; • &nbsp; RETENTION CONTROL</div>
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown(
    '<div class="hero-title">Customer Churn & Retention Analytics</div>',
    unsafe_allow_html=True
)
st.markdown(
    '<div class="hero-caption">Monitor customer health, identify churn risk and support retention decisions.</div>',
    unsafe_allow_html=True
)

pages = [
    "Overview",
    "Customer Analysis",
    "Services Analysis",
    "Contract Analysis",
    "Churn Prediction"
]
page = st.radio(
    "Navigation",
    pages,
    horizontal=True,
    label_visibility="collapsed"
)

# =========================================================
# GLOBAL FILTERS
# =========================================================
st.markdown('<div class="section-title">CUSTOMER FILTERS</div>', unsafe_allow_html=True)
filter_columns = ["Contract", "InternetService", "PaymentMethod", "gender"]
filter_cols = st.columns(4)
filtered_df = df.copy()

for container, column in zip(filter_cols, filter_columns):
    if column in df.columns:
        values = sorted(df[column].dropna().astype(str).unique().tolist())
        with container:
            selected = st.multiselect(
                column.replace("_", " "),
                values,
                default=values,
                key=f"churn_filter_{column}"
            )
        filtered_df = category_filter(filtered_df, column, selected)

st.markdown(
    f"<div style='color:{MUTED};font-size:10px;margin:2px 0 10px 2px;'>"
    f"Showing {len(filtered_df):,} of {len(df):,} customers after filters."
    "</div>",
    unsafe_allow_html=True
)
st.divider()

# =========================================================
# OVERVIEW
# =========================================================
if page == "Overview":
    total_customers = len(filtered_df)
    churned = int((filtered_df["Churn"].astype(str).str.lower() == "yes").sum())
    retained = int((filtered_df["Churn"].astype(str).str.lower() == "no").sum())
    churn_rate = churned / total_customers * 100 if total_customers else 0
    retention_rate = retained / total_customers * 100 if total_customers else 0
    monthly_charges = pd.to_numeric(
        filtered_df["MonthlyCharges"], errors="coerce"
    ).fillna(0)
    charges_at_risk = monthly_charges[
        filtered_df["Churn"].astype(str).str.lower().eq("yes")
    ].sum()

    st.markdown('<div class="section-title">RETENTION PERFORMANCE</div>', unsafe_allow_html=True)
    c1, c2, c3, c4, c5 = st.columns(5)
    with c1:
        metric_card("TOTAL CUSTOMERS", f"{total_customers:,}", PURPLE)
    with c2:
        metric_card("CUSTOMERS CHURNED", f"{churned:,}", RED)
    with c3:
        metric_card("CUSTOMERS RETAINED", f"{retained:,}", GREEN)
    with c4:
        metric_card("RETENTION RATE", f"{retention_rate:.1f}%", GREEN)
    with c5:
        metric_card("MONTHLY CHARGES AT RISK", money(charges_at_risk), ORANGE)

    st.markdown('<div class="section-title">CUSTOMER HEALTH OVERVIEW</div>', unsafe_allow_html=True)
    left, right = st.columns([1, 1.25], gap="medium")

    with left:
        churn_data = (
            filtered_df["Churn"].astype(str).value_counts()
            .reindex(["No", "Yes"], fill_value=0)
            .rename_axis("Customer Status").reset_index(name="Customers")
        )
        fig = px.pie(
            churn_data, names="Customer Status", values="Customers",
            hole=.62, title="Customer Retained vs Churned",
            color="Customer Status",
            color_discrete_map={"No": GREEN, "Yes": RED}
        )
        fig.update_traces(
            textposition="inside", textinfo="percent+label",
            marker=dict(line=dict(color=BG, width=2))
        )
        show_chart(fig, 300)

    with right:
        contract_data = (
            filtered_df.groupby(["Contract", "Churn"], dropna=False)
            .size().reset_index(name="Customers")
        )
        fig = px.bar(
            contract_data, x="Contract", y="Customers",
            color="Churn", barmode="group",
            title="Churn Exposure by Contract Type",
            color_discrete_map={"No": GREEN, "Yes": RED}
        )
        show_chart(fig, 300)

    st.markdown('<div class="section-title">CUSTOMER RISK MONITORING</div>', unsafe_allow_html=True)
    try:
        model = load_model()
        scored = filtered_df.copy()
        scored["Churn Probability"] = churn_probability(model, scored)
        scored["Risk Level"] = pd.cut(
            scored["Churn Probability"],
            bins=[-0.001, 0.30, 0.60, 1.001],
            labels=["Healthy", "Medium", "Critical"]
        )
        risk_order = {"Critical": 0, "Medium": 1, "Healthy": 2}
        scored["_risk_order"] = scored["Risk Level"].astype(str).map(risk_order)
        scored = scored.sort_values(
            ["_risk_order", "Churn Probability"], ascending=[True, False]
        )

        critical = int((scored["Risk Level"].astype(str) == "Critical").sum())
        medium = int((scored["Risk Level"].astype(str) == "Medium").sum())
        healthy = int((scored["Risk Level"].astype(str) == "Healthy").sum())

        r1, r2, r3 = st.columns(3)
        with r1:
            metric_card("CRITICAL RISK", f"{critical:,}", RED)
        with r2:
            metric_card("MEDIUM RISK", f"{medium:,}", ORANGE)
        with r3:
            metric_card("HEALTHY CUSTOMERS", f"{healthy:,}", GREEN)

        display_columns = []
        if "customerID" in scored.columns:
            display_columns.append("customerID")
        for col in ["Contract", "tenure", "MonthlyCharges", "Risk Level", "Churn Probability"]:
            if col in scored.columns:
                display_columns.append(col)

        risk_table = scored[display_columns].head(15).copy()
        if "Churn Probability" in risk_table.columns:
            risk_table["Churn Probability"] = (
                risk_table["Churn Probability"] * 100
            ).map(lambda x: f"{x:.1f}%")
        if "MonthlyCharges" in risk_table.columns:
            risk_table["MonthlyCharges"] = risk_table["MonthlyCharges"].map(
                lambda x: f"${x:,.2f}" if pd.notna(x) else "—"
            )
        risk_table = risk_table.rename(columns={
            "customerID": "Customer ID",
            "tenure": "Tenure (months)",
            "MonthlyCharges": "Monthly Charges"
        })
        st.dataframe(risk_table, use_container_width=True, hide_index=True)

    except Exception as error:
        st.warning(
            "Customer risk scoring could not be displayed with the saved model. "
            "The overview charts and existing prediction page remain available. "
            f"Model detail: {error}"
        )

    st.caption(
        "Monthly charges at risk are the current monthly charges associated with "
        "customers labelled as churned in the dataset. They are not confirmed lost "
        "revenue or recovered revenue."
    )

# =========================================================
# CUSTOMER ANALYSIS
# =========================================================
elif page == "Customer Analysis":
    st.markdown('<div class="section-title">CUSTOMER DEMOGRAPHICS & TENURE</div>', unsafe_allow_html=True)

    pairs = [
        ("gender", "Churn by Gender"),
        ("SeniorCitizen", "Churn by Senior Citizen Status"),
        ("Partner", "Churn by Partner Status"),
        ("Dependents", "Churn by Dependents")
    ]
    for start in range(0, len(pairs), 2):
        c1, c2 = st.columns(2)
        for container, (column, title) in zip([c1, c2], pairs[start:start + 2]):
            if column in filtered_df.columns:
                fig = px.histogram(
                    filtered_df, x=column, color="Churn",
                    barmode="group", title=title,
                    color_discrete_map={"No": GREEN, "Yes": RED}
                )
                with container:
                    show_chart(fig, 285)

    if "tenure" in filtered_df.columns:
        fig = px.histogram(
            filtered_df, x="tenure", color="Churn", nbins=30,
            title="Customer Tenure Distribution",
            color_discrete_map={"No": GREEN, "Yes": RED}
        )
        show_chart(fig, 300)

# =========================================================
# SERVICES ANALYSIS
# =========================================================
elif page == "Services Analysis":
    st.markdown('<div class="section-title">SERVICE USAGE & CHURN SIGNALS</div>', unsafe_allow_html=True)
    service_columns = [
        "PhoneService", "MultipleLines", "InternetService",
        "OnlineSecurity", "OnlineBackup", "DeviceProtection",
        "TechSupport", "StreamingTV", "StreamingMovies"
    ]
    available = [col for col in service_columns if col in filtered_df.columns]
    if not available:
        st.info("No service columns were found in the dataset.")
    else:
        for start in range(0, len(available), 2):
            containers = st.columns(2)
            for container, service in zip(containers, available[start:start + 2]):
                fig = px.histogram(
                    filtered_df, x=service, color="Churn",
                    barmode="group", title=f"Churn by {service}",
                    color_discrete_map={"No": GREEN, "Yes": RED}
                )
                with container:
                    show_chart(fig, 280)

# =========================================================
# CONTRACT ANALYSIS
# =========================================================
elif page == "Contract Analysis":
    st.markdown('<div class="section-title">CONTRACT & REVENUE ANALYSIS</div>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        fig = px.histogram(
            filtered_df, x="Contract", color="Churn",
            barmode="group", title="Churn by Contract Type",
            color_discrete_map={"No": GREEN, "Yes": RED}
        )
        show_chart(fig, 285)
    with col2:
        if "PaymentMethod" in filtered_df.columns:
            fig = px.histogram(
                filtered_df, x="PaymentMethod", color="Churn",
                barmode="group", title="Churn by Payment Method",
                color_discrete_map={"No": GREEN, "Yes": RED}
            )
            show_chart(fig, 285)

    col1, col2 = st.columns(2)
    with col1:
        fig = px.box(
            filtered_df, x="Churn", y="MonthlyCharges", color="Churn",
            title="Monthly Charges by Churn Status",
            color_discrete_map={"No": GREEN, "Yes": RED}
        )
        show_chart(fig, 285)
    with col2:
        if "tenure" in filtered_df.columns:
            fig = px.box(
                filtered_df, x="Churn", y="tenure", color="Churn",
                title="Tenure by Churn Status",
                color_discrete_map={"No": GREEN, "Yes": RED}
            )
            show_chart(fig, 285)

    contract_revenue = (
        filtered_df.groupby("Contract", as_index=False)["MonthlyCharges"]
        .mean()
    )
    fig = px.bar(
        contract_revenue, x="Contract", y="MonthlyCharges",
        title="Average Monthly Charges by Contract",
        color_discrete_sequence=[PURPLE]
    )
    show_chart(fig, 290)

# =========================================================
# CHURN PREDICTION
# =========================================================
elif page == "Churn Prediction":
    st.markdown('<div class="section-title">INDIVIDUAL CUSTOMER RISK ASSESSMENT</div>', unsafe_allow_html=True)
    st.markdown(
        f"<div style='color:{MUTED};font-size:12px;margin-bottom:12px;'>"
        "Enter customer details to estimate churn risk using the saved machine-learning model."
        "</div>",
        unsafe_allow_html=True
    )

    try:
        model = load_model()
        feature_columns = [
            col for col in df.columns if col not in ["customerID", "Churn"]
        ]

        with st.form("churn_prediction_form"):
            st.markdown("#### Customer information")
            user_input = {}
            col1, col2 = st.columns(2)

            for index, column in enumerate(feature_columns):
                target_col = col1 if index % 2 == 0 else col2
                with target_col:
                    if pd.api.types.is_numeric_dtype(df[column]):
                        numeric = pd.to_numeric(df[column], errors="coerce").dropna()
                        if numeric.empty:
                            continue
                        min_value = float(numeric.min())
                        max_value = float(numeric.max())
                        default_value = float(numeric.median())
                        if min_value == max_value:
                            user_input[column] = min_value
                        else:
                            user_input[column] = st.number_input(
                                column,
                                min_value=min_value,
                                max_value=max_value,
                                value=default_value
                            )
                    else:
                        options = sorted(df[column].dropna().astype(str).unique().tolist())
                        if options:
                            user_input[column] = st.selectbox(column, options)

            submitted = st.form_submit_button(
                "Analyze Churn Risk",
                type="primary",
                use_container_width=True
            )

        if submitted:
            input_df = pd.DataFrame([user_input], columns=feature_columns)
            prediction = model.predict(input_df)[0]
            probability_values = model.predict_proba(input_df)[0]
            classes = list(getattr(model, "classes_", []))
            churn_index = next(
                (i for i, label in enumerate(classes)
                 if str(label).strip().lower() in {"yes", "1", "true"}),
                1 if len(probability_values) > 1 else 0
            )
            probability = float(probability_values[churn_index])
            prediction_is_churn = (
                str(prediction).strip().lower() in {"yes", "1", "true"}
            )

            st.markdown("#### Prediction result")
            result_col, probability_col = st.columns(2)
            with result_col:
                if prediction_is_churn:
                    st.error("HIGHER CHURN CONCERN — model predicts this customer may leave.")
                else:
                    st.success("RETENTION SIGNAL — model predicts this customer may stay.")
            with probability_col:
                metric_card("ESTIMATED CHURN PROBABILITY", f"{probability * 100:.1f}%", RED if probability >= .60 else ORANGE if probability >= .30 else GREEN)

            if probability < .30:
                st.success("Healthy risk band")
            elif probability < .60:
                st.warning("Medium risk band — consider monitoring this customer.")
            else:
                st.error("Critical risk band — consider a retention review.")

            st.caption(
                "This is a model estimate based on the supplied attributes, "
                "not a guarantee of a customer's future behaviour."
            )

    except FileNotFoundError:
        st.error("Saved model not found. Check reports/best_churn_model.pkl.")
    except Exception as error:
        st.error(f"Prediction error: {error}")

# =========================================================
# FOOTER
# =========================================================
st.divider()
st.markdown(
    f"<div style='text-align:center;color:{MUTED};font-size:10px;padding:7px 0;'>"
    "CUSTOMER CHURN & RETENTION ANALYTICS &nbsp; • &nbsp; "
    "Built with Python, Pandas, Plotly, Machine Learning & Streamlit"
    "</div>",
    unsafe_allow_html=True
)
