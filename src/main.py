import argparse
import os
import sys

from src.api_client import fetch_products
from src.load import load_to_postgres, save_to_csv
from src.logger import logger
from src.report import generate_report
from src.transform import transform_products
from src.validate import validate_products


def run_pipeline(dry_run=False):
    logger.info("Starting ETL pipeline")
    products = fetch_products()
    logger.info("Fetched %s products", len(products))

    valid_products = validate_products(products)
    logger.info("Validated %s products", len(valid_products))

    transformed = transform_products(valid_products)
    logger.info("Transformed %s products", len(transformed))

    if dry_run:
        output_path = save_to_csv(transformed)
        logger.info("Dry run completed; wrote %s", output_path)
        report = generate_report(transformed)
        logger.info("Generated report")
        return transformed, report

    success = load_to_postgres(transformed)
    if success:
        logger.info("Loaded data into PostgreSQL")
    else:
        logger.warning("PostgreSQL load failed; falling back to CSV")
        output_path = save_to_csv(transformed)
        logger.info("Wrote fallback CSV at %s", output_path)

    report = generate_report(transformed)
    logger.info("Generated report")
    return transformed, report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run the ETL pipeline")
    parser.add_argument("--dry-run", action="store_true", help="Validate and write data without loading to PostgreSQL")
    args = parser.parse_args()

    try:
        run_pipeline(dry_run=args.dry_run)
    except Exception as exc:
        logger.exception("Pipeline failed: %s", exc)
        sys.exit(1)
