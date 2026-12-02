
import pandas as pd

# 1. Load original dataset
df = pd.read_excel(
    "data/raw/Online Retail.xlsx",
    engine="openpyxl"
)

print("Original dataset shape:", df.shape)

# 2. Remove exact duplicate records
df = df.drop_duplicates()

print("After removing duplicates:", df.shape)

# 3. Remove rows with missing product descriptions
df = df.dropna(subset=["Description"])

# 4. Remove unnecessary spaces from descriptions
df["Description"] = df["Description"].str.strip()

# 5. Remove records with zero quantity
df = df[df["Quantity"] != 0]

# 6. Remove invalid zero or negative prices
df = df[df["UnitPrice"] > 0]

# 7. Preserve negative quantities as possible returns
df["IsReturn"] = df["Quantity"] < 0

# 8. Calculate transaction revenue
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

# 9. Display cleaned dataset
print("\nCLEANED DATASET:")
print(df.head())

# 10. Display final information
print("\nFINAL DATASET SHAPE:")
print(df.shape)

print("\nREMAINING MISSING VALUES:")
print(df.isnull().sum())

print("\nRETURN TRANSACTIONS:")
print(df["IsReturn"].sum())

# 11. Save cleaned dataset
df.to_csv(
    "data/processed/cleaned_retail_data.csv",
    index=False
)

print("\nCleaned dataset saved successfully!")
