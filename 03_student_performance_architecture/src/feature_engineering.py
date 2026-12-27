from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data" / "processed" / "students_clean.csv"
OUTPUT = ROOT / "data" / "processed" / "students_features.csv"

def main():
    if not SOURCE.exists():
        raise FileNotFoundError("Run data_preprocessing.py first.")
    df = pd.read_csv(SOURCE)
    df["study_attendance_interaction"] = df["study_hours"] * df["attendance"] / 100
    df.to_csv(OUTPUT, index=False)
    print(f"Saved engineered features to {OUTPUT}")

if __name__ == "__main__":
    main()
