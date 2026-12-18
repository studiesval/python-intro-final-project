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
    pass


def display_results(results):
    """Print results in a readable format."""
    pass


def main():
    data = fetch_data()

    if not data:
        print("No data available.")
        return

    print(f"Successfully loaded {len(data)} publications.")
    print("First publication:", data[0].get("title"))


if __name__ == "__main__":
    main()