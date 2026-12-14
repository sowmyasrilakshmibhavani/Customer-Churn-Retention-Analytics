
import streamlit as st
import pandas as pd
import plotly.express as px
import joblib
from pathlib import Path

# -----------------------------
# PAGE CONFIGURATION
# -----------------------------
st.set_page_config(
    page_title="Customer Churn Analytics",
    page_icon="📊",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent

DATA_FILE = BASE_DIR / "data" / "processed" / "customer_churn_cleaned.csv"
MODEL_FILE = BASE_DIR / "reports" / "best_churn_model.pkl"

# -----------------------------
# LOAD DATA
# -----------------------------
@st.cache_data
def load_data():
    return pd.read_csv(DATA_FILE)

@st.cache_resource
def load_model():
    return joblib.load(MODEL_FILE)

df = load_data()

# -----------------------------
# SIDEBAR
# -----------------------------
st.sidebar.title("📊 Customer Analytics")
st.sidebar.markdown("Customer Churn, Retention & Revenue Risk Analytics")

page = st.sidebar.radio(
    "Navigation",
    [
        "Overview",
        "Customer Analysis",
        "Services Analysis",
        "Contract Analysis",
        "Churn Prediction"
    ]
)

st.title("Customer Churn, Retention & Revenue Risk Analytics")
st.caption("Telecom Customer Analytics Dashboard")

# -----------------------------
# OVERVIEW
# -----------------------------
if page == "Overview":

    st.header("Business Overview")

    total_customers = len(df)
    churned = (df["Churn"] == "Yes").sum()
    retained = (df["Churn"] == "No").sum()
    churn_rate = churned / total_customers * 100
    avg_monthly = df["MonthlyCharges"].mean()

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Total Customers", f"{total_customers:,}")
    c2.metric("Churned Customers", f"{churned:,}")
    c3.metric("Churn Rate", f"{churn_rate:.2f}%")
    c4.metric("Avg Monthly Charges", f"${avg_monthly:.2f}")

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        churn_data = df["Churn"].value_counts().reset_index()
        churn_data.columns = ["Churn Status", "Customers"]

        fig = px.pie(
            churn_data,
            names="Churn Status",
            values="Customers",
            title="Customer Churn Distribution",
            hole=0.45
        )
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        fig = px.histogram(
            df,
            x="Contract",
            color="Churn",
            barmode="group",
            title="Churn by Contract Type"
        )
        st.plotly_chart(fig, use_container_width=True)

    st.subheader("Customer Dataset Preview")
    st.dataframe(df.head(10), use_container_width=True)

# -----------------------------
# CUSTOMER ANALYSIS
# -----------------------------
elif page == "Customer Analysis":

    st.header("Customer Demographics")

    col1, col2 = st.columns(2)

    with col1:
        fig = px.histogram(
            df,
            x="gender",
            color="Churn",
            barmode="group",
            title="Churn by Gender"
        )
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        fig = px.histogram(
            df,
            x="SeniorCitizen",
            color="Churn",
            barmode="group",
            title="Churn by Senior Citizen Status"
        )
        st.plotly_chart(fig, use_container_width=True)

    col1, col2 = st.columns(2)

    with col1:
        fig = px.histogram(
            df,
            x="Partner",
            color="Churn",
            barmode="group",
            title="Churn by Partner Status"
        )
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        fig = px.histogram(
            df,
            x="Dependents",
            color="Churn",
            barmode="group",
            title="Churn by Dependents"
        )
        st.plotly_chart(fig, use_container_width=True)

    st.subheader("Customer Tenure Distribution")

    fig = px.histogram(
        df,
        x="tenure",
        color="Churn",
        nbins=30,
        title="Churn by Customer Tenure"
    )
    st.plotly_chart(fig, use_container_width=True)

# -----------------------------
# SERVICES ANALYSIS
# -----------------------------
elif page == "Services Analysis":

    st.header("Services and Churn Analysis")

    service_columns = [
        "PhoneService",
        "MultipleLines",
        "InternetService",
        "OnlineSecurity",
        "OnlineBackup",
        "DeviceProtection",
        "TechSupport",
        "StreamingTV",
        "StreamingMovies"
    ]

    for service in service_columns:

        fig = px.histogram(
            df,
            x=service,
            color="Churn",
            barmode="group",
            title=f"Churn by {service}"
        )

        st.plotly_chart(fig, use_container_width=True)

# -----------------------------
# CONTRACT ANALYSIS
# -----------------------------
elif page == "Contract Analysis":

    st.header("Contract and Revenue Analysis")

    col1, col2 = st.columns(2)

    with col1:
        fig = px.histogram(
            df,
            x="Contract",
            color="Churn",
            barmode="group",
            title="Churn by Contract Type"
        )
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        fig = px.histogram(
            df,
            x="PaymentMethod",
            color="Churn",
            barmode="group",
            title="Churn by Payment Method"
        )
        st.plotly_chart(fig, use_container_width=True)

    col1, col2 = st.columns(2)

    with col1:
        fig = px.box(
            df,
            x="Churn",
            y="MonthlyCharges",
            color="Churn",
            title="Monthly Charges by Churn Status"
        )
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        fig = px.box(
            df,
            x="Churn",
            y="tenure",
            color="Churn",
            title="Tenure by Churn Status"
        )
        st.plotly_chart(fig, use_container_width=True)

    st.subheader("Average Monthly Charges by Contract")

    contract_revenue = (
        df.groupby("Contract", as_index=False)["MonthlyCharges"]
        .mean()
    )

    fig = px.bar(
        contract_revenue,
        x="Contract",
        y="MonthlyCharges",
        title="Average Monthly Charges by Contract"
    )
    st.plotly_chart(fig, use_container_width=True)

# -----------------------------
# CHURN PREDICTION
# -----------------------------
elif page == "Churn Prediction":

    st.header("Predict Customer Churn")

    st.write(
        "Enter customer details below to estimate their churn risk "
        "using the trained machine learning model."
    )

    try:
        model = load_model()

        feature_columns = [
            col for col in df.columns
            if col not in ["customerID", "Churn"]
        ]

        with st.form("prediction_form"):

            st.subheader("Customer Information")

            user_input = {}

            col1, col2 = st.columns(2)

            for index, column in enumerate(feature_columns):

                target_col = col1 if index % 2 == 0 else col2

                with target_col:

                    if pd.api.types.is_numeric_dtype(df[column]):

                        min_value = float(df[column].min())
                        max_value = float(df[column].max())
                        default_value = float(df[column].median())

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
                        options = sorted(
                            df[column].dropna().astype(str).unique().tolist()
                        )

                        user_input[column] = st.selectbox(
                            column,
                            options
                        )

            submitted = st.form_submit_button(
                "Predict Churn",
                type="primary"
            )

        if submitted:

            input_df = pd.DataFrame(
                [user_input],
                columns=feature_columns
            )

            prediction = model.predict(input_df)[0]
            probability = model.predict_proba(input_df)[0][1]

            st.divider()
            st.subheader("Prediction Result")

            col1, col2 = st.columns(2)

            with col1:
                if prediction == 1:
                    st.error("Customer is likely to churn")
                else:
                    st.success("Customer is likely to stay")

            with col2:
                st.metric(
                    "Churn Probability",
                    f"{probability * 100:.2f}%"
                )

            if probability < 0.30:
                st.success("Low Churn Risk")
            elif probability < 0.60:
                st.warning("Medium Churn Risk")
            else:
                st.error("High Churn Risk")

    except FileNotFoundError:
        st.error(
            "Saved model file not found. "
            "Please check reports/best_churn_model.pkl."
        )

    except Exception as e:
        st.error(f"Prediction error: {e}")

# -----------------------------
# FOOTER
# -----------------------------
st.sidebar.divider()
st.sidebar.caption("Built with Python, Machine Learning & Streamlit")
