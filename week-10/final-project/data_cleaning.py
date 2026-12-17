"""Functions for cleaning country data and exporting it to CSV."""

import csv
import os
from datetime import date

FIELDNAMES = ["name", "capital", "region", "population", "area_km2"]


def get_capital(record):
    """Return the first capital's name, or N/A if there isn't one."""
    capitals = record.get("capitals")
    if capitals:
        name = capitals[0].get("name") or "N/A"
        return name.strip()
    return "N/A"


def get_area(record):
    """Return the area as a number, or None if it's missing or invalid."""
    area = record.get("area")
    if isinstance(area, dict):
        for value in area.values():
            if isinstance(value, (int, float)):
                area = value
                break
    number = to_number(area)
    if number is None or number < 0:
        return None
    return number


def to_number(value):
    """Convert a value to a float, or return None if it isn't a number."""
    if isinstance(value, bool):
        return None
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def get_name(row):
    return row["name"]


def clean_records(records):
    """Clean raw API records.

    Returns a list of clean rows (sorted by name) and a dictionary
    counting how many records were skipped for each reason.
    """
    cleaned = []
    seen_names = set()
    skipped = {"missing name": 0, "invalid population": 0, "duplicate": 0}

    for record in records:
        # Name: required. Strip spaces; skip if missing.
        name = (record.get("names") or {}).get("common") or ""
        name = name.strip()
        if not name:
            skipped["missing name"] += 1
            continue

        # Skip duplicates (same name, ignoring capitalization).
        if name.lower() in seen_names:
            skipped["duplicate"] += 1
            continue

        # Population: required. Must be a number, 0 or more.
        population = to_number(record.get("population"))
        if population is None or population < 0:
            skipped["invalid population"] += 1
            continue

        # Area: optional. Left blank in the CSV if missing.
        area = get_area(record)

        # Region: optional. "Unknown" if missing.
        region = (record.get("region") or "").strip() or "Unknown"

        cleaned.append({
            "name": name,
            "capital": get_capital(record),
            "region": region,
            "population": int(population),
            "area_km2": round(area, 1) if area is not None else "",
        })
        seen_names.add(name.lower())

    return sorted(cleaned, key=get_name), skipped


def export_to_csv(rows, folder="output"):
    """Write rows to a dated CSV file and return the file's path."""
    os.makedirs(folder, exist_ok=True)
    filename = f"countries_clean_{date.today().isoformat()}.csv"
    path = os.path.join(folder, filename)

    with open(path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(rows)

    return path