
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv(
    "01.Data/processed/maharashtra_districts_2011.csv"
)

print("Dataset loaded successfully!")
print(df.head())


df["Female_Percentage"] = (
    df["Female_Population"] / df["Population"]
) * 100

print("\nFemale Population Percentage:")

print(
    df[["District_Name", "Female_Percentage"]]
    .head(10)
)


df["Worker_Rate"] = (
    df["Total_Workers"] / df["Population"]
) * 100

print("\nWorker Participation Rate:")

print(
    df[["District_Name", "Worker_Rate"]]
    .head(10)
)


top_workers = df.sort_values(
    by="Worker_Rate",
    ascending=False
).head(5)

print("\nTop 5 Districts by Worker Rate:")

print(
    top_workers[
        ["District_Name", "Worker_Rate"]
    ]
)


plt.figure(figsize=(10, 6))

plt.scatter(
    df["Literacy_Rate"],
    df["Population"]
)

plt.xlabel("Literacy Rate (%)")
plt.ylabel("Population")

plt.title(
    "Literacy Rate vs Population "
    "in Maharashtra Districts (2011)"
)

plt.grid(True)

plt.show()


selected_columns = [
    "Population",
    "Male_Population",
    "Female_Population",
    "Literacy_Rate",
    "Sex_Ratio",
    "Total_Workers"
]

correlation = df[selected_columns].corr()

print("\nCorrelation Matrix:")

print(correlation.round(2))


import seaborn as sns

plt.figure(figsize=(10, 7))

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Maharashtra District Correlation Matrix")

plt.show()


df.to_csv(
    "01.Data/processed/maharashtra_advanced_analysis.csv",
    index=False
)

print("\nAdvanced dataset saved successfully!")


