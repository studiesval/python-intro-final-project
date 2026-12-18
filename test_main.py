import csv

from main import process_data, clean_data, export_to_csv



def test_process_data():
    """Test the transformation of a publication."""
    sample_data = [
        {
            "id": "https://openalex.org/W2136582303",
            "title": "Research in School Shootings",
            "publication_year": 2007,
            "language": "en",
            "cited_by_count": 356,
            "doi": "https://doi.org/10.1111/j.1751-9020.2007.00008.x",
            "authorships": [
                {
                    "author": {
                        "display_name": "Glenn W. Muschert"
                    }
                }
            ]
        }
    ]

    result = process_data(sample_data)

    assert len(result) == 1
    assert result[0]["title"] == "Research in School Shootings"
    assert result[0]["year"] == 2007
    assert result[0]["language"] == "en"
    assert result[0]["citations"] == 356
    assert result[0]["authors"] == ["Glenn W. Muschert"]


def test_missing_fields():
    """Test how missing information is handled."""
    sample_data = [{}]

    result = process_data(sample_data)

    assert result[0]["title"] == "Unknown title"
    assert result[0]["language"] == "Unknown"
    assert result[0]["year"] is None
    assert result[0]["authors"] == []


def test_empty_data():
    """Test an empty list of publications."""
    result = process_data([])

    assert result == []

def test_clean_data():
    """Test data normalization."""
    records = [
        {
            "id": "W123",
            "title": "  School   Research  ",
            "year": "2020",
            "language": " EN ",
            "citations": "25",
            "doi": "  https://doi.org/example  ",
            "authors": ["Alice Smith", "Bob Jones"]
        }
    ]

    result = clean_data(records)

    assert result[0]["title"] == "School Research"
    assert result[0]["year"] == 2020
    assert result[0]["language"] == "en"
    assert result[0]["citations"] == 25
    assert result[0]["doi"] == "https://doi.org/example"
    assert result[0]["authors"] == "Alice Smith; Bob Jones"


def test_duplicate_records():
    """Test duplicate removal."""
    records = [
        {"id": "W123", "title": "First publication"},
        {"id": "W123", "title": "Duplicate publication"}
    ]

    result = clean_data(records)

    assert len(result) == 1
    assert result[0]["title"] == "First publication"


def test_invalid_records():
    """Test invalid records and missing values."""
    records = [
        {"id": None, "title": "Missing ID"},
        {"id": "W456", "title": "Unknown title"},
        {
            "id": "W789",
            "title": "Valid publication",
            "year": "invalid",
            "citations": -5,
            "language": None
        }
    ]

    result = clean_data(records)

    assert len(result) == 1
    assert result[0]["year"] is None
    assert result[0]["citations"] is None
    assert result[0]["language"] == "unknown"


def test_export_to_csv(tmp_path):
    """Test CSV creation and exported content."""
    records = [
        {
            "id": "W123",
            "title": "School Research",
            "year": 2020,
            "language": "en",
            "citations": 25,
            "doi": "",
            "authors": "Alice Smith"
        }
    ]

    filename = tmp_path / "test_publications.csv"

    export_to_csv(records, filename)

    assert filename.exists()

    with open(filename, encoding="utf-8-sig", newline="") as file:
        rows = list(csv.DictReader(file))

    assert len(rows) == 1
    assert rows[0]["title"] == "School Research"
    assert rows[0]["citations"] == "25"


def test_empty_export(tmp_path):
    """Test that empty data does not create a CSV file."""
    filename = tmp_path / "empty.csv"

    result = export_to_csv([], filename)

    assert result is None
    assert not filename.exists()