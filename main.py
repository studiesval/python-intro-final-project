import csv
from datetime import datetime

import requests

API_URL = "https://api.openalex.org/works"


def fetch_data(topic="school shootings", limit=50):
    """Fetch academic publications from OpenAlex."""

    params = {
        "search": topic,
        "per_page": limit
    }

    try:
        response = requests.get(API_URL, params=params, timeout=15)
        response.raise_for_status()
        return response.json().get("results", [])

    except requests.exceptions.RequestException as e:
        print(f"Error: could not fetch data. {e}")
        return []


def process_data(data):
    """Extract and transform relevant publication fields."""
    records = []

    for work in data:
        authors = []

        for authorship in work.get("authorships") or []:
            author = authorship.get("author") or {}
            name = author.get("display_name")

            if name:
                authors.append(name)

        record = {
            "id": work.get("id"),
            "title": work.get("title") or "Unknown title",
            "year": work.get("publication_year"),
            "language": work.get("language") or "Unknown",
            "citations": work.get("cited_by_count"),
            "doi": work.get("doi"),
            "authors": authors
        }

        records.append(record)

    return records

def clean_data(records):
    """Clean and normalize publication data before CSV export."""
    cleaned_records = []
    seen_ids = set()

    for record in records:
        publication_id = (record.get("id") or "").strip()
        title = " ".join((record.get("title") or "").split())

        # Skip invalid and duplicate publications
        if not publication_id or not title or title.lower() == "unknown title":
            continue

        if publication_id in seen_ids:
            continue

        seen_ids.add(publication_id)

        # Normalize publication year
        try:
            year = int(record.get("year"))
            if year < 1000 or year > 9999:
                year = None
        except (TypeError, ValueError):
            year = None

        # Normalize citation count
        try:
            citations = int(record.get("citations"))
            if citations < 0:
                citations = None
        except (TypeError, ValueError):
            citations = None

        # Normalize text fields
        language = (record.get("language") or "").strip().lower()
        doi = (record.get("doi") or "").strip()

        authors = [
            name.strip()
            for name in (record.get("authors") or [])
            if isinstance(name, str) and name.strip()
        ]

        cleaned_record = {
            "id": publication_id,
            "title": title,
            "year": year,
            "language": language or "unknown",
            "citations": citations,
            "doi": doi,
            "authors": "; ".join(authors)
        }

        cleaned_records.append(cleaned_record)

    return cleaned_records

def export_to_csv(records, filename=None):
    """Export cleaned publication data to a CSV file."""

    if not records:
        return None

    if filename is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"publications_{timestamp}.csv"

    fieldnames = [
        "id",
        "title",
        "year",
        "language",
        "citations",
        "doi",
        "authors"
    ]

    with open(filename, "w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(records)

    return filename



def display_results(results):
    """Display publications in a readable format."""

    if not results:
        print("\nNo publications found.")
        return

    print(f"\nPublications found: {len(results)}")

    for index, record in enumerate(results, start=1):
        authors = ", ".join(record["authors"]) or "Unknown"

        print("-" * 60)
        print(f"{index}. {record['title']}")
        print(f"Authors: {authors}")
        print(f"Year: {record['year'] or 'Unknown'}")
        print(f"Language: {record['language']}")
        print(f"Citations: {record['citations']}")
        print(f"DOI: {record['doi'] or 'Not available'}")


def show_menu():
    """Display the available menu options."""

    print("\n" + "=" * 50)
    print("GLOBAL SCHOOL SHOOTINGS RESEARCH EXPLORER")
    print("=" * 50)
    print("1. Search publications by title keyword")
    print("2. Filter publications by year")
    print("3. Filter publications by language")
    print("4. Show 10 most cited publications")
    print("5. Export cleaned publications to CSV")
    print("6. Exit")


def main():
    """Run the interactive research explorer."""

    print("Loading academic publications from OpenAlex...")

    data = fetch_data()

    if not data:
        print("No data available.")
        return

    records = process_data(data)

    print(f"Successfully loaded {len(records)} publications.")

    while True:
        show_menu()

        choice = input("\nSelect an option (1-6): ").strip()

        if choice == "1":
            keyword = input("Enter a keyword: ").strip().lower()

            if not keyword:
                print("Please enter a valid keyword.")
                continue

            results = [
                record for record in records
                if keyword in record["title"].lower()
            ]

            display_results(results)

        elif choice == "2":
            year = input("Enter a publication year: ").strip()

            if not year.isascii() or not year.isdigit() or len(year) != 4:
                print("Please enter a valid four-digit year.")
                continue

            results = [
                record for record in records
                if record["year"] == int(year)
            ]

            display_results(results)

        elif choice == "3":
            language = input(
                "Enter a language code (en, es, fr, pt): "
            ).strip().lower()

            if len(language) != 2 or not language.isalpha():
                print("Please enter a two-letter language code.")
                continue

            results = [
                record for record in records
                if record["language"].lower() == language
            ]

            display_results(results)

        elif choice == "4":
            results = sorted(
                records,
                key=lambda record: record["citations"] or 0,
                reverse=True
            )

            display_results(results[:10])

        
        
        elif choice == "5":
            cleaned_records = clean_data(records)

            if not cleaned_records:
                print("No valid publications available for export.")
                continue

            try:
                filename = export_to_csv(cleaned_records)
                print(f"\nSuccessfully exported {len(cleaned_records)} publications.")
                print(f"File saved as: {filename}")

            except OSError as e:
                print(f"Error exporting CSV: {e}")

        
        
        elif choice == "6":
            print("Thank you for using the Research Explorer.")
            break

        else:
            print("Invalid option. Please select a number from 1 to 6.")


if __name__ == "__main__":
    main()