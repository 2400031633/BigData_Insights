
import pandas as pd

# Load dataset
df = pd.read_excel(
    "data/raw/Online Retail.xlsx",
    engine="openpyxl"
)

# 1. Total missing values
print("\nTOTAL MISSING VALUES:")
print(df.isnull().sum())

# 2. Missing value percentage
print("\nMISSING VALUE PERCENTAGE:")
missing_percentage = (df.isnull().sum() / len(df)) * 100
print(missing_percentage.round(2))

# 3. Total duplicate records
print("\nDUPLICATE RECORDS:")
print(df.duplicated().sum())

# 4. Dataset dimensions
print("\nDATASET SHAPE:")
print(df.shape)
