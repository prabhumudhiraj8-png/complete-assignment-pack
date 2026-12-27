from pathlib import Path
import joblib
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "processed" / "students_features.csv"
MODEL_DIR = ROOT / "models"
MODEL_PATH = MODEL_DIR / "student_performance_model.joblib"

def main():
    if not DATA.exists():
        raise FileNotFoundError("Run preprocessing and feature engineering first.")
    df = pd.read_csv(DATA)
    X = df.drop(columns=["final_score"])
    y = df["final_score"]
    if len(df) < 5:
        raise ValueError("At least five rows are needed for this demonstration.")
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=42
    )
    model = RandomForestRegressor(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)
    print(f"Mean Absolute Error: {mean_absolute_error(y_test, predictions):.2f}")
    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, MODEL_PATH)
    print(f"Saved model to {MODEL_PATH}")

if __name__ == "__main__":
    main()
