# STEP 2: join the monthly files into two tables: apartments for sale and apartments for rent.

from glob import glob

import pandas as pd

# In the files the names of the cities have no capital letters and no Polish letters
CITIES = {
    "bialystok": "Białystok",
    "bydgoszcz": "Bydgoszcz",
    "czestochowa": "Częstochowa",
    "gdansk": "Gdańsk",
    "gdynia": "Gdynia",
    "katowice": "Katowice",
    "krakow": "Kraków",
    "lodz": "Łódź",
    "lublin": "Lublin",
    "poznan": "Poznań",
    "radom": "Radom",
    "rzeszow": "Rzeszów",
    "szczecin": "Szczecin",
    "warszawa": "Warszawa",
    "wroclaw": "Wrocław",
}

# The files have 28 columns, I keep only the ones that I use
COLUMNS = [
    "id", "month", "city", "price", "squareMeters", "price_per_m2", "rooms", "buildYear", "type", "buildingMaterial",
    "condition", "hasElevator", "hasSecurity", "hasBalcony", "centreDistance", "latitude", "longitude",
]


def join_months(files):
    """Reads all monthly files and puts them into one table."""
    tables = []
    for file in sorted(glob(files)):
        table = pd.read_csv(file)
        # The month is only in the name of the file: apartments_pl_2024_06.csv -> 2024-06
        table["month"] = file[-11:-4].replace("_", "-")
        tables.append(table)
    offers = pd.concat(tables)

    offers["city"] = offers["city"].map(CITIES)
    offers["price_per_m2"] = (offers["price"] / offers["squareMeters"]).round(2)

    # Checks: if something is wrong, the script stops here and does not save the table
    assert offers["city"].notna().all(), "There is a new city, add it to the list CITIES"
    assert offers["price_per_m2"].notna().all(), "A price or a size is missing"
    assert not offers.duplicated(["id", "month"]).any(), "An apartment is repeated in the same month"
    return offers[COLUMNS]


sale = join_months("data/raw/apartments_pl_*.csv")
rent = join_months("data/raw/apartments_rent_pl_*.csv")

assert sale["month"].nunique() == 11, "A monthly file with apartments for sale is missing"
assert rent["month"].nunique() == 8, "A monthly file with apartments for rent is missing"

sale.to_csv("data/clean/sale.csv", index=False)
rent.to_csv("data/clean/rent.csv", index=False)
print("For sale:", len(sale), "rows,", sale["id"].nunique(), "different apartments")
print("For rent:", len(rent), "rows,", rent["id"].nunique(), "different apartments")
