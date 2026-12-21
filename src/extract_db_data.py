"""
Extract Deutsche Bahn-operated passenger rail records
for December 2025.

Run:
    python src/extract_db_data.py

Lower memory limit:
    python src/extract_db_data.py --memory-limit 1GB
"""

import argparse
from pathlib import Path

import duckdb
import pandas as pd


# --------------------------------------------------
# 1. PROJECT PATHS
# --------------------------------------------------

PROJECT_DIR = Path(__file__).resolve().parent.parent

RAW_DIR = PROJECT_DIR / "data" / "raw"

CLASSIFICATION_FILE = (
    PROJECT_DIR
    / "data"
    / "reference"
    / "operator_classification.csv"
)

OUTPUT_DIR = (
    PROJECT_DIR
    / "data"
    / "processed"
    / "db_passenger_rail_december_2025"
)

TEMP_DIR = (
    PROJECT_DIR
    / "data"
    / "processed"
    / "duckdb_temp"
)


# --------------------------------------------------
# 2. LOAD ELIGIBLE DB OPERATORS
# --------------------------------------------------

def get_eligible_operators():

    if not CLASSIFICATION_FILE.exists():
        raise FileNotFoundError(
            f"Classification file not found: {CLASSIFICATION_FILE}"
        )

    classification = pd.read_csv(
        CLASSIFICATION_FILE,
        dtype={"operator": "string"},
        keep_default_na=False
    )

    required_columns = {
        "operator",
        "db_status",
        "service_type"
    }

    missing = required_columns - set(classification.columns)

    if missing:
        raise ValueError(
            f"Missing columns in CSV: {missing}"
        )

    eligible = classification.loc[
        (
            classification["db_status"]
            .str.strip()
            .str.upper() == "DB"
        )
        &
        (
            classification["service_type"]
            .str.strip()
            .str.casefold() == "passenger rail"
        ),
        ["operator"]
    ].copy()

    eligible["operator"] = eligible["operator"].str.strip()

    eligible = eligible[
        eligible["operator"] != ""
    ].drop_duplicates()

    if eligible.empty:
        raise ValueError(
            "No DB Passenger Rail operators found."
        )

    return eligible


# --------------------------------------------------
# 3. MAIN EXTRACTION FUNCTION
# --------------------------------------------------

def main():

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--memory-limit",
        default="3GB",
        help="DuckDB memory limit, for example 1GB or 2GB."
    )

    args = parser.parse_args()

    # Find December 2025 files only
    parquet_files = sorted(
        RAW_DIR.glob("2025-12-*.parquet")
    )

    if not parquet_files:
        raise FileNotFoundError(
            "No December 2025 Parquet files found."
        )

    print("\n========== EXTRACTION STARTED ==========")

    print(f"December files found: {len(parquet_files)}")

    print(f"Memory limit: {args.memory_limit}")

    print(f"Output directory: {OUTPUT_DIR}")

    # Create directories
    OUTPUT_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    TEMP_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    # Load operator classification
    eligible_operators = get_eligible_operators()

    print(
        f"Eligible DB Passenger Rail operators: "
        f"{len(eligible_operators)}"
    )

    # --------------------------------------------------
    # 4. CONNECT TO DUCKDB
    # --------------------------------------------------

    con = duckdb.connect()

    try:

        con.execute(
            f"SET memory_limit = '{args.memory_limit}'"
        )

        con.execute("SET threads = 2")

        temp_path = TEMP_DIR.as_posix().replace("'", "''")

        con.execute(
            f"SET temp_directory = '{temp_path}'"
        )

        con.execute(
            "SET preserve_insertion_order = false"
        )

        # Register the small operator classification table
        con.register(
            "eligible_operators_df",
            eligible_operators
        )

        con.execute("""
            CREATE TEMP TABLE eligible_operators AS
            SELECT DISTINCT
                CAST(operator AS VARCHAR) AS operator
            FROM eligible_operators_df
        """)

        # --------------------------------------------------
        # 5. PROCESS ONE FILE AT A TIME
        # --------------------------------------------------

        for index, source_file in enumerate(
            parquet_files,
            start=1
        ):

            output_file = OUTPUT_DIR / (
                source_file.stem + "_db.parquet"
            )

            temporary_file = OUTPUT_DIR / (
                source_file.stem + "_db.tmp.parquet"
            )

            # Skip files already completed
            if output_file.exists() and output_file.stat().st_size > 0:

                print(
                    f"\n[{index}/{len(parquet_files)}] "
                    f"Skipping {source_file.name}: already processed."
                )

                continue

            # Remove incomplete output from an earlier run
            if temporary_file.exists():
                temporary_file.unlink()

            print(
                f"\n[{index}/{len(parquet_files)}] "
                f"Processing {source_file.name}..."
            )

            input_path = (
                source_file.as_posix().replace("'", "''")
            )

            output_path = (
                temporary_file.as_posix().replace("'", "''")
            )

            # Extract only eligible final records
            extraction_query = f"""
                COPY (

                    SELECT
                        p.*,
                        CAST(p.time_schedule AS DATE) AS service_date

                    FROM read_parquet('{input_path}') AS p

                    INNER JOIN eligible_operators AS e

                        ON CAST(p.operator AS VARCHAR) = e.operator

                    WHERE p.is_final = TRUE

                )

                TO '{output_path}'

                (
                    FORMAT PARQUET,
                    COMPRESSION ZSTD
                )
            """

            # Execute extraction
            con.execute(extraction_query)

            # Mark the output as complete only after successful COPY
            temporary_file.replace(output_file)

            print(
                f"Completed: {output_file.name}"
            )

        print("\n========== EXTRACTION COMPLETED ==========")

        print(f"Output location: {OUTPUT_DIR}")

        print("Cancelled records have been retained.")

        print("Only final updates have been selected.")

    finally:

        con.close()


# --------------------------------------------------
# 6. EXECUTE SCRIPT
# --------------------------------------------------

if __name__ == "__main__":

    main()
