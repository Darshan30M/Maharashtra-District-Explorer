
import pandas as pd

# Load cleaned dataset
df = pd.read_csv(
    "01.Data/processed/maharashtra_districts_2011.csv"
)

print("Total districts:", len(df))

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate district names:")
print(df["District_Name"].duplicated().sum())

print("\nHighest population districts:")
print(
    df.nlargest(5, "Population")[
        ["District_Name", "Population"]
    ]
)

print("\nLowest population districts:")
print(
    df.nsmallest(5, "Population")[
        ["District_Name", "Population"]
    ]
)
