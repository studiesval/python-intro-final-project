# Global School Shootings Research Explorer

A Python command-line application that explores academic
publications related to school shootings using the OpenAlex API.

## Project Overview

This project combines academic research, data processing,
and Python programming to explore scientific literature
on school shootings from an international perspective.

The application retrieves publication metadata and allows
users to search, filter, and explore research findings.

## API

This project uses the OpenAlex API.

https://openalex.org/

API endpoint:

https://api.openalex.org/works

The application retrieves up to 50 publications using
the search term "school shootings".

## Features

- Fetch academic publications from OpenAlex.
- Search publications by title keyword.
- Filter publications by publication year.
- Filter publications by language.
- Display the 10 most cited publications in the retrieved sample.
- Handle connection errors and invalid user input.

## Data Fields

- Publication ID
- Title
- Publication year
- Language
- Citation count
- DOI
- Authors

## Installation

Clone the repository:

```bash
git clone https://github.com/studiesval/python-intro-final-project.git
cd python-intro-final-project
git switch week-10-final-project
```

Create a virtual environment using uv:

```bash
uv venv
uv pip install -r requirements.txt
```

## How to Run

```bash
uv run --no-project python main.py
```

An internet connection is required to retrieve publications.

## How to Use

Select an option from the interactive menu:

1. Search publications by title keyword.
2. Filter publications by year.
3. Filter publications by language.
4. Show the 10 most cited publications.
5. Exit the program.

## Testing

Run the automated tests using pytest:

```bash
uv run --no-project python -m pytest -v
```

The tests cover:

- Publication data transformation.
- Missing fields.
- Empty datasets.

The tests use sample data without making live API requests.

## Limitations

The application currently analyzes a sample of 50 publications.

The results do not represent all academic research on school
shootings or the actual number of incidents worldwide.

Publication language does not necessarily indicate the
country studied.

## Future Development

- Data cleaning and normalization.
- Duplicate detection.
- CSV export.
- Integration of international incident data, subject to availability.

## Author

Valentina Acevedo

Code the Dream - Python Intro 26.4
Final Project - Week 10