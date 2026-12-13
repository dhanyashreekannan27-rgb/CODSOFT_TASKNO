
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load customer dataset
df = pd.read_csv("customers.csv")

print("CUSTOMER DATA ANALYSIS")
print("\nOriginal Dataset:")
print(df)

# 1. Customer summary
print("\nCUSTOMER SUMMARY:")
print(df.describe())

# 2. Customer segmentation
df["CustomerSegment"] = pd.qcut(
    df["TotalSpent"],
    q=3,
    labels=["Low Value", "Medium Value", "High Value"]
)

print("\nCUSTOMER SEGMENTS:")
print(df[["CustomerID", "TotalSpent", "CustomerSegment"]])

# 3. Average spending by location
print("\nSPENDING BY LOCATION:")
print(df.groupby("Location")["TotalSpent"].mean())

# 4. Most valuable customers
print("\nTOP 5 VALUABLE CUSTOMERS:")
print(df.nlargest(5, "TotalSpent"))

# 5. Customer purchasing behaviour
print("\nAVERAGE TOTAL ORDERS:")
print(df["TotalOrders"].mean())

# 6. Visualization
sns.set_theme(style="whitegrid")

# Bar chart
plt.figure(figsize=(8, 5))
df.groupby("Location")["TotalSpent"].mean().plot(kind="bar")
plt.title("Average Customer Spending by Location")
plt.xlabel("Location")
plt.ylabel("Average Spending")
plt.tight_layout()
plt.savefig("location_spending.png")
plt.close()

# Scatter plot
plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x="Age", y="TotalSpent",
                hue="CustomerSegment")
plt.title("Age vs Customer Spending")
plt.tight_layout()
plt.savefig("age_spending.png")
plt.close()

# Pie chart
plt.figure(figsize=(7, 7))
df["CustomerSegment"].value_counts().plot(
    kind="pie", autopct="%1.1f%%"
)
plt.title("Customer Segmentation")
plt.ylabel("")
plt.tight_layout()
plt.savefig("customer_segments.png")
plt.close()

# 7. Save analyzed dataset
df.to_csv("customer_analysis.csv", index=False)

# 8. Save report
with open("Customer_Report.txt", "w") as file:
    file.write("CUSTOMER DATA ANALYSIS REPORT\n\n")
    file.write("Customer Summary:\n")
    file.write(str(df.describe()))
    file.write("\n\nCustomer Segments:\n")
    file.write(str(df["CustomerSegment"].value_counts()))
    file.write("\n\nAverage Spending by Location:\n")
    file.write(str(df.groupby("Location")["TotalSpent"].mean()))
    file.write("\n\nTop 5 Customers:\n")
    file.write(str(df.nlargest(5, "TotalSpent")))

print("\nCUSTOMER ANALYSIS COMPLETED SUCCESSFULLY!")
print("All reports and charts saved!")
