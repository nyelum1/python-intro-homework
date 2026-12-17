# Country Explorer CLI

import os
import requests

BASE_URL = "https://api.restcountries.com/countries/v5?response_fields=names.common,capitals,region,population&limit=100"


def fetch_all_countries(api_key):
    headers = {"Authorization": f"Bearer {api_key}"}
    raw_countries = []
    offset = 0
    more = True

    while more:
        url = f"{BASE_URL}&offset={offset}"
        try:
            response = requests.get(url, headers=headers, timeout=10)
        except requests.exceptions.RequestException:
            print("Error: Could not reach the server. Check your connection and try again.")
            return None

        if response.status_code != 200:
            print(f"Error: The API returned status code {response.status_code}.")
            if response.status_code == 401:
                print("Check that your API key is set correctly.")
            return None

        data = response.json()["data"]
        raw_countries.extend(data["objects"])
        more = data["meta"]["more"]
        offset += 100

    # Turn each raw item into a simple dictionary
    countries = []
    for item in raw_countries:
        countries.append({
            "name": item.get("names", {}).get("common", "Unknown"),
            "capital": get_capital(item),
            "region": item.get("region", "N/A"),
            "population": item.get("population", 0),
        })
    return countries


def get_capital(item):
    capitals = item.get("capitals")
    if capitals:
        return capitals[0].get("name", "N/A")
    return "N/A"


def print_country(country):
    print(
        f"{country['name']} — Capital: {country['capital']} | "
        f"Region: {country['region']} | Population: {country['population']:,}"
    )


def get_population(country):
    return country["population"]


def search_by_name(countries):
    term = input("Search: ").strip().lower()
    matches = []
    for country in countries:
        if term in country["name"].lower():
            matches.append(country)

    if matches:
        for country in matches:
            print_country(country)
    else:
        print("No countries matched your search.")


def filter_by_region(countries):
    region = input("Region: ").strip().lower()
    matches = []
    for country in countries:
        if country["region"].lower() == region:
            matches.append(country)

    if matches:
        matches = sorted(matches, key=get_population, reverse=True)
        for country in matches:
            print_country(country)
    else:
        print("No countries found in that region. Try Africa, Americas, Asia, Europe, or Oceania.")


def show_menu():
    print()
    print("=== Country Explorer ===")
    print("1. Search by name")
    print("2. Filter by region")
    print("3. Quit")
    return input("Choose an option (1-3): ").strip()


def main():
    api_key = os.environ.get("RESTCOUNTRIES_API_KEY")
    if not api_key:
        print("No API key found. Set RESTCOUNTRIES_API_KEY and try again.")
        return

    print("Loading countries...")
    countries = fetch_all_countries(api_key)
    if countries is None:
        return
    print(f"Loaded {len(countries)} countries.")

    while True:
        choice = show_menu()
        if choice == "1":
            search_by_name(countries)
        elif choice == "2":
            filter_by_region(countries)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


main()