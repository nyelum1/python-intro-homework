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


def main():
    api_key = os.environ.get("RESTCOUNTRIES_API_KEY")
    if not api_key:
        print("No API key found. Set RESTCOUNTRIES_API_KEY and try again.")
        return

    records = fetch_data(api_key)
    if not records:
        print("Could not load country data. Check your connection and API key.")
        return

    print(f"Fetched {len(records)} countries.")
    print(records[0])


if __name__ == "__main__":
    main()