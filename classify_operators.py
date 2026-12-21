import pandas as pd
from pathlib import Path

# 1. Define project paths
PROJECT_DIR = Path(__file__).resolve().parent

MAPPING_FILE = PROJECT_DIR / "data" / "processed" / "operator_mapping.csv"
CLASSIFICATION_FILE = PROJECT_DIR / "data" / "reference" / "operator_classification.csv"

# 2. Read the existing operator mapping CSV
operators = pd.read_csv(MAPPING_FILE)

# 3. Create classification columns
operators["db_status"] = "Unverified"
operators["service_type"] = "Unverified"
operators["reason"] = "Requires manual verification"

# 4. Save the classification file
operators.to_csv(CLASSIFICATION_FILE, index=False)

print("Operator classification file created successfully!")

print("\nTotal operators:", len(operators))
print("\nClassification status:")
print(operators["db_status"].value_counts())

print("\nFirst 10 records:")
print(operators.head(10).to_string(index=False))

print(f"\nSaved to: {CLASSIFICATION_FILE}")
