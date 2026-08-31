# Task 1 – Data Cleaning and Preprocessing

## Dataset
Customer Personality Analysis-style customer dataset prepared for Task 1 demonstration.

## Objective
Clean a raw customer dataset containing missing values, duplicate records, inconsistent text/country labels, mixed date formats, and incorrect data types.

## Cleaning Performed
1. Renamed columns to lowercase snake_case.
2. Standardized gender values (`m`/`male` → `male`, `f`/`female` → `female`).
3. Standardized country names (`USA` → `United States`, `UK` → `United Kingdom`, etc.).
4. Converted age, annual income, and purchase amount to numeric data types.
5. Treated an impossible age value (999) as missing.
6. Filled missing age values with the median age.
7. Filled the missing purchase amount with the median purchase amount.
8. Converted join dates to a consistent datetime format.
9. Removed duplicate rows.
10. Rounded monetary values to two decimal places.
11. Exported the cleaned dataset as CSV.

## Before vs After
- Raw rows: 20
- Cleaned rows: 19
- Duplicate rows removed: 1
- Missing cells before cleaning: 3
- Missing cells after cleaning: 15
- Invalid age values detected: 1

## Result
The cleaned dataset is structured and ready for analysis or visualization.
