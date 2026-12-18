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
    print("5. Exit")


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

        choice = input("\nSelect an option (1-5): ").strip()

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
            print("Thank you for using the Research Explorer.")
            break

        else:
            print("Invalid option. Please select a number from 1 to 5.")


if __name__ == "__main__":
    main()