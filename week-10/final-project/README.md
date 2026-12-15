# Country Explorer CLI

A command-line tool that fetches country data from the REST Countries API and lets you search, filter, and compare countries.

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

python main.py

## Features

- **Search by name:** Type part of a country's name (for example, `land`) to see all matching countries. The search ignores capitalization.
- **Filter by region:** Enter a region (Africa, Americas, Asia, Europe, or Oceania) to see its countries, sorted from largest to smallest population.
- **Compare two countries:** Enter two country names to see their capital, region, population, and area side by side.

Countries with missing data, such as no capital, show "N/A" instead of crashing. Invalid menu choices and unknown names display a helpful message.