from __future__ import annotations

from pathlib import Path

import pandas as pd


def overall_kpis(df: pd.DataFrame) -> dict[str, float]:
    overall_churn = df["Exited"].mean()
    inactive_churn = df.loc[df["IsActiveMember"] == 0, "Exited"].mean()
    active_churn = df.loc[df["IsActiveMember"] == 1, "Exited"].mean()
    high_value_churn = df.loc[df["ValueSegment"] == "High-value", "Exited"].mean()

    geography_churn = df.groupby("Geography", observed=False)["Exited"].mean()
    risk_index = geography_churn.max() / overall_churn if overall_churn else 0.0

    return {
        "overall_churn_rate": overall_churn,
        "inactive_churn_rate": inactive_churn,
        "active_churn_rate": active_churn,
        "high_value_churn_rate": high_value_churn,
        "geographic_risk_index": risk_index,
    }


def segment_churn(df: pd.DataFrame, column: str) -> pd.DataFrame:
    result = (
        df.groupby(column, observed=False)
        .agg(
            customers=("CustomerId", "count"),
            churned_customers=("Exited", "sum"),
            average_balance=("Balance", "mean"),
            average_salary=("EstimatedSalary", "mean"),
        )
        .reset_index()
    )
    result["segment_churn_rate"] = result["churned_customers"] / result["customers"]
    result["churn_contribution"] = result["churned_customers"] / max(df["Exited"].sum(), 1)
    return result.sort_values("segment_churn_rate", ascending=False)


def churn_profile(df: pd.DataFrame) -> pd.DataFrame:
    return (
        df.groupby("ExitedLabel", observed=False)
        .agg(
            customers=("CustomerId", "count"),
            average_age=("Age", "mean"),
            average_credit_score=("CreditScore", "mean"),
            average_tenure=("Tenure", "mean"),
            average_balance=("Balance", "mean"),
            average_salary=("EstimatedSalary", "mean"),
        )
        .reset_index()
    )


def geography_age_table(df: pd.DataFrame) -> pd.DataFrame:
    return (
        df.pivot_table(
            index="Geography",
            columns="AgeGroup",
            values="Exited",
            aggfunc="mean",
            observed=False,
        )
        .fillna(0.0)
        .reset_index()
    )


def executive_summary_text(df: pd.DataFrame) -> str:
    kpis = overall_kpis(df)
    geography = segment_churn(df, "Geography").iloc[0]
    age = segment_churn(df, "AgeGroup").iloc[0]
    balance = segment_churn(df, "BalanceSegment").iloc[0]

    return f"""# Executive Summary

## Overview

This analysis examines customer churn in a European banking dataset using segmentation by geography, age, tenure, credit score, balance, and activity level.

## Main findings

- Overall churn rate: {kpis['overall_churn_rate']:.2%}
- Highest-risk geography: {geography['Geography']} ({geography['segment_churn_rate']:.2%})
- Highest-risk age group: {age['AgeGroup']} ({age['segment_churn_rate']:.2%})
- Highest-risk balance segment: {balance['BalanceSegment']} ({balance['segment_churn_rate']:.2%})
- High-value churn rate: {kpis['high_value_churn_rate']:.2%}
- Inactive churn rate: {kpis['inactive_churn_rate']:.2%}
- Active churn rate: {kpis['active_churn_rate']:.2%}

## Conclusion

The results show that churn is concentrated in specific customer groups. Geography, age, and customer inactivity are important factors. High-value customer churn should also be monitored because it may lead to greater financial loss for the bank.
"""


def research_notes_text(df: pd.DataFrame) -> str:
    profile = churn_profile(df)
    churned = profile.loc[profile["ExitedLabel"] == "Churned"].iloc[0]
    retained = profile.loc[profile["ExitedLabel"] == "Retained"].iloc[0]

    return f"""# Research Notes

## Aim

To study customer churn patterns in European banking and identify the customer groups with higher risk of leaving the bank.

## Steps followed

1. Loaded the dataset.
2. Checked required columns and binary fields.
3. Removed non-analytical fields such as `Surname`.
4. Created segmentation columns for age, credit score, tenure, and balance.
5. Calculated overall and segment-wise churn rates.
6. Compared churned and retained customers.

## Profile comparison

- Average age of churned customers: {churned['average_age']:.2f}
- Average age of retained customers: {retained['average_age']:.2f}
- Average balance of churned customers: {churned['average_balance']:.2f}
- Average balance of retained customers: {retained['average_balance']:.2f}
- Average credit score of churned customers: {churned['average_credit_score']:.2f}
- Average credit score of retained customers: {retained['average_credit_score']:.2f}

## Interpretation

Customers do not leave equally across all segments. Some age groups, regions, and financial groups have clearly higher churn. Inactive customers also show higher churn than active customers.

## Recommendation

Banks should use segment-based retention planning instead of applying the same retention action to all customers.
"""


def presentation_notes_text(df: pd.DataFrame) -> str:
    kpis = overall_kpis(df)
    geography = segment_churn(df, "Geography").iloc[0]
    age = segment_churn(df, "AgeGroup").iloc[0]

    return f"""# Presentation Notes

## Slide 1: Introduction

This project is about customer churn analysis in European banking.

## Slide 2: Problem

Banks lose value when customers leave, but they often do not know which segments are causing the highest churn.

## Slide 3: Objectives

- Find the overall churn rate
- Compare churn across customer groups
- Identify high-risk segments

## Slide 4: Important results

- Overall churn rate: {kpis['overall_churn_rate']:.2%}
- Highest-risk geography: {geography['Geography']}
- Highest-risk age group: {age['AgeGroup']}
- High-value churn rate: {kpis['high_value_churn_rate']:.2%}

## Slide 5: Conclusion

Churn is higher in some customer groups, so targeted retention strategies are more useful than general strategies.
"""


def export_outputs(df: pd.DataFrame, output_dir: str | Path) -> list[Path]:
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    files = {
        "geography_churn.csv": segment_churn(df, "Geography"),
        "age_group_churn.csv": segment_churn(df, "AgeGroup"),
        "credit_score_churn.csv": segment_churn(df, "CreditScoreBand"),
        "tenure_churn.csv": segment_churn(df, "TenureGroup"),
        "balance_churn.csv": segment_churn(df, "BalanceSegment"),
        "profile_comparison.csv": churn_profile(df),
        "geography_age_table.csv": geography_age_table(df),
    }

    written: list[Path] = []
    for name, frame in files.items():
        path = output_path / name
        frame.to_csv(path, index=False)
        written.append(path)

    summary_path = output_path / "executive_summary.md"
    summary_path.write_text(executive_summary_text(df), encoding="utf-8")
    written.append(summary_path)

    research_path = output_path / "research_notes.md"
    research_path.write_text(research_notes_text(df), encoding="utf-8")
    written.append(research_path)

    presentation_path = output_path / "presentation_notes.md"
    presentation_path.write_text(presentation_notes_text(df), encoding="utf-8")
    written.append(presentation_path)

    return written
