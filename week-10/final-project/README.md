# Country Explorer CLI

A command-line tool that fetches country data from the REST Countries API and lets you search, filter, and compare countries. It can also clean the full dataset and export it to a CSV file.

## API

This project uses the [REST Countries API](https://restcountries.com) (v5). It requires a free API key.

## Installation

1. Clone this repository and open the `week-10/final-project` folder.
2. Create and activate a virtual environment:
   - Windows: `python -m venv .venv` then `.venv\Scripts\Activate.ps1`
   - macOS/Linux: `python3 -m venv .venv` then `source .venv/bin/activate`
3. Install the requirements: `pip install -r requirements.txt`
4. Get a free API key at restcountries.com and set it as an environment variable:
   - Windows PowerShell: `$env:RESTCOUNTRIES_API_KEY="your_key_here"`
   - macOS/Linux: `export RESTCOUNTRIES_API_KEY="your_key_here"`

## How to Run

```
python main.py
```

The program loads all countries once, then shows a menu with five options.

## Features

- **Search by name:** Type part of a country's name (for example, `land`) to see all matching countries. The search ignores capitalization.
- **Filter by region:** Enter a region (Africa, Americas, Asia, Europe, or Oceania) to see its countries, sorted from largest to smallest population.
- **Compare two countries:** Enter two country names to see their capital, region, population, and area side by side.
- **Export cleaned data to CSV:** Cleans the full country dataset and saves it to `output/countries_clean_YYYY-MM-DD.csv`, then shows how many records were skipped and why.

Countries with missing data, such as no capital, show "N/A" instead of crashing. Invalid menu choices and unknown names display a helpful message.

## Extension Track

Option B: Data Cleaning. The cleaning and export code is in `data_cleaning.py`.

## Data Cleaning Decisions

**Fields included:** `name`, `capital`, `region`, `population`, and `area_km2`. I kept these five because they are the fields the CLI uses and the most useful for comparing countries.

| Field | Problem | What I did | Why |
| --- | --- | --- | --- |
| name | Missing or extra spaces | Stripped spaces. Skipped rows with no name. Skipped duplicate names. | A country without a name can't be identified, and duplicates would double-count. |
| population | Missing, not a number, or negative | Converted to a whole number (`int`). Skipped invalid rows. Kept `0`. | Population is the main number in this dataset, so a row without it isn't useful. Some territories really have 0 people. |
| area_km2 | Stored inside a dictionary, sometimes missing | Pulled out the number and rounded to 1 decimal. Left blank if missing. | A blank shows the value is unknown. Using `0` would wrongly suggest the area is zero. |
| region | Sometimes missing | Stripped spaces. Replaced missing values with `Unknown`. | Keeps the row usable while making the gap clear. |
| capital | Some countries have none | Used the first capital listed. Replaced missing values with `N/A`. | Some territories have no capital, and that's still valid data. |

**Type coercion:** `population` is converted to an integer, and `area_km2` to a number rounded to one decimal place. Booleans are rejected, so `True` can't be read as `1`.

**Results from my run:** All 254 records were exported, and 0 were skipped. The current API data had no missing names, invalid populations, or duplicates. The checks still run every time, so if the API data changes, bad rows are skipped and counted instead of breaking the export.

**Output:** The rows are sorted by name and saved with `csv.DictWriter`. The filename includes the export date (using `datetime`), and the `output` folder is created automatically if needed (using `os`).

## Video Demo

(https://share.vidyard.com/watch/VWshPrFbFBz8etjhrKaQnk)  