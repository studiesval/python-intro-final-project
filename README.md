# Global School Shootings Research Explorer

A Python command-line application that retrieves, explores, cleans,
and exports academic publications related to school shootings
using the OpenAlex API.

## Project Overview

This project combines academic research, data processing, and
Python programming to explore scientific literature on school
shootings from an international perspective.

The application retrieves publication metadata and allows users
to search, filter, and explore academic publications.

It also provides a data cleaning and CSV export feature that
prepares publication records for further analysis using external
tools such as Excel, R, or Python.

## API

This project uses the [OpenAlex API](https://openalex.org/).

API endpoint:

https://api.openalex.org/works

The application retrieves up to 50 publications using the search
term "school shootings".

## Features

- Fetch academic publications from OpenAlex.
- Search publications by title keyword.
- Filter publications by publication year.
- Filter publications by language.
- Display the 10 most cited publications in the retrieved sample.
- Handle connection errors and invalid user input.
- Clean and normalize publication metadata.
- Detect and remove duplicate records.
- Handle missing and invalid values.
- Export cleaned publications to a timestamped CSV file.

## Data Fields

| Field | Description |
|---|---|
| id | Unique OpenAlex publication identifier |
| title | Publication title |
| year | Publication year |
| language | Publication language code |
| citations | Number of citations |
| doi | Digital Object Identifier |
| authors | Names of the publication's authors |

## Installation

Clone the repository and switch to the development branch.

```bash
git clone https://github.com/studiesval/python-intro-final-project.git
cd python-intro-final-project
git switch week-10-final-project
```

Create a virtual environment and install the dependencies using uv.

```bash
uv venv
uv pip install -r requirements.txt
```

## How to Run

```bash
uv run --no-project python main.py
```

Alternatively, with the virtual environment activated, run:

```bash
python main.py
```

An internet connection is required to retrieve publications
from OpenAlex.

## How to Use

Select an option from the interactive menu.

1. Search publications by title keyword.
2. Filter publications by year.
3. Filter publications by language.
4. Show the 10 most cited publications.
5. Export cleaned publications to CSV.
6. Exit the program.

For example, users can search for the keyword "prevention",
filter publications by a specific year, or enter a language
code such as "en" or "es".

Selecting option 5 cleans and exports the complete retrieved
sample to a CSV file in the current working directory.

## Final Project Extension

### Option B — Data Cleaning and CSV Export

For the second part of my final project, I chose Option B
because I am interested in data analysis and data engineering.

I wanted to learn how to prepare data from an external API
for further analysis and understand how different cleaning
decisions can affect the quality of a dataset.

I implemented two additional functions.

- `clean_data()` validates, cleans, and normalizes publication records.
- `export_to_csv()` writes the cleaned records to a CSV file.

The cleaning process creates a separate list of records,
preserving the original processed data used by the interactive menu.

## Data Cleaning Decisions

### Publication ID

Records without an OpenAlex ID are excluded because a unique
identifier is necessary to identify publications and detect duplicates.

A Python set stores previously encountered IDs. When multiple
records have the same ID, only the first valid record is retained.

### Title

Unnecessary whitespace is removed from publication titles.

Records with missing, empty, or placeholder titles are excluded
because titles are essential for identifying and searching
academic publications.

### Publication Year

Publication years are converted to integers.

Missing values, conversion errors, and years outside the
four-digit range are represented as None and exported as
empty CSV fields.

This allows publications with incomplete year information
to remain available for other types of analysis.

### Language

Language codes are converted to lowercase, and unnecessary
whitespace is removed.

Missing or empty language values are replaced with "unknown"
to maintain a consistent representation of unavailable information.

### Citation Count

Citation counts are converted to integers.

Missing, invalid, or negative citation counts are represented
as None and exported as empty CSV fields.

I chose to preserve missing values because an unknown citation
count and a publication with zero citations have different
meanings for data analysis.

### DOI

Unnecessary whitespace is removed from DOI values.

Missing DOIs are exported as empty fields because publications
without a DOI may still contain useful research information.

### Authors

Author names are cleaned and combined into a single text field
using semicolons as separators.

Empty names are excluded. Publications without available author
information retain an empty authors field.

This format allows multiple authors to be stored in a single
CSV column while keeping their names readable.

## CSV Export

The application uses Python's built-in `csv.DictWriter` to
export cleaned publication records with consistent column headers.

The `datetime` module generates timestamped filenames to help
distinguish exports created at different times.

Example filename:

```text
publications_20261218_162059.csv
```

The CSV file uses UTF-8 with BOM encoding to support international
characters and improve compatibility with Microsoft Excel.

The application handles file-writing errors and avoids creating
empty CSV files when no valid records are available.

A sample exported dataset is included in this repository.

[View sample CSV](publications_20261218_162059.csv)

## Project Structure

| File | Purpose |
|---|---|
| main.py | API requests, data processing, cleaning, CSV export, and interactive menu |
| test_main.py | Automated tests |
| requirements.txt | Third-party dependencies |
| README.md | Project documentation |
| .gitignore | Files excluded from version control |
| publications_20261218_162059.csv | Sample exported dataset |

## Technologies and Libraries

- Python
- OpenAlex API
- requests
- pytest
- csv
- datetime
- uv
- Git and GitHub

## Testing

Run the automated tests using pytest.

```bash
python -m pytest -v
```

Alternatively, use uv.

```bash
uv run --no-project python -m pytest -v
```

The project includes eight automated tests covering the
following scenarios.

1. Publication data transformation.
2. Missing publication fields.
3. Empty datasets.
4. Data cleaning and normalization.
5. Duplicate detection and removal.
6. Invalid records and missing values.
7. CSV file creation and exported content.
8. Prevention of empty CSV exports.

The tests use sample data without making live API requests.

Temporary directories are used to test CSV exports without
creating permanent test files in the project directory.

All eight tests passed during development.

## Limitations

The application currently retrieves a sample of up to 50
academic publications.

The results do not represent all academic research on school
shootings or the actual number of incidents worldwide.

Publication language does not necessarily indicate the country
studied or the geographical location of an incident.

Citation counts may change over time, and the completeness of
publication metadata depends on the information available
through OpenAlex.

## Future Development

- Support larger datasets through API pagination.
- Allow users to customize research topics.
- Add data visualizations.
- Export filtered search results.
- Integrate international incident data, subject to availability
  and data quality.
- Explore geographical patterns using verified location data.

## Video Demonstration

[Watch the final project demonstration on YouTube](https://youtu.be/blUbbTsYxvc)



## Author

Valentina Acevedo

Code the Dream — Python Intro 26.4

Final Project — Weeks 10 and 11
