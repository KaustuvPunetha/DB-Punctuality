from pathlib import Path
import duckdb

PROJECT_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = (
    PROJECT_DIR
    / "data"
    / "processed"
    / "db_passenger_rail_december_2025_final"
)

PARQUET_PATTERN = str(DATA_DIR / "*.parquet")

TEMP_DIR = PROJECT_DIR / "data" / "processed" / "duckdb_temp"

con = duckdb.connect()

try:
    con.execute("SET memory_limit = '3GB'")
    con.execute("SET threads = 4")
    con.execute(f"SET temp_directory = '{TEMP_DIR}'")
    con.execute("SET preserve_insertion_order = false")

    query = """
        WITH departures AS (
            SELECT
                delay,
                is_cancelled
            FROM read_parquet(?)
            WHERE is_arrival = FALSE
        )

        SELECT
            COUNT(*) AS total_departure_events,

            COUNT(*) FILTER (
                WHERE is_cancelled = TRUE
            ) AS cancelled_departures,

            COUNT(*) FILTER (
                WHERE is_cancelled = FALSE
            ) AS non_cancelled_departures,

            COUNT(*) FILTER (
                WHERE is_cancelled = FALSE
                  AND delay < 360
            ) AS punctual_departures,

            COUNT(*) FILTER (
                WHERE is_cancelled = FALSE
                  AND delay >= 360
            ) AS delayed_departures,

            ROUND(
                100.0 * COUNT(*) FILTER (
                    WHERE is_cancelled = FALSE
                      AND delay < 360
                ) / NULLIF(
                    COUNT(*) FILTER (
                        WHERE is_cancelled = FALSE
                    ), 0
                ), 2
            ) AS punctuality_percentage,

            ROUND(
                100.0 * COUNT(*) FILTER (
                    WHERE is_cancelled = TRUE
                ) / NULLIF(COUNT(*), 0), 2
            ) AS cancellation_percentage,

            ROUND(AVG(delay), 2) AS average_delay_seconds,

            MEDIAN(delay) AS median_delay_seconds

        FROM departures
    """

    result = con.execute(
        query,
        [PARQUET_PATTERN]
    ).fetchdf()

    print("\nOVERALL DB DEPARTURE ANALYSIS - DECEMBER 2025")
    print(result.to_string(index=False))

finally:
    con.close()
