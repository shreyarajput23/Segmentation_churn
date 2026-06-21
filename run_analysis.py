from __future__ import annotations

from pathlib import Path

from src.analytics import export_outputs, overall_kpis
from src.data_loader import load_data


def main() -> None:
    project_root = Path(__file__).resolve().parent
    data_path = project_root / "Churn_Modelling.csv"
    output_path = project_root / "outputs"

    df = load_data(data_path)
    kpis = overall_kpis(df)
    files = export_outputs(df, output_path)

    print("Analysis completed.")
    print(f"Rows loaded: {len(df)}")
    print(f"Overall churn rate: {kpis['overall_churn_rate']:.2%}")
    print(f"High-value churn rate: {kpis['high_value_churn_rate']:.2%}")
    print(f"Files generated: {len(files)}")


if __name__ == "__main__":
    main()
