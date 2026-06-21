# Research Notes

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

- Average age of churned customers: 44.84
- Average age of retained customers: 37.41
- Average balance of churned customers: 91108.54
- Average balance of retained customers: 72745.30
- Average credit score of churned customers: 645.35
- Average credit score of retained customers: 651.85

## Interpretation

Customers do not leave equally across all segments. Some age groups, regions, and financial groups have clearly higher churn. Inactive customers also show higher churn than active customers.

## Recommendation

Banks should use segment-based retention planning instead of applying the same retention action to all customers.
