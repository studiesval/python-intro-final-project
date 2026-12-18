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
    """Print results in a readable format."""
    pass


def main():
    data = fetch_data()

    if not data:
        print("No data available.")
        return

    records = process_data(data)

    print(f"Successfully processed {len(records)} publications.")
    print("\nFirst processed publication:")
    print(records[0])


if __name__ == "__main__":
    main()