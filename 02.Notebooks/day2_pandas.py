
import pandas as pd

# Step 1: Create district data
data = {
    "District": [
        "Dhule",
        "Nandurbar",
        "Nashik",
        "Pune",
        "Nagpur"
    ],

    "Population": [
        2048781,
        1648295,
        6107187,
        9429408,
        4653570
    ],

    "Area": [
        7195,
        5035,
        15530,
        15643,
        9892
    ]
}

# Step 2: Create DataFrame
df = pd.DataFrame(data)

# Step 3: Display complete data
print("MAHARASHTRA DISTRICT DATA")
print(df)

# Step 4: Display first 3 rows
print("\nFirst 3 Districts:")
print(df.head(3))

# Step 5: Display information
print("\nDataset Information:")
print(df.info())

# Step 6: Basic statistics
print("\nStatistical Summary:")
print(df.describe())

# Step 7: Sort by population
print("\nDistricts Sorted by Population:")
print(df.sort_values(by="Population", ascending=False))

# Step 8: Highest population district
highest = df.loc[df["Population"].idxmax()]
print("\nHighest Population District:")
print(highest)

# Step 9: Lowest population district
lowest = df.loc[df["Population"].idxmin()]
print("\nLowest Population District:")
print(lowest)

print("\nDistrict Names:")

print(df["District"])

print("\nDistricts with population above 5 million:")

result = df[df["Population"] > 5000000]

print(result)

df["Population_Density"] = (
    df["Population"] / df["Area"]
)

print("\nPopulation Density:")
print(df)

sorted_data = df.sort_values(
    by="Population",
    ascending=False
)

print("\nHighest to Lowest Population:")
print(sorted_data)

print(df.sort_values(
    by="Population",
    ascending=True
))


average = df["Population"].mean()

print("Average Population:", average)




# DAY 2 - DISTRICT INTELLIGENCE REPORT

print("\n========== DISTRICT REPORT ==========")

# Number of districts
print("Total Districts:", len(df))

# Total population
print("Total Population:", df["Population"].sum())

# Average population
print("Average Population:", df["Population"].mean())

# Highest population district
highest = df.loc[df["Population"].idxmax()]

print("\nHighest Population District:")
print(highest["District"])

# Lowest population district
lowest = df.loc[df["Population"].idxmin()]

print("\nLowest Population District:")
print(lowest["District"])

# Population above 5 million
print("\nDistricts Above 5 Million:")

print(
    df[df["Population"] > 5000000]["District"]
)

print("\n========== REPORT COMPLETED ==========")
