
import pandas as pd
import os

# ==========================================
# DAY 3: MAHARASHTRA DISTRICT DATA FILTERING
# ==========================================

# Step 1: Load original Census 2011 dataset

input_file = "01.Data/raw/census_2011_original.xlsx"

df = pd.read_excel(input_file, sheet_name="Data")

print("Original dataset:", df.shape)


# Step 2: Find Maharashtra state record

maharashtra = df[
    (df["Level"] == "STATE") &
    (df["Name"].str.upper() == "MAHARASHTRA")
]

print("\nMaharashtra state record:")
print(maharashtra[["State", "Name", "TRU"]])


# Step 3: Get Maharashtra state code

state_code = int(maharashtra.iloc[0]["State"])

print("\nMaharashtra State Code:", state_code)


# Step 4: Filter Maharashtra district records

district_data = df[
    (df["State"] == state_code) &
    (df["Level"] == "DISTRICT") &
    (df["TRU"] == "Total")
].copy()

print("\nMaharashtra District Dataset:")


# Step 5: Select required columns

selected_columns = [
    "District",
    "Name",
    "TOT_P",
    "TOT_M",
    "TOT_F",
    "P_06",
    "P_LIT",
    "P_ILL",
    "TOT_WORK_P"
]

district_data = district_data[selected_columns].copy()


# Step 6: Rename columns

district_data.rename(columns={
    "Name": "District_Name",
    "TOT_P": "Population",
    "TOT_M": "Male_Population",
    "TOT_F": "Female_Population",
    "P_06": "Population_Age_0_6",
    "P_LIT": "Literate_Population",
    "P_ILL": "Illiterate_Population",
    "TOT_WORK_P": "Total_Workers"
}, inplace=True)


# Step 7: Calculate Literacy Rate

district_data["Literacy_Rate"] = (
    district_data["Literate_Population"] /
    (district_data["Population"] -
     district_data["Population_Age_0_6"])
) * 100


# Step 8: Calculate Sex Ratio

district_data["Sex_Ratio"] = (
    district_data["Female_Population"] /
    district_data["Male_Population"]
) * 1000


# Step 9: Display final dataset

print(district_data.head())

print("\nTotal District Records:",
      len(district_data))

print("\nDistrict Names:")
print(district_data["District_Name"].tolist())


# Step 10: Save cleaned dataset

output_file = "01.Data/processed/maharashtra_districts_2011.csv"

os.makedirs("01.Data/processed", exist_ok=True)

district_data.to_csv(output_file, index=False)

print("\nCleaned dataset saved successfully!")
print(output_file)
