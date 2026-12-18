import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(
    "01.Data/processed/maharashtra_districts_2011.csv"
)

print(df.head())


# STEP 1: Population analysis

print("\n===== POPULATION ANALYSIS =====")

print("Total population of all districts:")
print(df["Population"].sum())

print("\nAverage district population:")
print(round(df["Population"].mean()))

print("\nHighest population:")
print(df["Population"].max())

print("\nLowest population:")
print(df["Population"].min())

# Top 10 populated districts
top_10 = df.nlargest(10, "Population")

print("\nTop 10 populated districts:")
print(top_10[["District_Name", "Population"]])

# Bottom 10 populated districts
bottom_10 = df.nsmallest(10, "Population")

print("\nBottom 10 populated districts:")
print(bottom_10[["District_Name", "Population"]])


# STEP 2: Top 10 population graph

plt.figure(figsize=(12, 6))

plt.bar(
    top_10["District_Name"],
    top_10["Population"]
)

plt.title("Top 10 Most Populated Districts of Maharashtra")
plt.xlabel("Districts")
plt.ylabel("Population")

plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("top_10_population.png", dpi=300)

plt.show()


# STEP 3: Literacy analysis

print("\n===== LITERACY ANALYSIS =====")

print("Average literacy rate:")
print(round(df["Literacy_Rate"].mean(), 2))

highest_literacy = df.nlargest(5, "Literacy_Rate")

print("\nTop 5 literacy districts:")
print(
    highest_literacy[
        ["District_Name", "Literacy_Rate"]
    ]
)

# Literacy graph
plt.figure(figsize=(12, 6))

plt.bar(
    highest_literacy["District_Name"],
    highest_literacy["Literacy_Rate"]
)

plt.title("Top 5 Districts by Literacy Rate")
plt.xlabel("Districts")
plt.ylabel("Literacy Rate (%)")

plt.tight_layout()
plt.savefig("top_5_literacy.png", dpi=300)
plt.show()


# STEP 4: Male and female population comparison

top_5 = df.nlargest(5, "Population")

plt.figure(figsize=(12, 6))

plt.bar(
    top_5["District_Name"],
    top_5["Male_Population"],
    label="Male"
)

plt.bar(
    top_5["District_Name"],
    top_5["Female_Population"],
    bottom=top_5["Male_Population"],
    label="Female"
)

plt.title("Male and Female Population – Top 5 Districts")
plt.xlabel("Districts")
plt.ylabel("Population")

plt.legend()
plt.tight_layout()

plt.savefig("gender_population.png", dpi=300)
plt.show()


# STEP 5: Sex ratio analysis

print("\n===== SEX RATIO ANALYSIS =====")

print("Average sex ratio:")
print(round(df["Sex_Ratio"].mean(), 2))

print("\nTop 5 districts by sex ratio:")

print(
    df.nlargest(5, "Sex_Ratio")[
        ["District_Name", "Sex_Ratio"]
    ]
)

print("\nBottom 5 districts by sex ratio:")

print(
    df.nsmallest(5, "Sex_Ratio")[
        ["District_Name", "Sex_Ratio"]
    ]
)

