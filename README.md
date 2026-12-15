# iNaturalist Species Co-occurrence Modeling

This project combines various data sources to model ecological patterns across species and regions.

## Data sources

The repository expects the following files in `data/`:

- `gbif__inaturalist_observations.csv` — iNaturalist occurrences downloaded from GBIF
- `col__name_usage.tsv` — Catalogue of Life name usage export
- `col__vernacular_name.tsv` — Catalogue of Life vernacular/common-name export
- `col__distribution.tsv` — Catalogue of Life distribution export

### Downloading the data

1. [Download the GBIF iNaturalist occurrence dataset](https://www.gbif.org/occurrence/download/request?predicate=%7B%22type%22%3A%22equals%22%2C%22key%22%3A%22DATASET_KEY%22%2C%22value%22%3A%2250c9509d-22c7-4a22-a47d-8c48425ef4a7%22%7D#create) and save the expanded CSV as `data/gbif__inaturalist_observations.csv`.
2. [Download the Catalogue of Life data package](https://www.catalogueoflife.org/download/) and copy its `name_usage.tsv`, `vernacular_name.tsv`, and `distribution.tsv` files into `data/`, renaming them to the filenames above.

`citations.md` contains citation and DOI links for the datasets used by this project.

## Setup

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Initialize the database

Place the source files described above in `data/`, then run:

```bash
python initialize_db.py
```

This creates `data/database.db` and loads the Catalogue of Life TSV files as DuckDB tables.

## Run dbt models

```bash
cd dbt
dbt run
```
