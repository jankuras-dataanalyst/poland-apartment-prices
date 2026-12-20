"""
Apartment prices in Poland - data preparation.

Source: "Apartment Prices in Poland" by Krzysztof Jamroz on Kaggle (Apache 2.0 licence).
Every month the author saved all apartment offers from the 15 largest Polish cities:
one CSV file per month for offers for sale and one for offers for rent.

This script:
  1. downloads the dataset (zip with monthly CSV files),
  2. joins all months into one table for sale offers and one for rent offers,
  3. cleans the columns (city names, yes/no columns, month as a date),
  4. adds price per square metre,
  5. saves two clean CSV files in data/clean/.

Run it with:   python prepare_data.py
"""

import io
import zipfile
from pathlib import Path

import pandas as pd
import requests

DATASET_URL = "https://www.kaggle.com/api/v1/datasets/download/krzysztofjamroz/apartment-prices-in-poland"

FOLDER = Path(__file__).parent
RAW_FOLDER = FOLDER / "data" / "raw"
CLEAN_FOLDER = FOLDER / "data" / "clean"

# City names in the files are written without Polish letters
CITY_NAMES = {
    "warszawa": "Warszawa",
    "krakow": "Kraków",
    "wroclaw": "Wrocław",
    "gdansk": "Gdańsk",
    "lodz": "Łódź",
    "poznan": "Poznań",
    "gdynia": "Gdynia",
    "szczecin": "Szczecin",
    "bydgoszcz": "Bydgoszcz",
    "lublin": "Lublin",
    "katowice": "Katowice",
    "bialystok": "Białystok",
    "czestochowa": "Częstochowa",
    "radom": "Radom",
    "rzeszow": "Rzeszów",
}

YES_NO_COLUMNS = ["hasParkingSpace", "hasBalcony", "hasElevator", "hasSecurity", "hasStorageRoom"]


def download_dataset():
    """Download the zip from Kaggle and unpack the CSV files into data/raw/."""
    if RAW_FOLDER.exists() and any(RAW_FOLDER.glob("*.csv")):
        print("Raw files already downloaded.")
        return

    print("Downloading the dataset from Kaggle...")
    response = requests.get(DATASET_URL, timeout=300)
    response.raise_for_status()

    RAW_FOLDER.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(io.BytesIO(response.content)) as archive:
        archive.extractall(RAW_FOLDER)
    print("  unpacked", len(list(RAW_FOLDER.glob("*.csv"))), "files")


def read_monthly_files(file_start):
    """
    Read all monthly files that start with file_start, for example 'apartments_pl_'.
    The month is only in the file name (apartments_pl_2024_06.csv), so we add it as a column.
    """
    tables = []
    for path in sorted(RAW_FOLDER.glob(file_start + "*.csv")):
        month_text = path.stem.replace(file_start, "")      # "2024_06"
        year = int(month_text[:4])
        month = int(month_text[5:7])

        table = pd.read_csv(path)
        table["month"] = pd.Timestamp(year=year, month=month, day=1)
        tables.append(table)
        print("  read", path.name, "-", len(table), "offers")

    return pd.concat(tables, ignore_index=True)


def clean(offers):
    """Make the table easier to read and to analyse."""
    offers = offers.copy()

    offers["city"] = offers["city"].map(CITY_NAMES)

    # "yes" / "no" -> True / False
    for column in YES_NO_COLUMNS:
        offers[column] = offers[column] == "yes"

    # numbers that are always whole numbers
    offers["rooms"] = offers["rooms"].astype("Int64")
    offers["floor"] = offers["floor"].astype("Int64")
    offers["floorCount"] = offers["floorCount"].astype("Int64")
    offers["buildYear"] = offers["buildYear"].astype("Int64")

    offers["price_per_m2"] = (offers["price"] / offers["squareMeters"]).round(0)

    # the same offer must not appear twice in one month
    duplicates = offers.duplicated(["id", "month"]).sum()
    if duplicates > 0:
        print("  removed", duplicates, "duplicated offers")
        offers = offers.drop_duplicates(["id", "month"])

    return offers


def main():
    download_dataset()

    print("Offers for sale:")
    sale = clean(read_monthly_files("apartments_pl_"))
    print("Offers for rent:")
    rent = clean(read_monthly_files("apartments_rent_pl_"))

    CLEAN_FOLDER.mkdir(parents=True, exist_ok=True)
    sale.to_csv(CLEAN_FOLDER / "sale_offers.csv", index=False, date_format="%Y-%m-%d")
    rent.to_csv(CLEAN_FOLDER / "rent_offers.csv", index=False, date_format="%Y-%m-%d")

    print()
    print("Saved", len(sale), "sale offers (", sale["id"].nunique(), "different apartments )")
    print("Saved", len(rent), "rent offers (", rent["id"].nunique(), "different apartments )")


if __name__ == "__main__":
    main()
