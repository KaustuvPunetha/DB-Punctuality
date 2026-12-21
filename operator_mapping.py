import json
from pathlib import Path
from collections import defaultdict

import duckdb
import pandas as pd

# 1. Define project paths
PROJECT_DIR = Path(__file__).resolve().parent
RAW_DIR = PROJECT_DIR / "data" / "raw"
MAPPING_FILE = PROJECT_DIR / "data" / "reference" / "iris-owner-mappings.json"
OUTPUT_DIR = PROJECT_DIR / "data" / "processed"

# 2. Load the official operator mapping
with open(MAPPING_FILE, "r", encoding="utf-8") as file:
    mappings = json.load(file)

# 3. Check whether any operator codes have multiple names
names_by_code = defaultdict(set)

for item in mappings:
    names_by_code[item["code"]].add(item["name"])

duplicate_codes = {
    code: sorted(names)
    for code, names in names_by_code.items()
    if len(names) > 1
}
print("\nDuplicate operator codes:")

for code, names in duplicate_codes.items():
    print(code, ":", names)

print(f"Mapping entries: {len(mappings)}")
print(f"Unique operator codes: {len(names_by_code)}")
print(f"Codes with multiple names: {len(duplicate_codes)}")

# 4. Build a lookup for codes with exactly one name
operator_lookup = {
    code: next(iter(names))
    for code, names in names_by_code.items()
    if len(names) == 1
}

# 5. Read operator counts directly from Parquet using DuckDB
con = duckdb.connect()

parquet_path = str(RAW_DIR / "*.parquet")

operators = con.execute("""
    SELECT
        operator,
        COUNT(*) AS total_records
    FROM read_parquet(?)
    GROUP BY operator
    ORDER BY total_records DESC
""", [parquet_path]).df()

con.close()

# 6. Add operator names
operators["operator_name"] = operators["operator"].map(operator_lookup)

operators["mapping_status"] = operators["operator_name"].apply(
    lambda name: "Mapped" if pd.notna(name) else "Unmapped"
)

# 7. Save the results
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

output_path = OUTPUT_DIR / "operator_mapping.csv"
operators.to_csv(output_path, index=False)

print("\nTop 10 operators:")
print(operators.head(10).to_string(index=False))

print(f"\nUnmapped operator codes: {(operators['mapping_status'] == 'Unmapped').sum()}")
print(f"Saved to: {output_path}")
