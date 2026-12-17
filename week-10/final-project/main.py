import os
import requests

from data_cleaning import clean_records, export_to_csv, get_area, get_capital

API_URL = "https://api.restcountries.com/countries/v5?response_fields=names.common,capitals,region,population,area"


# ---------- Fetching ----------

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


# ---------- Parsing ----------

def process_data(records):
    """Turn raw API records into simple country dictionaries."""
    countries = []
    for record in records:
        countries.append({
            "name": record.get("names", {}).get("common", "Unknown"),
            "capital": get_capital(record),
            "region": record.get("region") or "N/A",
            "population": record.get("population") or 0,
            "area": get_area(record) or 0,
        })
    return countries


# ---------- Searching and filtering ----------

def search_by_name(countries, term):
    """Return countries whose name contains the search term."""
    matches = []
    for country in countries:
        if term.lower() in country["name"].lower():
            matches.append(country)
    return matches


def get_population(country):
    return country["population"]


def filter_by_region(countries, region):
    """Return countries in a region, largest population first."""
    matches = []
    for country in countries:
        if country["region"].lower() == region.lower():
            matches.append(country)
    return sorted(matches, key=get_population, reverse=True)


def find_country(countries, name):
    """Return the country with this exact name, or None."""
    for country in countries:
        if country["name"].lower() == name.lower():
            return country
    return None


# ---------- Display ----------

def display_results(countries):
    """Print a list of countries in a readable format."""
    if not countries:
        print("No matching countries found.")
        return
    print(f"\nFound {len(countries)} result(s):")
    for country in countries:
        print(
            f"  {country['name']} — Capital: {country['capital']} | "
            f"Region: {country['region']} | "
            f"Population: {country['population']:,.0f} | "
            f"Area: {country['area']:,.0f} km²"
        )


def display_comparison(first, second):
    """Print two countries side by side."""
    print()
    print(f"{'':<12}| {first['name']:<25}| {second['name']}")
    print("-" * 65)
    print(f"{'Capital':<12}| {first['capital']:<25}| {second['capital']}")
    print(f"{'Region':<12}| {first['region']:<25}| {second['region']}")
    print(f"{'Population':<12}| {first['population']:<25,.0f}| {second['population']:,.0f}")
    print(f"{'Area (km²)':<12}| {first['area']:<25,.0f}| {second['area']:,.0f}")

    if first["population"] > second["population"]:
        print(f"\n{first['name']} has the larger population.")
    elif second["population"] > first["population"]:
        print(f"\n{second['name']} has the larger population.")
    else:
        print("\nBoth have the same population.")


def display_export_summary(path, row_count, skipped):
    """Print what was exported and what was skipped."""
    total_skipped = sum(skipped.values())
    print(f"\nExported {row_count} countries to {path}")
    print(f"Skipped {total_skipped} record(s):")
    for reason, count in skipped.items():
        print(f"  {reason}: {count}")


def show_menu():
    print()
    print("=== Country Explorer ===")
    print("1. Search by name")
    print("2. Filter by region")
    print("3. Compare two countries")
    print("4. Export cleaned data to CSV")
    print("5. Quit")
    return input("Choose an option (1-5): ").strip()


# ---------- Main program ----------

def main():
    api_key = os.environ.get("RESTCOUNTRIES_API_KEY")
    if not api_key:
        print("No API key found. Set RESTCOUNTRIES_API_KEY and try again.")
        return

    print("Loading countries...")
    records = fetch_data(api_key)
    if not records:
        print("Could not load country data. Check your connection and API key.")
        return

    countries = process_data(records)
    print(f"Loaded {len(countries)} countries.")

    while True:
        choice = show_menu()

        if choice == "1":
            term = input("Search: ").strip()
            if not term:
                print("Please type at least one letter.")
                continue
            display_results(search_by_name(countries, term))

        elif choice == "2":
            region = input("Region (Africa, Americas, Asia, Europe, Oceania): ").strip()
            display_results(filter_by_region(countries, region))

        elif choice == "3":
            first_name = input("First country: ").strip()
            second_name = input("Second country: ").strip()
            first = find_country(countries, first_name)
            second = find_country(countries, second_name)
            if first is None:
                print(f"Couldn't find '{first_name}'. Try option 1 to check the spelling.")
            elif second is None:
                print(f"Couldn't find '{second_name}'. Try option 1 to check the spelling.")
            else:
                display_comparison(first, second)

        elif choice == "4":
            cleaned, skipped = clean_records(records)
            try:
                path = export_to_csv(cleaned)
            except OSError:
                print("Could not write the CSV file. Check that it isn't open in another program.")
                continue
            display_export_summary(path, len(cleaned), skipped)

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()