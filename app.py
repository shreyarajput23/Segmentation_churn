from __future__ import annotations

from pathlib import Path

import pandas as pd
import streamlit as st

from src.analytics import churn_profile, geography_age_table, overall_kpis, segment_churn
from src.data_loader import load_data


st.set_page_config(page_title="Bank Churn Analysis", layout="wide")


@st.cache_data
def get_data() -> pd.DataFrame:
    project_root = Path(__file__).resolve().parent
    return load_data(project_root / "Churn_Modelling.csv")


df = get_data()

st.title("Customer Segmentation and Churn Pattern Analytics")
st.write("This dashboard shows basic churn analysis for the European banking dataset.")

st.sidebar.header("Filters")
selected_geography = st.sidebar.multiselect(
    "Geography",
    sorted(df["Geography"].astype(str).unique().tolist()),
    default=sorted(df["Geography"].astype(str).unique().tolist()),
)
selected_gender = st.sidebar.multiselect(
    "Gender",
    sorted(df["Gender"].astype(str).unique().tolist()),
    default=sorted(df["Gender"].astype(str).unique().tolist()),
)
selected_age = st.sidebar.multiselect(
    "Age Group",
    df["AgeGroup"].astype(str).unique().tolist(),
    default=df["AgeGroup"].astype(str).unique().tolist(),
)

filtered_df = df[
    df["Geography"].astype(str).isin(selected_geography)
    & df["Gender"].astype(str).isin(selected_gender)
    & df["AgeGroup"].astype(str).isin(selected_age)
].copy()

if filtered_df.empty:
    st.warning("No data available for the selected filters.")
    st.stop()

kpis = overall_kpis(filtered_df)

col1, col2, col3, col4 = st.columns(4)
col1.metric("Customers", f"{len(filtered_df):,}")
col2.metric("Overall Churn Rate", f"{kpis['overall_churn_rate']:.2%}")
col3.metric("High-Value Churn Rate", f"{kpis['high_value_churn_rate']:.2%}")
col4.metric("Geographic Risk Index", f"{kpis['geographic_risk_index']:.2f}")

st.header("1. Overall Churn Summary")
status_counts = filtered_df["ExitedLabel"].value_counts().rename_axis("Status").reset_index(name="Customers")
left, right = st.columns(2)
left.dataframe(status_counts, use_container_width=True, hide_index=True)
right.bar_chart(filtered_df.groupby("ExitedLabel", observed=False)["CustomerId"].count())

st.header("2. Churn by Geography")
geo_churn = segment_churn(filtered_df, "Geography")
left, right = st.columns(2)
left.dataframe(geo_churn, use_container_width=True, hide_index=True)
right.bar_chart(geo_churn.set_index("Geography")["segment_churn_rate"])

st.header("3. Churn by Age and Tenure")
age_churn = segment_churn(filtered_df, "AgeGroup")
tenure_churn = segment_churn(filtered_df, "TenureGroup")
left, right = st.columns(2)
left.dataframe(age_churn, use_container_width=True, hide_index=True)
right.dataframe(tenure_churn, use_container_width=True, hide_index=True)

st.header("4. Geography and Age Interaction")
st.dataframe(geography_age_table(filtered_df), use_container_width=True, hide_index=True)

st.header("5. Churned vs Retained Profile")
st.dataframe(churn_profile(filtered_df), use_container_width=True, hide_index=True)

st.header("6. Raw Data")
st.dataframe(filtered_df, use_container_width=True)
