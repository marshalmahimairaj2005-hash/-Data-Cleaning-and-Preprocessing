import pandas as pd
import numpy as np

# Load raw data
df = pd.read_csv("raw_customer_dataset.csv")

# Standardize column names
df.columns = (
    df.columns.str.strip()
      .str.lower()
      .str.replace(r"[^a-z0-9]+", "_", regex=True)
      .str.strip("_")
)

# Standardize text
df["gender"] = df["gender"].astype("string").str.strip().str.lower().replace({
    "m": "male", "f": "female"
})

df["country"] = df["country"].astype("string").str.strip().str.lower().replace({
    "india": "India",
    "usa": "United States",
    "united states": "United States",
    "uk": "United Kingdom",
    "united kingdom": "United Kingdom"
})

# Convert data types
df["age"] = pd.to_numeric(df["age"], errors="coerce")
df["annual_income"] = pd.to_numeric(df["annual_income"], errors="coerce")
df["purchase_amount"] = pd.to_numeric(df["purchase_amount"], errors="coerce")

# Handle invalid age and missing age
df.loc[~df["age"].between(18, 100), "age"] = np.nan
df["age"] = df["age"].fillna(df["age"].median()).round().astype(int)

# Handle missing purchase amount
df["purchase_amount"] = df["purchase_amount"].fillna(df["purchase_amount"].median())

# Standardize dates
df["join_date"] = pd.to_datetime(df["join_date"], dayfirst=True, errors="coerce")

# Remove duplicates
df = df.drop_duplicates()

# Round monetary columns
df["annual_income"] = df["annual_income"].round(2)
df["purchase_amount"] = df["purchase_amount"].round(2)

# Save
df.to_csv("cleaned_customer_dataset.csv", index=False, date_format="%d-%m-%Y")
print("Cleaning completed successfully.")
