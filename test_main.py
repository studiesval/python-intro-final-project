from main import process_data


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