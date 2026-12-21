import pandas as pd
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent

CLASSIFICATION_FILE = (
    PROJECT_DIR / "data" / "reference" / "operator_classification.csv"
)

# Only add classifications here after verification.
updates = [
    {
        "operator": "08",
        "db_status": "DB",
        "service_type": "Passenger Rail",
        "reason": "S-Bahn Berlin is operated by a DB subsidiary."
    },
    {
        "operator": "NXRE",
        "db_status": "Non-DB",
        "service_type": "Passenger Rail",
        "reason": "Operated by National Express Rail."
    },
    {
        "operator": "K4RB",
        "db_status": "Non-DB",
        "service_type": "Passenger Rail",
        "reason": "Operated by Hessische Landesbahn."
    }
]

df = pd.read_csv(
    CLASSIFICATION_FILE,
    dtype={"operator": str}
)

for update in updates:
    mask = df["operator"] == update["operator"]

    if not mask.any():
        print(f"Operator not found: {update['operator']}")
        continue

    for column in ["db_status", "service_type", "reason"]:
        df.loc[mask, column] = update[column]

df.to_csv(CLASSIFICATION_FILE, index=False)

print("Operator classification updated!")
print(
    df[df["operator"].isin(
        [item["operator"] for item in updates]
    )].to_string(index=False)
)
