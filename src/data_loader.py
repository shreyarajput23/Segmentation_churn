from __future__ import annotations

from pathlib import Path

import pandas as pd


REQUIRED_COLUMNS = {
    "CustomerId",
    "CreditScore",
    "Geography",
    "Gender",
    "Age",
    "Tenure",
    "Balance",
    "NumOfProducts",
    "HasCrCard",
    "IsActiveMember",
    "EstimatedSalary",
    "Exited",
}


def load_data(csv_path: str | Path) -> pd.DataFrame:
    df = pd.read_csv(csv_path)
    missing = REQUIRED_COLUMNS.difference(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")

    for column in ["Exited", "HasCrCard", "IsActiveMember"]:
        values = set(df[column].dropna().unique().tolist())
        if not values.issubset({0, 1}):
            raise ValueError(f"Column {column} contains non-binary values: {values}")

    cleaned = df.copy()
    if "Surname" in cleaned.columns:
        cleaned = cleaned.drop(columns=["Surname"])

    cleaned["AgeGroup"] = pd.cut(
        cleaned["Age"],
        bins=[-1, 29, 45, 60, 150],
        labels=["<30", "30-45", "46-60", "60+"],
    )
    cleaned["CreditScoreBand"] = pd.cut(
        cleaned["CreditScore"],
        bins=[-1, 579, 719, 1000],
        labels=["Low", "Medium", "High"],
    )
    cleaned["TenureGroup"] = pd.cut(
        cleaned["Tenure"],
        bins=[-1, 3, 7, 20],
        labels=["New", "Mid-term", "Long-term"],
    )
    cleaned["BalanceSegment"] = pd.cut(
        cleaned["Balance"],
        bins=[-0.01, 0, 100000, float("inf")],
        labels=["Zero-balance", "Low-balance", "High-balance"],
    )

    balance_cutoff = cleaned["Balance"].quantile(0.75)
    salary_cutoff = cleaned["EstimatedSalary"].quantile(0.75)
    cleaned["ValueSegment"] = "Standard"
    cleaned.loc[
        (cleaned["Balance"] >= balance_cutoff) | (cleaned["EstimatedSalary"] >= salary_cutoff),
        "ValueSegment",
    ] = "High-value"

    cleaned["ExitedLabel"] = cleaned["Exited"].map({0: "Retained", 1: "Churned"})
    return cleaned
