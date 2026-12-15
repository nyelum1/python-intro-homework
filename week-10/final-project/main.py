import os
import requests

API_URL = "https://api.restcountries.com/countries/v5?response_fields=names.common,capitals,region,population,area"


def fetch_data(api_key, limit=100):
    """Fetch every country from the API, one page at a time."""
    headers = {"Authorization": f"Bearer {api_key}"}
    records = []
    offset = 0
    more = True

    while more:
        params = {"limit": limit, "offset": offset}
        try:
            response = requests.get(API_URL, headers=headers, params=params, timeout=10)
            response.raise_for_status()
        except requests.exceptions.RequestException:
            return []

        data = response.json()["data"]
        records.extend(data["objects"])
        more = data["meta"]["more"]
        offset += limit

    return records


def get_capital(record):
    """Return the first capital's name, or N/A if there isn't one."""
    capitals = record.get("capitals")
    if capitals:
        return capitals[0].get("name", "N/A")
    return "N/A"


def process_data(records):
    """Turn raw API records into simple country dictionaries."""
    countries = []
    for record in records:
        countries.append({
            "name": record.get("names", {}).get("common", "Unknown"),
            "capital": get_capital(record),
            "region": record.get("region") or "N/A",
            "population": record.get("population") or 0,
            "area": record.get("area") or 0,
        })
    return countries


def main():
    api_key = os.environ.get("RESTCOUNTRIES_API_KEY")
    if not api_key:
        print("No API key found. Set RESTCOUNTRIES_API_KEY and try again.")
        return

    records = fetch_data(api_key)
    if not records:
        print("Could not load country data. Check your connection and API key.")
        return

    countries = process_data(records)
    print(f"Loaded {len(countries)} countries.")
    for country in countries[:3]:
        print(country)


if __name__ == "__main__":
    main()