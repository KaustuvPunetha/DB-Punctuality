from pathlib import Path
import duckdb

# 1. Locate project directory
PROJECT_DIR = Path(__file__).resolve().parent.parent

# 2. Locate final December dataset
DATA_DIR = (
    PROJECT_DIR
    / "data"
    / "processed"
    / "db_passenger_rail_december_2025_final"
)

PARQUET_PATTERN = str(DATA_DIR / "*.parquet")

# 3. Output directory and CSV file
OUTPUT_DIR = PROJECT_DIR / "data" / "processed"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = OUTPUT_DIR / "daily_punctuality_summary.csv"

# 4. DuckDB temporary directory
TEMP_DIR = PROJECT_DIR / "data" / "processed" / "duckdb_temp"

# 5. Create DuckDB connection
con = duckdb.connect()

try:
    # 6. Configure DuckDB
    con.execute("SET memory_limit = '3GB'")
    con.execute("SET threads = 4")
    con.execute(f"SET temp_directory = '{TEMP_DIR}'")
    con.execute("SET preserve_insertion_order = false")

    # 7. SQL query for daily punctuality analysis
    query = """
        SELECT

            CAST(service_date AS DATE) AS service_date,

            -- ARRIVAL METRICS

            COUNT(*) FILTER (
                WHERE is_arrival = TRUE
            ) AS total_arrivals,

            COUNT(*) FILTER (
                WHERE is_arrival = TRUE
                  AND is_cancelled = TRUE
            ) AS cancelled_arrivals,

            COUNT(*) FILTER (
                WHERE is_arrival = TRUE
                  AND is_cancelled = FALSE
            ) AS non_cancelled_arrivals,

            COUNT(*) FILTER (
                WHERE is_arrival = TRUE
                  AND is_cancelled = FALSE
                  AND delay < 360
            ) AS punctual_arrivals,

            COUNT(*) FILTER (
                WHERE is_arrival = TRUE
                  AND is_cancelled = FALSE
                  AND delay >= 360
            ) AS delayed_arrivals,

            ROUND(
                100.0 * COUNT(*) FILTER (
                    WHERE is_arrival = TRUE
                      AND is_cancelled = FALSE
                      AND delay < 360
                ) / NULLIF(
                    COUNT(*) FILTER (
                        WHERE is_arrival = TRUE
                          AND is_cancelled = FALSE
                    ), 0
                ), 2
            ) AS arrival_punctuality_percentage,

            ROUND(
                100.0 * COUNT(*) FILTER (
                    WHERE is_arrival = TRUE
                      AND is_cancelled = TRUE
                ) / NULLIF(
                    COUNT(*) FILTER (
                        WHERE is_arrival = TRUE
                    ), 0
                ), 2
            ) AS arrival_cancellation_percentage,

            ROUND(
                AVG(delay) FILTER (
                    WHERE is_arrival = TRUE
                      AND is_cancelled = FALSE
                ), 2
            ) AS average_arrival_delay_seconds,

            MEDIAN(delay) FILTER (
                WHERE is_arrival = TRUE
                  AND is_cancelled = FALSE
            ) AS median_arrival_delay_seconds,

            -- DEPARTURE METRICS

            COUNT(*) FILTER (
                WHERE is_arrival = FALSE
            ) AS total_departures,

            COUNT(*) FILTER (
                WHERE is_arrival = FALSE
                  AND is_cancelled = TRUE
            ) AS cancelled_departures,

            COUNT(*) FILTER (
                WHERE is_arrival = FALSE
                  AND is_cancelled = FALSE
            ) AS non_cancelled_departures,

            COUNT(*) FILTER (
                WHERE is_arrival = FALSE
                  AND is_cancelled = FALSE
                  AND delay < 360
            ) AS punctual_departures,

            COUNT(*) FILTER (
                WHERE is_arrival = FALSE
                  AND is_cancelled = FALSE
                  AND delay >= 360
            ) AS delayed_departures,

            ROUND(
                100.0 * COUNT(*) FILTER (
                    WHERE is_arrival = FALSE
                      AND is_cancelled = FALSE
                      AND delay < 360
                ) / NULLIF(
                    COUNT(*) FILTER (
                        WHERE is_arrival = FALSE
                          AND is_cancelled = FALSE
                    ), 0
                ), 2
            ) AS departure_punctuality_percentage,

            ROUND(
                100.0 * COUNT(*) FILTER (
                    WHERE is_arrival = FALSE
                      AND is_cancelled = TRUE
                ) / NULLIF(
                    COUNT(*) FILTER (
                        WHERE is_arrival = FALSE
                    ), 0
                ), 2
            ) AS departure_cancellation_percentage,

            ROUND(
                AVG(delay) FILTER (
                    WHERE is_arrival = FALSE
                      AND is_cancelled = FALSE
                ), 2
            ) AS average_departure_delay_seconds,

            MEDIAN(delay) FILTER (
                WHERE is_arrival = FALSE
                  AND is_cancelled = FALSE
            ) AS median_departure_delay_seconds

        FROM read_parquet(?)

        GROUP BY CAST(service_date AS DATE)

        ORDER BY service_date
    """

    # 8. Execute query and retrieve results
    result = con.execute(
        query,
        [PARQUET_PATTERN]
    ).fetchdf()

    # 9. Save results to CSV
    result.to_csv(OUTPUT_FILE, index=False)

    # 10. Display daily results
    print("\nDAILY DB PUNCTUALITY ANALYSIS - DECEMBER 2025")
    print(result.to_string(index=False))

    # 11. Identify best and worst arrival days
    best_arrival = result.loc[
        result["arrival_punctuality_percentage"].idxmax()
    ]

    worst_arrival = result.loc[
        result["arrival_punctuality_percentage"].idxmin()
    ]

    # 12. Identify best and worst departure days
    best_departure = result.loc[
        result["departure_punctuality_percentage"].idxmax()
    ]

    worst_departure = result.loc[
        result["departure_punctuality_percentage"].idxmin()
    ]

    print("\nBEST AND WORST PERFORMING DAYS")

    print(
        f"\nBest arrival day: {best_arrival['service_date']} "
        f"({best_arrival['arrival_punctuality_percentage']}%)"
    )

    print(
        f"Worst arrival day: {worst_arrival['service_date']} "
        f"({worst_arrival['arrival_punctuality_percentage']}%)"
    )

    print(
        f"\nBest departure day: {best_departure['service_date']} "
        f"({best_departure['departure_punctuality_percentage']}%)"
    )

    print(
        f"Worst departure day: {worst_departure['service_date']} "
        f"({worst_departure['departure_punctuality_percentage']}%)"
    )

    print(f"\nCSV file saved at:\n{OUTPUT_FILE}")

finally:
    # 13. Close DuckDB connection
    con.close()
