
import pandas as pd

# Load cleaned dataset from Task 1
df = pd.read_csv("../Task1_Data_Cleaning/cleaned_data.csv")

# 1. Display dataset
print("EXPLORATORY DATA ANALYSIS")
print("\nDATASET:")
print(df)

# 2. Dataset information
print("\nDATASET INFORMATION:")
print(df.info())

# 3. Descriptive statistics
print("\nDESCRIPTIVE STATISTICS:")
print(df.describe())

# 4. Department distribution
print("\nEMPLOYEE COUNT BY DEPARTMENT:")
print(df["Department"].value_counts())

# 5. City distribution
print("\nEMPLOYEE COUNT BY CITY:")
print(df["City"].value_counts())

# 6. Average salary by department
print("\nAVERAGE SALARY BY DEPARTMENT:")
print(df.groupby("Department")["Salary"].mean())

# 7. Correlation
print("\nNUMERICAL CORRELATION:")
print(df[["Age", "Salary"]].corr())

# 8. Detect outliers using IQR
print("\nOUTLIER DETECTION:")

for column in ["Age", "Salary"]:
    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)
    IQR = Q3 - Q1

    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR

    outliers = df[
        (df[column] < lower) |
        (df[column] > upper)
    ]

    print(f"\n{column} Outliers:")
    print(outliers)

# 9. Business findings
print("\nBUSINESS FINDINGS:")
print("Total employees:", len(df))
print("Highest salary:", df["Salary"].max())
print("Lowest salary:", df["Salary"].min())
print("Average salary:", df["Salary"].mean())

# 10. Save analysis report
with open("EDA_Report.txt", "w") as file:
    file.write("EXPLORATORY DATA ANALYSIS REPORT\n\n")
    file.write(str(df.describe()))
    file.write("\n\nDepartment Distribution:\n")
    file.write(str(df["Department"].value_counts()))
    file.write("\n\nAverage Salary by Department:\n")
    file.write(str(df.groupby("Department")["Salary"].mean()))

print("\nEDA ANALYSIS COMPLETED SUCCESSFULLY!")