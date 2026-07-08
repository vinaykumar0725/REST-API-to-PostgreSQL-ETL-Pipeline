# REST API to PostgreSQL ETL Pipeline

This project builds a simple ETL pipeline that extracts product data from the Fake Store API, validates and transforms it, then loads it into PostgreSQL (or a CSV fallback for local testing).

## Project Structure

- `src/` contains the ETL modules
- `config/` holds application settings and database helpers
- `sql/` contains SQL for creating the target table
- `reports/` and `logs/` store outputs

## Setup

1. Create a virtual environment and install dependencies.
2. Copy `.env.example` to `.env` and update credentials.
3. Run the pipeline.

## Run

```bash
python -m src.main --dry-run
```

For a real PostgreSQL load, define your database environment variables and run:

```bash
python -m src.main
```
