# Apartment prices in 15 Polish cities

Where is an apartment the cheapest, how fast did the prices grow, what makes an apartment expensive and is it worth buying one for rent?
This project answers these questions with 11 months of advertisements from the 15 biggest Polish cities (August 2023 – June 2024).

**[Project page](https://jankuras-dataanalyst.github.io/portfolio/projects/apartment-prices.html)** ·
**[Notebook with the analysis](3_analysis.ipynb)**

**Tools:** Python (pandas, matplotlib, seaborn), Jupyter Notebook

## What the data shows

92,967 apartments for sale and 37,941 for rent. The cities are compared in the newest month, June 2024.

- **Warsaw is 2.7 times as expensive as Radom:** 17,900 PLN for a square metre, compared with 6,700 PLN.
- **Prices went up in every city in only ten months,** from 9% in Radom to 26% in Kraków. In the six biggest cities most of this growth came before the end of 2023.
- **What makes a square metre more expensive:** a modern apartment building (+19%), one room (+15%), a building from 2010 or later (+13%) and the centre of the city (+10%). A balcony makes no difference.
- **Renting out pays back the fastest in Szczecin, Radom and Bydgoszcz:** one year of rent is 7.0% of the price there, in Kraków only 4.8%.
- **Some sellers lower the price:** 23% of the apartments that were for sale for at least two months got cheaper, typically by 3.9%.

![Prices in the six biggest cities](images/price_growth.png)

![What makes a square metre more expensive or cheaper](images/what_drives_price.png)

## How it works

| Step | File | What it does |
|---|---|---|
| 1 | [1_download_data.py](1_download_data.py) | downloads the data from Kaggle and unpacks 19 CSV files (one per month) into `data/raw` |
| 2 | [2_prepare_data.py](2_prepare_data.py) | joins the monthly files, corrects the names of the cities, calculates the price of a square metre, checks the result and saves two tables in `data/clean` |
| 3 | [3_analysis.ipynb](3_analysis.ipynb) | answers six questions with simple tables and charts |

The data is not in this repository, because it takes about 100 MB. Steps 1 and 2 make it again in less than a minute.

## Tables in data/clean

| File | One row is | Columns |
|---|---|---|
| `sale.csv` | one apartment for sale in one month | price, size, price of a square metre, rooms, year built, type of the building, distance from the centre, elevator, balcony and others |
| `rent.csv` | one apartment for rent in one month | the same, but the price is the monthly rent |

## What I had to watch out for

- **One apartment is in many files.** 49% of the apartments were for sale in more than one month. To compare cities I use only the newest month, so every apartment counts once and the lower prices from 2023 do not mix with the new ones.
- **Median, not average.** A few luxury apartments would make the average too high.
- **"Far from the centre" could simply mean "in Warsaw".** 92% of the apartments more than 10 km from the centre are in Warsaw, the most expensive city. Compared with all cities together they look 8% more expensive, but in their own city they are 13% cheaper than a typical one. That is why I compare every price with the same city.
- **Some offers look like copies.** 14% of the offers in June 2024 repeat an earlier one: the same city, size, price and number of rooms. Without them the typical price in a city changes by about 1% at most, so I keep all the offers.
- **Some information is missing.** The standard of the apartment is given in only 26% of the offers and the year of the building in 84%. An offer without this information is left out only in the comparison that needs it.
- **Small cities have few offers for rent.** In June 2024 there were 34 in Radom and 53 in Białystok, so the results there are less certain.
- **These are prices from advertisements.** The final price can be lower. The data has only apartments from 25 to 150 m².

## Other charts

![Price of a square metre in 15 cities](images/price_by_city.png)

![One year of rent as % of the price](images/rental_yield.png)

![Map of prices in Warsaw](images/warsaw_map.png)

## Run it on your computer

```
pip install -r requirements.txt
python 1_download_data.py
python 2_prepare_data.py
```

Then open `3_analysis.ipynb` in VS Code or Jupyter.

## Author and licence

Jan Kuraś, Data Analyst. The code is available under the [MIT licence](LICENSE).

The data comes from [Apartment Prices in Poland](https://www.kaggle.com/datasets/krzysztofjamroz/apartment-prices-in-poland) by Krzysztof Jamroz on Kaggle
([Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0)). I joined and cleaned it.
This is a portfolio project, not financial advice, and it is not connected with the author of the data or Kaggle.
