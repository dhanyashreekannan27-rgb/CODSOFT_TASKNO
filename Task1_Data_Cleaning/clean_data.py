
import pandas as pd

# Load dataset
df = pd.read_csv("data.csv")

# Display original dataset
print("ORIGINAL DATASET")
print(df)

# Check dataset information
print("\nDATASET INFORMATION")
print(df.info())

# Check missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# Check duplicate records
print("\nDUPLICATE RECORDS")
print(df.duplicated().sum())

# Remove duplicates
df = df.drop_duplicates()

# Handle missing values
df["Age"] = df["Age"].fillna(df["Age"].median())
df["City"] = df["City"].fillna("Unknown")
df["Salary"] = df["Salary"].fillna(df["Salary"].median())

# Correct invalid age values
df.loc[df["Age"] > 100, "Age"] = df["Age"].median()

# Save cleaned dataset
df.to_csv("cleaned_data.csv", index=False)

print("\nCLEANED DATASET")
print(df)

print("\nCleaned dataset saved successfully!")