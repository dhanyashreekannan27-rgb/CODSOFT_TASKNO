
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("../Task1_Data_Cleaning/cleaned_data.csv")

sns.set_theme(style="whitegrid")

# 1. Bar Chart
plt.figure(figsize=(8, 5))
df.groupby("Department")["Salary"].mean().plot(kind="bar")
plt.title("Average Salary by Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")
plt.tight_layout()
plt.savefig("bar_chart.png")
plt.close()

# 2. Line Chart
plt.figure(figsize=(8, 5))
plt.plot(df["Name"], df["Salary"], marker="o")
plt.title("Salary by Employee")
plt.xlabel("Employee")
plt.ylabel("Salary")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("line_chart.png")
plt.close()

# 3. Pie Chart
plt.figure(figsize=(7, 7))
df["Department"].value_counts().plot(kind="pie", autopct="%1.1f%%")
plt.title("Department Distribution")
plt.ylabel("")
plt.tight_layout()
plt.savefig("pie_chart.png")
plt.close()

# 4. Histogram
plt.figure(figsize=(8, 5))
plt.hist(df["Age"], bins=5, edgecolor="black")
plt.title("Age Distribution")
plt.xlabel("Age")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("histogram.png")
plt.close()

# 5. Scatter Plot
plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x="Age", y="Salary", hue="Department")
plt.title("Age vs Salary")
plt.tight_layout()
plt.savefig("scatter_plot.png")
plt.close()

print("All 5 charts created successfully!")
