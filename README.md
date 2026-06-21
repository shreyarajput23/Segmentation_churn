# Customer Segmentation and Churn Pattern Analytics in European Banking

## Project overview

This project studies customer churn in a European banking dataset. The main goal is to identify which customer groups are more likely to leave the bank and to present the results in a simple Streamlit dashboard.

In this dataset:

- `Exited = 1` means the customer left the bank
- `Exited = 0` means the customer stayed with the bank

## Objectives

- Calculate the overall churn rate
- Compare churn across geography, age, tenure, credit score, and balance groups
- Identify high-risk customer segments
- Study churn among high-value customers
- Prepare a simple dashboard and written summary

## Dataset

File used:

- `Churn_Modelling.csv`

Important columns:

- `CustomerId`
- `CreditScore`
- `Geography`
- `Gender`
- `Age`
- `Tenure`
- `Balance`
- `NumOfProducts`
- `HasCrCard`
- `IsActiveMember`
- `EstimatedSalary`
- `Exited`

## Project files

- `app.py` : Streamlit dashboard
- `run_analysis.py` : runs the analysis and creates output files
- `src/data_loader.py` : loads the dataset and creates segment columns
- `src/analytics.py` : KPI and summary functions
- `outputs/` : generated project outputs

## How to run

Open a terminal in the project folder and run:

```powershell
cd C:\Users\pc\bank_churn_project_classic
python run_analysis.py
streamlit run app.py
```

If packages are missing, install them using:

```powershell
python -m pip install -r requirements.txt
```

## Output files

After running `python run_analysis.py`, the project creates:

- `outputs/executive_summary.md`
- `outputs/research_notes.md`
- `outputs/presentation_notes.md`
- segment summary CSV files

## Current findings from this dataset

- Overall churn rate: `20.37%`
- Highest-risk geography: `Germany`
- Highest-risk age group: `46-60`
- High-value churn rate: `22.27%`
- Inactive churn rate: `26.85%`

## Submission suggestion

You can submit:

1. The full project folder
2. Dashboard screenshots
3. `outputs/executive_summary.md`
4. `outputs/research_notes.md`
5. `outputs/presentation_notes.md`
