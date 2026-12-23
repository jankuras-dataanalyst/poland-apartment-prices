# Apartment Prices in Poland

An analysis of apartment offers from the 15 largest Polish cities, collected every month from August 2023 to June 2024:
**195,568 monthly records of flats for sale** (92,967 different flats) and **70,847 of flats for rent** (37,941 different flats).

**Tools:** Python (pandas, matplotlib), Jupyter Notebook

![Price growth](notebooks/figures/02_price_growth.png)

## Questions and answers

| Question | Answer |
|---|---|
| Where is a square metre most and least expensive? | **Warsaw ≈16,800 zł/m²**, **Radom ≈6,300 zł/m²**, which is 2.7 times less |
| How fast did prices grow? | Between Aug 2023 and Jun 2024 the median price per m² rose in **every city**, from **+9% (Radom)** to **+26% (Kraków)**. Warsaw rose **+22%** |
| What makes an apartment more expensive? | A **central location** (+10% within 2 km of the centre, −17% beyond 10 km), a **new building** (+13% for 2010 or later), a **small flat** (+14% per m² for 1 room) and a modern apartment building (+18%) |
| Is it better to buy and rent out? | The cheapest cities give the best gross yield (**7.0–7.4%** in Radom, Częstochowa, Katowice and Bydgoszcz). **Kraków gives the lowest yield, 5.1%**, which is about 20 years of rent to pay back the price |
| Do sellers lower prices? | Of 45,347 offers listed for more than one month, **23% were cut** (median cut −3.9%), 72% kept the same price and only 6% were raised |

## Data

[Apartment Prices in Poland](https://www.kaggle.com/datasets/krzysztofjamroz/apartment-prices-in-poland) by Krzysztof Jamroz on Kaggle,
under the Apache 2.0 licence. The data is one CSV file per month with the offers collected from Polish property websites. Each offer has
its price, size, rooms, floor, year built, building type, distances to the centre, school, shop and other points, and yes/no columns such as balcony or elevator.

These are **asking prices**, not the prices at which the apartments were finally sold.

## How it works

1. **`prepare_data.py`** downloads the zip from Kaggle, joins the 19 monthly files into one sale table and one rent table and cleans them:
   - adds the month taken from the file name;
   - writes city names with Polish letters;
   - turns yes/no columns into True/False;
   - adds the price per m²;
   - removes duplicate rows.
2. **`notebooks/apartment_analysis.ipynb`** answers the questions above step by step. Each step has a short explanation and a chart.

### Data cleaning decisions

- **Many offers appear in several months**: 49% of apartments are listed in more than one month. For the price comparisons I keep
  **only the newest snapshot of each apartment**, so that an offer that stays on the market for a long time is not counted many times.
  For the price-growth chart I use every month separately, because that shows the market as it was in that month.
- **Medians, not averages**: a few luxury apartments would pull the average up a lot, and the median is not affected by them.
- **What drives the price is compared within each city**: every offer's price per m² is divided by the median of its own city, so
  that "near the centre" is not simply "in Warsaw".
- **Gross rental yield** = median rent per m² × 12 ÷ median price per m². It ignores costs and taxes, so it is a simple comparison
  between cities, not an investment calculation.

## Charts

| | |
|---|---|
| ![](notebooks/figures/01_price_per_m2_by_city.png) | ![](notebooks/figures/03_what_drives_price.png) |
| ![](notebooks/figures/04_rental_yield.png) | ![](notebooks/figures/06_warsaw_map.png) |

## Run it yourself

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows  (Linux/macOS: source .venv/bin/activate)
pip install -r requirements.txt
python prepare_data.py          # downloads about 17 MB and writes data/clean/
jupyter notebook notebooks/apartment_analysis.ipynb
```

## Files

```
prepare_data.py                      download + clean
notebooks/apartment_analysis.ipynb   the analysis
notebooks/figures/                   charts used in this README
data/summary/city_summary.csv        one row per city: prices, rents, yield
data/summary/price_growth.csv        price growth per city
```

## License

Code (Python and the notebook): [MIT License](LICENSE), © 2026 Jan Kuraś. The MIT License does not cover the data.

Data in `data/` is derived from [Apartment Prices in Poland](https://www.kaggle.com/datasets/krzysztofjamroz/apartment-prices-in-poland) by Krzysztof Jamroz, licensed under the [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0). The files are a modified version of the original data: joined, cleaned and summarised per city.

This is portfolio work, not financial or investment advice. It is not connected with or endorsed by the author of the dataset or Kaggle.
