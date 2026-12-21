import pandas as pd
from pathlib import Path

# Locate the project directory
PROJECT_DIR = Path(__file__).resolve().parent

# Define file paths
MAPPING_FILE = PROJECT_DIR / 'data' / 'processed' / 'operator_mapping.csv'
OUTPUT_FILE = PROJECT_DIR / 'data' / 'reference' / 'top20_operators.csv'

# Read the operator mapping file
operators = pd.read_csv(MAPPING_FILE)

# Sort operators by numbers of records (highest first)
operators = operators.sort_values(
    by='total_records', ascending=False
)

# Select the top 20 operators
top_20 = operators.head(20).copy()

# Add classification columns
top_20["db_status"] = "Unverified"
top_20["service_type"] = "Unverified"
top_20["reason"] = "Requires manual verification"
top_20["source_url"] = ""

# Save the review file
OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
top_20.to_csv(OUTPUT_FILE, index=False)

# Display results
print("Top 20 operators prepared successfully!")
print("\nOperator review list:")
print(top_20.to_string(index=False))
print(f"\nTotal operators selected: {len(top_20)}")
print(f"Saved to: {OUTPUT_FILE}")
