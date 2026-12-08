import duckdb
import logging
from logging_config import configure_logging
from settings import OBSERVATIONS_CSV_PATH, OBSERVATIONS_TABLE_NAME, DB_PATH

MEMORY_LIMIT = "4GB"


configure_logging()

with duckdb.connect(DB_PATH) as conn:
    logging.info(f"Setting memory limit to {MEMORY_LIMIT}")
    conn.execute(f"SET memory_limit = '{MEMORY_LIMIT}';")

    logging.info(
        f"Creating table '{OBSERVATIONS_TABLE_NAME}' from CSV file '{OBSERVATIONS_CSV_PATH}'"
    )
    conn.execute(
        f"CREATE OR REPLACE TABLE {OBSERVATIONS_TABLE_NAME} AS SELECT * FROM read_csv('{OBSERVATIONS_CSV_PATH}');"
    )
    logging.info("Table created successfully.")
    conn.table(OBSERVATIONS_TABLE_NAME).show()
