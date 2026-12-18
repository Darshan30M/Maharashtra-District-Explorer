
import pandas as pd
from pathlib import Path

# Locate the Census Excel file
file_path = Path("01.Data/raw/census_2011_original.xlsx")


if file_path.exists():

    print("Excel file found!")

    excel = pd.ExcelFile(file_path)

    print("\nAvailable sheets:")
    print(excel.sheet_names)

    df = pd.read_excel(
        file_path,
        sheet_name=excel.sheet_names[0]
    )

    print("\nDataset shape:")
    print(df.shape)

    print("\nColumn names:")
    print(df.columns.tolist())

    print("\nFirst five rows:")
    print(df.head())

    print("\nDataset information:")
    df.info()

    # Step 10
    print("\nAvailable Levels:")
    print(df["Level"].unique())

    # Step 11
    print("\nAvailable TRU categories:")
    print(df["TRU"].unique())

    # Step 12
    print("\nFirst 20 geographical records:")
    print(df[["Level", "Name", "TRU", "TOT_P"]].head(20))

    # Step 13
    print("\nAvailable State Codes:")
    print(df["State"].unique())

else:
    print("Excel file not found!")
    print("Please check the file location.")
