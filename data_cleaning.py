import pandas as pd

# Load the dataset
df = pd.read_csv("data/customer_data.csv")

# Display the first 5 rows
print("First 5 rows:")
print(df.head())

# Display dataset shape
print("\nDataset Shape:")
print(df.shape)

# Display column names and data types
print("\nDataset Information:")
print(df.info())

# Display statistical summary
print("\nStatistical Summary:")
print(df.describe(include="all"))
# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Check duplicate records
print("\nNumber of Duplicate Records:")
print(df.duplicated().sum())

# Display duplicate records
print("\nDuplicate Records:")
print(df[df.duplicated()])
# Handle missing Age values using median
df["Age"] = pd.to_numeric(df["Age"], errors="coerce")
df["Age"] = df["Age"].fillna(df["Age"].median())

# Handle missing Purchase Amount
df["Purchase_Amount"] = pd.to_numeric(
    df["Purchase_Amount"], errors="coerce"
)
df["Purchase_Amount"] = df["Purchase_Amount"].fillna(
    df["Purchase_Amount"].median()
)

# Handle missing Purchase Date
df["Purchase_Date"] = pd.to_datetime(
    df["Purchase_Date"], errors="coerce"
)

df["Purchase_Date"] = df["Purchase_Date"].fillna(
    df["Purchase_Date"].mode()[0]
)

print("\nMissing values after cleaning:")
print(df.isnull().sum())
# Remove duplicate records
df = df.drop_duplicates()

print("\nDuplicate records after cleaning:")
print(df.duplicated().sum())
# Standardize Gender values
df["Gender"] = df["Gender"].replace({
    "male": "Male",
    "M": "Male",
    "female": "Female"
})

# Standardize City values
df["City"] = df["City"].str.title()
# Save cleaned dataset
df.to_csv("data/cleaned_customer_data.csv", index=False)

print("\nCleaned dataset saved successfully!")