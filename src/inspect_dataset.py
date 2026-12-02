
import pandas as pd

# Load the Excel dataset
file_path = "data/raw/Online Retail.xlsx"

df = pd.read_excel(file_path, engine="openpyxl")

print("\nFIRST FIVE RECORDS:")
print(df.head())

print("\nDATASET SHAPE:")
print(df.shape)

print("\nCOLUMN NAMES:")
print(df.columns.tolist())

print("\nDATA TYPES:")
print(df.dtypes)

print("\nMISSING VALUES:")
print(df.isnull().sum())

print("\nDATASET INFORMATION:")
df.info()
