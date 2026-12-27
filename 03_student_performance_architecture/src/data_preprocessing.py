from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "students.csv"
PROCESSED_DIR = ROOT / "data" / "processed"
OUTPUT = PROCESSED_DIR / "students_clean.csv"

def main():
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    if RAW.exists():
        df = pd.read_csv(RAW)
    else:
        # Small reproducible example dataset for testing the architecture.
        df = pd.DataFrame({
            "study_hours": [1, 2, 3, 4, 5, 6, 7, 8],
            "attendance": [55, 60, 65, 70, 75, 80, 90, 95],
            "previous_score": [40, 45, 50, 55, 60, 65, 75, 85],
            "final_score": [35, 42, 48, 55, 61, 68, 80, 90],
        })
        print("No raw CSV found; using the built-in demonstration dataset.")
    required = {"study_hours", "attendance", "previous_score", "final_score"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")
    df = df.drop_duplicates().copy()
    df = df.fillna(df.median(numeric_only=True))
    df.to_csv(OUTPUT, index=False)
    print(f"Saved cleaned data to {OUTPUT}")

if __name__ == "__main__":
    main()
