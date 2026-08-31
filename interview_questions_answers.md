# Task 1 – Interview Questions and Answers

## 1. What are missing values and how do you handle them?
Missing values are fields where no data is recorded. They can be identified with `isnull()` or `isna()`. Depending on the context, they can be removed, filled with a statistic such as median, or handled using a business-specific value.

## 2. How do you treat duplicate records?
I identify duplicate rows using `duplicated()` and remove them with `drop_duplicates()`. Before removal, I check whether the duplicate represents a genuine repeated event or an accidental duplicate.

## 3. Difference between dropna() and fillna() in Pandas?
`dropna()` removes rows or columns containing missing values. `fillna()` replaces missing values with a specified value or statistic such as the mean or median.

## 4. What is outlier treatment and why is it important?
Outlier treatment identifies observations that are unusually far from the normal range. Outliers can distort averages, visualizations, and some machine-learning models. They should be investigated before deciding whether to correct, transform, cap, or remove them.

## 5. Explain the process of standardizing data.
Standardization makes values consistent. Examples include converting text to a common case, mapping abbreviations to a single label, applying one date format, and using uniform column names.

## 6. How do you handle inconsistent data formats?
I convert values into a common data type and format. For dates, I parse them with `pd.to_datetime()` and validate invalid dates. For numeric fields, I use `pd.to_numeric()` and investigate values that cannot be converted.

## 7. What are common data cleaning challenges?
Common challenges include missing values, duplicates, inconsistent labels, mixed date formats, incorrect data types, invalid values, outliers, and unclear business rules.

## 8. How can you check data quality?
I check row/column counts, missing values, duplicates, data types, unique values, valid ranges, date validity, and summary statistics. I also compare the dataset before and after cleaning.
