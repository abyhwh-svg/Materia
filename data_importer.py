import pandas as pd
from pathlib import Path

DATA_FOLDER = Path(__file__).parent / "data"

DATA_FOLDER.mkdir(exist_ok=True)

REQUIRED_COLUMNS = [
    "material",
    "country",
    "annual_production",
    "recoverable_reserves",
    "quantity_unit",
    "source",
    "last_updated"
]


def load_dataset(filename):

    path = DATA_FOLDER / filename

    if path.suffix == ".csv":
        return pd.read_csv(path)

    if path.suffix == ".xlsx":
        return pd.read_excel(path)

    raise ValueError("Unsupported file format")


def clean_dataset(df):

    df = df.copy()

    df.columns = (
        df.columns.str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    for column in REQUIRED_COLUMNS:
        if column not in df.columns:
            df[column] = None

    df["material"] = df["material"].astype("string").str.strip()
    df["country"] = df["country"].astype("string").str.upper().str.strip()

    for column in [
        "annual_production",
        "recoverable_reserves"
    ]:
        df[column] = pd.to_numeric(
            df[column], errors="coerce"
        )

        df.loc[df[column] < 0, column] = None

    df = df.dropna(
        subset=["material", "country"]
    )

    df = df.drop_duplicates()

    return df


def import_dataset(filename):

    df = load_dataset(filename)

    return clean_dataset(df)


def save_dataset(df):

    path = DATA_FOLDER / "global_resources.csv"

    df.to_csv(path, index=False)

    return path


def dataset_summary(df):

    return {
        "records": len(df),
        "countries": df["country"].nunique(),
        "materials": df["material"].nunique()
    }


if __name__ == "__main__":
    print("Materia data importer ready.")
    print("Data folder:", DATA_FOLDER)

def load_usgs():
    path = DATA_FOLDER / "MCS2026_Commodities_Data.csv"
    try:
        df = pd.read_csv(path, encoding="utf-8-sig", dtype=str)
    except UnicodeDecodeError:
        df = pd.read_csv(path, encoding="cp1252", dtype=str)
    for col in df.columns:
        df[col] = df[col].str.strip()
    df["Numeric value"] = pd.to_numeric(df["Value"].str.replace(",", "", regex=False), errors="coerce")
    return df
