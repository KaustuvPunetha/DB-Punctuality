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

con = duckdb.connect()

try:
    con.execute("SET memory_limit = '3GB'")
    con.execute("SET threads = 4")
    con.execute(
        f"SET temp_directory = '{PROJECT_DIR / 'data' / 'processed' / 'duckdb_temp'}'"
    )

    query = """
            SELECT trip_id, \
                   number, \
                   line, \
                   stop_id, \
                   stop_sequence, \
                   time_schedule, \
                   time_real, \
                   update_timestamp, \
                   delay, \
                   is_arrival, \
                   is_cancelled, \
                   is_final
            FROM read_parquet(?)
            WHERE trip_id = 7855634883841216907
            ORDER BY stop_sequence, is_arrival DESC \
            """

    results = con.execute(query, [PARQUET_PATTERN]).fetchdf()

    print("\nComplete journey of RB27 train 10635:")
    print(results.to_string(index=False))

    results = con.execute(query, [PARQUET_PATTERN]).fetchdf()

    print("\nTop 20 journeys with extreme late records:")
    print(results.to_string(index=False))

    results = con.execute(query, [PARQUET_PATTERN]).fetchdf()

    print("\nExtreme delay analysis:")
    print(results.to_string(index=False))

    results = con.execute(query, [PARQUET_PATTERN]).fetchdf()

    print("\nExtreme delay summary:")
    print(results.to_string(index=False))

    results = con.execute(query, [PARQUET_PATTERN]).fetchdf()

    print("\nComplete journey of maximum-delay train:")
    print(results.to_string(index=False))

    results = con.execute(query, [PARQUET_PATTERN]).fetchdf()

    print("\nMaximum-delay record:")
    print(results.to_string(index=False))
    results = con.execute(
        query,
        [PARQUET_PATTERN]
    ).fetchdf()

    print("\nExtreme delay records:")
    print(results.to_string(index=False))

finally:
    con.close()
