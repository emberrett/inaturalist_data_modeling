import duckdb
import logging
from logging_config import configure_logging
from settings import (
    COL_NAME_USAGE_TABLE_NAME,
    COL_NAME_USAGE_TSV_PATH,
    COL_VERNACULAR_NAME_TABLE_NAME,
    COL_VERNACULAR_NAME_TSV_PATH,
    COL_DISTRIBUTION_TABLE_NAME,
    COL_DISTRIBUTION_TSV_PATH,
    OBSERVATIONS_CSV_PATH,
    OBSERVATIONS_TABLE_NAME,
    DB_PATH,
)

MEMORY_LIMIT = "4GB"


configure_logging()


with duckdb.connect(DB_PATH) as conn:
    logging.info(f"Setting memory limit to {MEMORY_LIMIT}")
    conn.execute(f"SET memory_limit = '{MEMORY_LIMIT}';")

    # ### INATURALIST OBSERVATIONS TABLE ###
    # logging.info(
    #     f"Creating table '{OBSERVATIONS_TABLE_NAME}' from CSV file '{OBSERVATIONS_CSV_PATH}'"
    # )
    # conn.execute(
    #     f"CREATE OR REPLACE TABLE {OBSERVATIONS_TABLE_NAME} AS SELECT * FROM read_csv('{OBSERVATIONS_CSV_PATH}');"
    # )
    # logging.info(f"Table '{OBSERVATIONS_TABLE_NAME}' created successfully.")
    # conn.table(OBSERVATIONS_TABLE_NAME).show()

    # logging.info(f"Removing non-US states from table '{OBSERVATIONS_TABLE_NAME}'")
    # conn.execute(
    #     f"""DELETE FROM {OBSERVATIONS_TABLE_NAME}
    #     WHERE stateProvince IS NULL
    #        OR UPPER(TRIM(stateProvince)) NOT IN (
    #             'ALABAMA', 'ALASKA', 'ARIZONA', 'ARKANSAS', 'CALIFORNIA', 'COLORADO',
    #             'CONNECTICUT', 'DELAWARE', 'FLORIDA', 'GEORGIA', 'HAWAII', 'IDAHO',
    #             'ILLINOIS', 'INDIANA', 'IOWA', 'KANSAS', 'KENTUCKY', 'LOUISIANA',
    #             'MAINE', 'MARYLAND', 'MASSACHUSETTS', 'MICHIGAN', 'MINNESOTA',
    #             'MISSISSIPPI', 'MISSOURI', 'MONTANA', 'NEBRASKA', 'NEVADA',
    #             'NEW HAMPSHIRE', 'NEW JERSEY', 'NEW MEXICO', 'NEW YORK',
    #             'NORTH CAROLINA', 'NORTH DAKOTA', 'OHIO', 'OKLAHOMA', 'OREGON',
    #             'PENNSYLVANIA', 'RHODE ISLAND', 'SOUTH CAROLINA', 'SOUTH DAKOTA',
    #             'TENNESSEE', 'TEXAS', 'UTAH', 'VERMONT', 'VIRGINIA', 'WASHINGTON',
    #             'WEST VIRGINIA', 'WISCONSIN', 'WYOMING'
    #        );"""
    # )

    # logging.info(f"Non-US states removed from table '{OBSERVATIONS_TABLE_NAME}'")

    def quote_identifier(name):
        return '"' + name.replace('"', '""') + '"'

    def load_col_table(table_name, tsv_path):
        logging.info(f"Creating table '{table_name}' from TSV file '{tsv_path}'")
        conn.execute(f"""CREATE OR REPLACE TABLE {table_name} AS
            SELECT * FROM read_csv(
                '{tsv_path}',
                delim = '\t',
                header = true,
                sample_size = -1
                );""")

        columns = [
            row[0] for row in conn.execute(f"DESCRIBE {table_name}").fetchall()
        ]
        selects = [
            f"{quote_identifier(old_name)} AS "
            f"{quote_identifier(old_name.rsplit(':', 1)[-1])}"
            for old_name in columns
        ]

        logging.info(
            f"Renaming columns in table '{table_name}' to remove 'col:' prefix"
        )
        conn.execute(f"""CREATE OR REPLACE TABLE {table_name} AS
            SELECT
                {", ".join(selects)}
            FROM {table_name};""")
        logging.info(f"Table '{table_name}' created successfully.")

    ### CATALOGUE OF LIFE TABLES ###
    load_col_table(COL_NAME_USAGE_TABLE_NAME, COL_NAME_USAGE_TSV_PATH)
    load_col_table(COL_VERNACULAR_NAME_TABLE_NAME, COL_VERNACULAR_NAME_TSV_PATH)
    load_col_table(COL_DISTRIBUTION_TABLE_NAME, COL_DISTRIBUTION_TSV_PATH)
