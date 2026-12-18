
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Load dataset
df = pd.read_csv(
    "01.Data/processed/maharashtra_districts_2011.csv"
)

# Create output folder
os.makedirs("04.Reports/figures", exist_ok=True)

sns.set_theme(style="whitegrid")

# 1. Top 10 populated districts
top_10 = df.nlargest(10, "Population")

plt.figure(figsize=(12, 6))
sns.barplot(
    data=top_10,
    x="Population",
    y="District_Name"
)
plt.title("Top 10 Most Populated Districts – Maharashtra")
plt.xlabel("Population")
plt.ylabel("District")
plt.tight_layout()
plt.savefig("04.Reports/figures/top_population.png")
plt.show()


# 2. Literacy rate comparison
literacy = df.sort_values(
    "Literacy_Rate", ascending=False
).head(10)

plt.figure(figsize=(12, 6))
sns.barplot(
    data=literacy,
    x="Literacy_Rate",
    y="District_Name"
)
plt.title("Top 10 Districts by Literacy Rate")
plt.xlabel("Literacy Rate (%)")
plt.ylabel("District")
plt.tight_layout()
plt.savefig("04.Reports/figures/top_literacy.png")
plt.show()


# 3. Literacy vs Population with district labels
plt.figure(figsize=(12, 7))

plt.scatter(
    df["Literacy_Rate"],
    df["Population"]
)

for _, row in df.iterrows():
    plt.annotate(
        row["District_Name"],
        (row["Literacy_Rate"], row["Population"]),
        fontsize=7
    )

plt.title("Literacy Rate vs Population – Maharashtra")
plt.xlabel("Literacy Rate (%)")
plt.ylabel("Population")
plt.tight_layout()
plt.savefig("04.Reports/figures/literacy_population.png")
plt.show()

print("Day 6 visualization completed!")
print("Charts saved in 04.Reports/figures/")
