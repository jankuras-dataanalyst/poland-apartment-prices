# STEP 1: download the data from Kaggle and unpack the CSV files into data/raw.
# There are 19 files: one file per month with apartments for sale and one with apartments for rent.

import os
import zipfile

import requests

URL = "https://www.kaggle.com/api/v1/datasets/download/krzysztofjamroz/apartment-prices-in-poland"

# The data is too big for GitHub, so the folders are made here
os.makedirs("data/raw", exist_ok=True)
os.makedirs("data/clean", exist_ok=True)

# Download the zip file (about 17 MB)
response = requests.get(URL, timeout=300)
response.raise_for_status()  # stop if the download did not work

with open("data/apartments.zip", "wb") as file:
    file.write(response.content)

# Unpack it
with zipfile.ZipFile("data/apartments.zip") as zip_file:
    zip_file.extractall("data/raw")
    print("Files in data/raw:", zip_file.namelist())
